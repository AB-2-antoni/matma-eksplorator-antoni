#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skrypt symulujący zmianę wprowadzoną przez Szefa Projektu na gałęzi 'main'.
Służy do bezpiecznego wywołania realistycznego konfliktu (Merge Conflict) w pliku zadania_uczniow.js,
który uczeń ma za zadanie rozwiązać przed publikacją projektu.
"""

import os


def symuluj_konflikt():
    plik = "zadania_uczniow.js"
    if not os.path.exists(plik):
        print(f"❌ Błąd: Nie znaleziono pliku {plik} w bieżącym katalogu!")
        return

    zawartosc_szefa = '''// ============================================================================
// STANOWISKO PRACY UCZNIA – EDYTUJ PONIŻSZE POLA W CUDZYSŁOWACH
// ============================================================================
// UWAGA: Szef projektu zmienił ten plik na gałęzi main!
// Rozwiąż konflikt podczas git merge, zachowując SWOJE imię i SWOJE zadanie!

const profilUcznia = {
    imieNazwisko: "SZEF PROJEKTU (Nadpisano na gałęzi main - zastąp swoim imieniem!)",
    klasa: "4 Technikum Programistyczne",
    tytulZadania: "Zadanie Tymczasowe Szefa (Zastąp swoim zadaniem!)",
    trescZadania: "Ile wynosi 2 + 2 * 2? (Pamiętaj o kolejności wykonywania działań!).",
    wzorMatematyczny: "2 + (2 * 2) = 2 + 4 = 6",
    poprawnaOdpowiedz: "6",
    podpowiedz: "Najpierw mnożenie, potem dodawanie!",
    wdrozenieCloudflare: "W przygotowaniu (Lokalnie)"
};
'''

    with open(plik, "w", encoding="utf-8") as f:
        f.write(zawartosc_szefa)

    print("💥 Skrypt 'sabotazysta.py' zmodyfikował plik 'zadania_uczniow.js' na gałęzi main!")
    print("\nTeraz wykonaj w terminalu kolejne kroki z instrukcji:")
    print('  1. git add zadania_uczniow.js')
    print('  2. git commit -m "chore: aktualizacja konfiguracji przez szefa na galezi main"')
    print('  3. git merge feat/zadanie-twoje-imie   (To wywoła prawdziwy Merge Conflict!)')


if __name__ == "__main__":
    symuluj_konflikt()
