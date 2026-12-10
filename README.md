# ONOMA LOGOS

Aplikacja do nauki odmiany nazwisk w języku polskim dla uczniów szkół podstawowych, licealistów i dorosłych. Wersja **0.3.0** obejmuje nazwiska francuskie i anglojęzyczne (przełącznik „Język nazwisk”).

**Aplikacja:** https://kaalogos.github.io/onoma-logos/

Jeden plik `index.html`, bez frameworków, serwera i zależności. Postęp ucznia zostaje w jego przeglądarce.

## Struktura

| Ścieżka | Zawartość |
| --- | --- |
| `index.html` | aplikacja (bloki `const people`, `meta`, `pending` są generowane — nie edytować ręcznie) |
| `data/ONOMA_LOGOS_nazwiska.csv` | **kanoniczny bank nazw** (460 rekordów: 212 francuskich, 248 anglojęzycznych; kolumna `jezyk`) |
| `docs/` | źródła, metodyka, audyt normatywny, stan projektu |
| `tools/build_data.py` | CSV → `index.html`; `--check` kontroluje zgodność |
| `tools/migracja_v021.py` | jednorazowa migracja 0.2 → 0.2.1 z zapisem decyzji audytu |
| `tools/migracja_en.py` | bank anglojęzyczny: reguły form, potwierdzenia źródłowe, indeks (przebudowuje wiersze `jezyk=en`) |
| `tests/` | testy danych i E2E (Playwright + Chromium) |
| `archiwum/v0.2/` | pliki wejściowe 0.2 z manifestem SHA-256; tag git `v0.2` |
| `PROJECT.md` | karta projektu (Logos Standards) |

## Zmiana banku nazw

1. Edytuj `data/ONOMA_LOGOS_nazwiska.csv` (separator `;`; zestawy rozdzielone ` | `, kody źródeł przecinkiem).
2. `python -I tools/build_data.py` — przebudowuje dane w `index.html`.
3. `python -I tests/test_dane.py` i `python -I tests/e2e.py`.

Rekord trafia do oceny automatycznej tylko z `oceniane=tak` i statusem `potwierdzony_zrodlem` albo `zgodny_z_regula`, z wypełnioną `podstawa_weryfikacji`. Korekta formy wymaga wpisu w kolumnie `korekta` z uzasadnieniem.

## Parametry adresu

Wspólne z Gramma Logos (odczytywane przy otwarciu strony, niezapisywane w przeglądarce; nieznane wartości są pomijane):

| parametr | wartości | działanie |
| --- | --- | --- |
| `poziom` | `sp46`, `sp78`, `lo`, `pro` | ścieżka: `sp46` i `sp78` → szkoła podstawowa (5 zadań, wybór), `lo` → liceum (domyślnie), `pro` → dorosły |
| `dzial` | klucz typu, np. `en_ay`, `tp_lm` | trening jednego typu odmiany; ustawia też moduł |
| `temat` | klucz zestawu, np. `goriot`, `tp_miasta_wojewodzkie` | trening jednego zestawu |
| `zadania` | 1–40 | liczba zadań w serii |
| `widok` | `uczen` (domyślnie), `tablica` | tablica: duże litery, bez przełączników i ustawień |

Przykład: `https://kaalogos.github.io/onoma-logos/?temat=tp_miasta_wojewodzkie&zadania=5&widok=tablica`.
Widok wewnętrzny (Mapa, Ćwicz, test działu) zostaje w części po `#`.

## Testy

```
python -I tests/test_dane.py
pip install playwright && python -m playwright install chromium
python -I tests/e2e.py            # lokalnie
python -I tests/e2e.py --url https://kaalogos.github.io/onoma-logos/ --links
```

Workflow `.github/workflows/testy.yml` uruchamia oba zestawy przy każdym pushu.

## Prawa

Kod i opracowanie: Logos (KAALogos). Repozytorium nie zawiera skanów, e-booków ani fragmentów książek chronionych prawem autorskim; *Formy i normy* (PWN) są przywołane bibliograficznie jako inspiracja metodyczna i źródło weryfikacji.

Krój Spectral (© The Spectral Project Authors, Production Type) — SIL Open Font License 1.1, `fonts/OFL-Spectral.txt`. Krój Libre Baskerville (© Pablo Impallari, Rodrigo Fuenzalida) — SIL Open Font License 1.1, `fonts/OFL-LibreBaskerville.txt`.
