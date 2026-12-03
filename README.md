# 📐 Matematyczny Eksplorator Git & Cloudflare CI/CD

Projekt edukacyjny dla 4. klasy Technikum Programistycznego (profil Technik Programista / kwalifikacja **INF.04**).

## Co znajduje się w projekcie?
- **`index.html` + `style.css`** – interaktywna aplikacja webowa z kartą zadania matematycznego oraz wbudowanym na dole strony **Panelem Weryfikacji Nauczyciela**.
- **`zadania_uczniow.js`** – jedyny plik z kodem, który edytujesz ręcznie! Wpisujesz w nim swoje imię, nazwisko oraz treść własnej zagadki matematycznej.
- **`sabotazysta.py`** – skrypt w Pythonie wywołujący kontrolowany konflikt scalania (`Merge Conflict`) na gałęzi `main`.
- **`generuj_raport_git.py`** – skrypt w Pythonie, który odczytuje Twoją prawdziwą historię commitów (`git log`), utworzone gałęzie i rozwiązany konflikt z katalogu `.git` i zapisuje je do pliku `historia_git.js`, aby wyświetliły się na Twojej stronie wdrożonej na **Cloudflare Pages**!

## Szybki start dla ucznia
Pełną instrukcję krok po kroku znajdziesz w plikach:
1. **`07_cwiczenia_cz2_projekt_matma_i_github.md`** (Praca lokalna, gałęzie, konflikt, raport i wysyłka na GitHub).
2. **`08_cwiczenia_cz3_wdrozenie_cloudflare.md`** (Połączenie GitHuba z Cloudflare Pages i uzyskanie darmowej domeny `https://...pages.dev`).
