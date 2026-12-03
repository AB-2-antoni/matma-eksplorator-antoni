#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skrypt generujący raport z lokalnej historii Gita ucznia bezpośrednio do pliku historia_git.js.
Dzięki temu po wysłaniu projektu na GitHub i wdrożeniu na Cloudflare Pages,
nauczyciel widzi na stronie internetowej pełną historię działań ucznia!
"""

import subprocess
import json
import hashlib
from datetime import datetime


def uruchom_git(args):
    try:
        wynik = subprocess.run(
            ["git"] + args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False
        )
        if wynik.returncode == 0:
            return wynik.stdout.strip()
        return ""
    except Exception:
        return ""


def main():
    print("🔍 Odczytywanie historii repozytorium Git...")

    autor_nazwa = uruchom_git(["config", "user.name"]) or "Brak (Ustaw git config user.name)"
    autor_email = uruchom_git(["config", "user.email"]) or "Brak (Ustaw git config user.email)"

    # Pobranie listy gałęzi lokalnych
    galezie_raw = uruchom_git(["branch", "--format=%(refname:short)"])
    galezie = [g.strip() for g in galezie_raw.splitlines() if g.strip()]

    # Pobranie adresu zdalnego origin
    remote_url = uruchom_git(["remote", "get-url", "origin"]) or "Brak podpiętego origin (Lokalnie)"

    # Pobranie listy commitów
    log_raw = uruchom_git(["log", "--all", "--date=format:%Y-%m-%d %H:%M", "--pretty=format:%h|%an|%ad|%s"])
    commity = []
    for linia in log_raw.splitlines():
        czesci = linia.split("|", 3)
        if len(czesci) == 4:
            commity.append({
                "hash": czesci[0],
                "autor": czesci[1],
                "data": czesci[2],
                "wiadomosc": czesci[3]
            })

    # Pobranie grafu tekstowego
    graf_tekstowy = uruchom_git(["log", "--oneline", "--graph", "--all", "--decorate"])

    # Weryfikacja misji
    konfiguracja_ok = ("Brak" not in autor_nazwa) and ("@" in autor_email)
    wlasna_galaz_ok = len(galezie) > 1 or any("feat" in c["wiadomosc"].lower() or "merge" in c["wiadomosc"].lower() for c in commity)

    # Sprawdzenie czy w historii jest merge i czy w zadania_uczniow.js nie ma znaczników konfliktu
    ma_merge_commit = any("merge" in c["wiadomosc"].lower() for c in commity) or ("Merge:" in uruchom_git(["log", "-n", "10"]))
    brak_znacznikow_konfliktu = True
    try:
        with open("zadania_uczniow.js", "r", encoding="utf-8") as f:
            kod = f.read()
            if "<<<<<<<" in kod or ">>>>>>>" in kod:
                brak_znacznikow_konfliktu = False
    except Exception:
        pass

    rozwiazany_konflikt_ok = ma_merge_commit and brak_znacznikow_konfliktu

    prefiksy = ("feat:", "fix:", "docs:", "style:", "refactor:", "chore:", "merge:", "init:")
    conventional_ok = len(commity) >= 2 and any(c["wiadomosc"].lower().startswith(prefiksy) for c in commity)

    teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    surowy_klucz = f"{autor_nazwa}|{autor_email}|{len(commity)}|{commity[0]['hash'] if commity else '0'}"
    suma_kontrolna = "GIT-" + hashlib.sha1(surowy_klucz.encode("utf-8")).hexdigest()[:10].upper()

    raport = {
        "wygenerowano": teraz,
        "autorNazwa": autor_nazwa,
        "autorEmail": autor_email,
        "galezie": galezie,
        "remoteUrl": remote_url,
        "sumaKontrolna": suma_kontrolna,
        "misje": {
            "konfiguracja": konfiguracja_ok,
            "wlasnaGalaz": wlasna_galaz_ok,
            "rozwiazanyKonflikt": rozwiazany_konflikt_ok,
            "conventionalCommits": conventional_ok
        },
        "commity": commity,
        "grafTekstowy": graf_tekstowy or "Brak commitów w repozytorium."
    }

    zawartosc_js = (
        "// Plik wygenerowany automatycznie przez generuj_raport_git.py\n"
        f"const raportGitUcznia = {json.dumps(raport, ensure_ascii=False, indent=4)};\n"
    )

    with open("historia_git.js", "w", encoding="utf-8") as f:
        f.write(zawartosc_js)

    print("✅ Sukces! Plik 'historia_git.js' został zaktualizowany.")
    print(f"   • Wykryto commitów: {len(commity)}")
    print(f"   • Wykryte gałęzie:  {', '.join(galezie) if galezie else 'brak'}")
    print(f"   • Suma kontrolna:   {suma_kontrolna}")
    print("\nNastępny krok – zatwierdź raport w Gicie:")
    print('   git add historia_git.js')
    print('   git commit -m "docs: aktualizacja raportu historii git dla nauczyciela"')


if __name__ == "__main__":
    main()
