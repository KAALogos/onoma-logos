# Zmiany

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
