# Zmiany

## 0.2.2 — 27.11.2026

Nowa szata graficzna i poprawka informacji zwrotnej (polecenie Adama z 27.11.2026). Układ, mechaniki, ścieżki, filtry i dane bez zmian.

- **Barwy narodowe Francji:** tło białe, tekst czarny `#161616`, nagłówki i przyciski Bleu France `#000091`, akcenty (linie, pasek postępu, miejsce na odpowiedź) Rouge Marianne `#E1000F` (wartości z pakietu DSFR `@gouvfr/dsfr` 1.12.1); pod nagłówkiem pas niebiesko-biało-czerwony. Czerwień nie jest użyta do tekstu (kontrast 4,3–5,0 : 1, na granicy normy AA). Kontrast WCAG AA sprawdzony na pięciu ekranach (komputer i telefon).
- **Krój:** nagłówki i zdania ćwiczeń w Spectral (Production Type; drugi krój systemu DSFR), pliki w `fonts/` (licencja SIL OFL 1.1, `fonts/OFL-Spectral.txt`). Krój Marianne nie jest użyty — jego licencja zabrania użycia poza stronami państwa francuskiego.
- **Poprawka:** wpisanie imienia i nazwiska (np. „Marguerite Duras”) dawało mylący komunikat „Tutaj nazwiska nie odmieniamy”. Teraz: „Wpisz samo nazwisko, bez imienia — imię jest już podane nad zdaniem.” Test T08 obejmuje ten przypadek.

## 0.2.1 — 26.11.2026

Publikacja, uporządkowanie i audyt wersji 0.2. Interfejs, mechaniki, informacja zwrotna, ścieżki, filtry i zakres językowy bez zmian.

- **Dane:** `data/ONOMA_LOGOS_nazwiska.csv` jest kanonicznym bankiem; dane w `index.html` generuje `tools/build_data.py` (kontrola `--check` w CI).
- **CSV:** dodano kolumny `wymowa`, `oceniane`, `status_weryfikacji`, `podstawa_weryfikacji`, `korekta`; 81 rekordów indeksu dostało stałe ID (`idx-…`); zestawy rozdzielane ` | ` (etykieta „Sztuka, muzyka, film” zawiera przecinki); ujednolicono separator kodów źródeł.
- **Audyt normatywny** (`docs/AUDYT_NORMATYWNY.md`): 46 rekordów potwierdzonych źródłem, 82 zgodne z regułą, 3 wyłączone z oceny.
- **Korekta:** Courfeyrac, N. *Courfeyraciem* → *Courfeyrakiem*.
- **Wyłączone z oceny** (przeniesione do indeksu): Guillaume de Villon, François de Montcorbier, Jean Cotard.
- **Źródła:** FN opisane bibliograficznie (wyd. II, ISBN); usunięto odsyłacze do trzech niepublicznych dokumentów Google (DZU, GOR, FN) — źródło bez adresu wyświetla się jako tekst. Statusy rekordów w wykazie opisują wynik audytu.
- Testy danych i E2E, dokumentacja, karta projektu.

## 0.2 — wejście

Wersja przekazana z Dysku Logos (`archiwum/v0.2/`, tag `v0.2`).
