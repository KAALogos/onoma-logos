# ONOMA LOGOS — stan projektu

**Data:** 01.12.2026 · **Wersja:** 0.5.0 (04.12.2026: uproszczony interfejs — 4 zakładki, jedna kolumna, ustawienia w pasku; 0.4.1: przełącznik języka w nagłówku i odrębny wygląd EN; 0.4.0: mapa kompetencji jako start, testy działów, odsyłacze FR↔EN, ustawienia zwijane na telefonie; 0.3.1: tryb angielski w barwach UK) · 0.3.0 — moduł angielski, opublikowany 02.12.2026 (commit `083e6f9`, `docs/AUDYT_NORMATYWNY_EN.md`); wcześniej 0.2.5 (ścieżki SP/LO/dorosły różnią się rodzajem zadań i podpowiedziami; 0.2.4: przyjmowanie form bez de, bez francuskich znaków i wariantu Moliera; 0.2.3: Wstecz, Enter → Następne, płeć na kliknięcie, nowe błędne formy w poprawianiu, prostsze rozpoznawanie typu; wcześniej 0.2.2: szata w barwach Francji, poprawka komunikatu przy wpisaniu imienia i nazwiska — `CHANGELOG.md`) · **Status odbioru:** DONE_PARTIAL (wdrożone i przetestowane; 1 zewnętrzny odsyłacz chwilowo niedostępny, warianty odmiany nieobsługiwane — patrz niżej)

- Aplikacja: https://kaalogos.github.io/onoma-logos/ (HTTP 200, kod produkcji identyczny z `index.html` w `main`, SHA-256 sprawdzony 26.11.2026)
- Repozytorium: https://github.com/KAALogos/onoma-logos (tag `v0.2` = wejście)

## Bank nazw (`data/ONOMA_LOGOS_nazwiska.csv`)

| | Liczba |
| --- | ---: |
| rekordy łącznie | 212 |
| oceniane automatycznie | 128 (640 form przypadków zależnych) |
| — potwierdzone źródłem | 46 |
| — zgodne z regułą | 82 |
| wyłączone jako niepewne (w indeksie) | 3 |
| indeks nazw z 0.2 (imiona, przydomki, postacie, nazwiska do sprawdzenia) | 81 |
| typy fleksyjne | 13 |
| źródła | 25 |
| zestawy | 8 lekturowych + 9 tematycznych (+ „Wszystkie”) |

Wejście 0.2: 131 treningowych + 81 uzupełniających = 212, 655 form, 13 typów, 25 źródeł — zmierzone (`tools/build_data.py --audit-v02`), zgodne z deklaracją.

## Moduł angielski (0.3.0, lokalnie)

| | Liczba |
| --- | ---: |
| rekordy anglojęzyczne | 248 |
| oceniane automatycznie | 214 (1070 form) |
| — potwierdzone źródłem | 52 |
| — zgodne z regułą | 162 |
| poza oceną: niepewne / indeks | 24 / 10 |
| typy fleksyjne / zestawy | 8 / 15 (+ „Wszystkie angielskie”) |
| nowe źródła | 12 (NCKS, WOL, 10 tekstowych) |

Testy: lokalnie (01.12.2026, Chrome 159) dane 13/13, E2E 16/16; CI dla `083e6f9` — sukces; produkcja (02.12.2026, kod identyczny z `main`) E2E 15/16 z kontrolą sieciową odsyłaczy: T12 FAIL tylko z powodu Project Gutenberg (HTTP 503 „Temporarily Down for Maintenance” także w zwykłej przeglądarce; dotyczy 1 odsyłacza FR i 6 nowych odsyłaczy EN do tekstów angielskich). NCK (Smith) i artykuł Wolańskich: HTTP 200. Otwarte: barwy Francji w nagłówku także w trybie angielskim; wymowa nazwisk angielskich niewypełniona; sporne typy (-ey = i, -ie, -ke, -th) — § 6 audytu.

## Zweryfikowane reguły

RJP § 10.2.1 pkt 1–5 (wersja od 1.01.2026, odczyt z PDF), PV (Obrębska-Woźniczka), *Formy i normy* wyd. II (klucz ćwiczeń onomastycznych), poradnie UW, UŁ, NCK, Dobry słownik. Szczegóły i lista rekordów: `docs/AUDYT_NORMATYWNY.md`.

## Korekty merytoryczne 0.2.1

1. Courfeyrac, N.: *Courfeyraciem* → *Courfeyrakiem* (RJP pkt 2, PV, FN).

Wyłączone z oceny: Guillaume de Villon, François de Montcorbier, Jean Cotard (średniowieczne miana, odmiana nierozstrzygnięta).

## Nierozstrzygnięte problemy normatywne

1. Dopuszczalne warianty (brak odmiany nazwiska przy odmienionym imieniu: Rimbaud, Monet, Camus, Dumas, Depardieu, Duruy) nie są przyjmowane jako poprawne — aplikacja zna jedną formę. Od 0.2.4 przyjmowane są natomiast formy bez cząstki *de*, bez francuskich znaków oraz warianty *Moliera*, *Balzaka* (`docs/AUDYT_NORMATYWNY.md` § 6a).
2. Hugo: bank — nieodmienne (PV, FN); *Hugona* odnotowane w FN jako spotykane.
3. Interpretacja uwagi RJP pkt 3 (pomijanie e i apostrofu w N./Ms. tylko przy zmianie tematu).
4. Typ wymowy Bergson, Michel, Grand — wpływa tylko na zadanie „Rozpoznawanie typu”.
5. Rieux — poza oceną (jak w 0.2).
6. 81 rekordów indeksu bez weryfikacji fleksyjnej.

## Wersja 0.2.3 — wdrożenie 27.11.2026

Commit `de3c7c3`. Testy danych 11/11; E2E lokalnie 15/15 (T08 obejmuje poprawianie błędu na 640 zadaniach, Enter → Następne, Wstecz, płeć); CI 15/15; produkcja 15/15, kod identyczny z `main`. Kontrast AA sprawdzony na 4 nowych ekranach × 2 szerokości.

## Wersja 0.2.2 — wdrożenie 27.11.2026

Commit `35e0bd8`: białe tło, tekst czarny, nagłówki Bleu France, akcenty Rouge Marianne, krój Spectral (OFL, `fonts/`); komunikat „Wpisz samo nazwisko” przy wpisaniu imienia i nazwiska. Wyniki: testy danych 11/11; E2E lokalnie 15/15; CI 15/15; produkcja (Pages, kod identyczny z `main`, czcionka HTTP 200) 15/15 bez kontroli sieciowej odsyłaczy. Kontrast WCAG AA sprawdzony na 5 ekranach × 2 szerokości.

## Wyniki testów (26.11.2026)

**Dane** — `python -I tests/test_dane.py`: **11/11 PASS** (zgodność HTML↔CSV, schemat i kody źródeł, unikalność 212 ID, liczby, wyłączenia, regularność 640 form względem typu, apostrof U+2019, korekty z podstawą, źródła HTML↔MD, brak odsyłaczy niepublicznych, SHA-256 archiwum).

**E2E** — Playwright, `tests/e2e.py`:

| Test | Lokalnie (Chrome 159, serwer HTTP) | Produkcja (Chrome 159, Pages) | CI (Chromium z Playwright, ubuntu) |
| --- | --- | --- | --- |
| T01 start bez błędów konsoli | PASS | PASS | PASS |
| T02 wszystkie zakładki (7) | PASS | PASS | PASS |
| T03 filtry typów i przypadków | PASS | PASS | PASS |
| T04 zestawy lekturowe/tematyczne (17) | PASS | PASS | PASS |
| T05/T06 5 mechanik + diagnoza, odpowiedzi dobre i złe | PASS | PASS | PASS |
| T07 równoważne apostrofy ’ ' ‘ ʼ | PASS | PASS | PASS |
| T08 informacja zwrotna wg rodzaju błędu | PASS | PASS | PASS |
| T09 zapis postępu, powtórka błędów | PASS | PASS | PASS |
| T10 wyszukiwarka | PASS | PASS | PASS |
| T11 atlas reguł | PASS | PASS | PASS |
| T12 odsyłacze | PASS (bez sieci) | **FAIL**: 24/25 HTTP 200; gutenberg.org — 503 „Temporarily Down for Maintenance” | bez sieci |
| T13, T14 zgodność HTML↔CSV, unikalne ID | PASS (testy danych) | — | PASS |
| T15 pusty wynik filtrowania | PASS | PASS | PASS |
| T16 telefon 375 / tablet 768 / komputer 1280 | PASS | PASS | PASS |
| T17 dostępność podstawowa | PASS | PASS | PASS |

Uwaga CI: pierwszy przebieg (commit `e952f70`) — 14/15; T05 nie przeszedł z powodu błędu w teście (dopasowanie podciągu przy wyborze „Hugo” klikało „Hugo’a”). Selektor poprawiono na dopasowanie dokładne i dodano deterministyczny przypadek Hugo; przebieg CI dla commita `6b7cb47` (Chromium 156 z Playwright): **15/15 PASS**.

Odsyłacze: Collège de France nie odpowiada klientom skryptowym w części prób (timeout), w przeglądarce otwiera się poprawnie. 404 `/favicon.ico` to automatyczne żądanie przeglądarki — aplikacja nie deklaruje ikony (nie dodawano jej, bo ikonografia jest zamrożona).

Dostępność — zakres sprawdzony: etykiety pól, nazwy przycisków, `lang=pl`, `aria-live`, zatwierdzanie Enterem, nawigacja klawiaturą, widoczny fokus (3 px), kontrast WCAG AA widocznego tekstu, brak przewijania poziomego, przyciski ≥ 24 px. Niesprawdzone: czytnik ekranu, pełny audyt axe/WCAG.

## Ograniczenia

- Liczba pojedyncza, pięć przypadków zależnych; brak wołacza i liczby mnogiej.
- Jedna forma wzorcowa na zadanie; jako poprawne przyjmowane też zapisy bez *de*, bez francuskich znaków i warianty *Moliera*, *Balzaka* (z dopiskiem). Pozostałe warianty (np. nieodmienne nazwisko przy odmienionym imieniu) — nieobsługiwane.
- Postęp tylko w przeglądarce ucznia; brak panelu nauczyciela.
- Wymowa orientacyjna tylko dla 53 ocenianych nazwisk z banku wcześniejszego.
- Formy „zgodne z regułą” nie mają indywidualnego hasła słownikowego.

## Backlog (nie realizować bez polecenia)

1. Pełna weryfikacja francuskiego banku (82 rekordy z reguły, 81 w indeksie, 3 wyłączone).
2. Obsługa dopuszczalnych wariantów odmiany.
3. Wołacz i liczba mnoga.
4. Wymowa i transkrypcja fonetyczna.
5. Ćwiczenia redakcyjne.
6. Uzasadnianie poprawności przez ucznia.
7. Rozwój adaptacyjności.
8. Panel nauczyciela.
9. Integracja z LingLogos.
10. Kolejne języki (angielski — od 0.3.0).

## Źródła

`docs/ONOMA_LOGOS_zrodla.md` (25 pozycji). DZU i GOR to wewnętrzne opracowania szkolne — w wersji publicznej bez odsyłacza.

## Ewidencja

Logos Registry (`KAALogos/logos-lab`, `registry/data/snapshot.json`): rekord `github:KAALogos/onoma-logos`.
