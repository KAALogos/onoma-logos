# Audyt normatywny — nazwiska polskie (0.9.0, 08.12.2026)

Bank: `data/import/PL_nazwiska_GPT_2026-12-08.csv` (GPT, według `POLECENIE_GPT_PL.md` na Dysku Logos), import `tools/import_gpt.py pl …`.

| Status | Liczba |
|---|---|
| potwierdzony_zrodlem | 14 |
| zgodny_z_regula | 115 |
| niepewny | 0 |

Podstawy: poradnie językowe UG i UW, NCK (Ojczysty – dodaj do ulubionych), Słownik nazwisk IJP PAN. Adres konkretnej porady jest w kolumnie `status` każdego rekordu.

## Sprawdzone
- Wszystkie formy przechodzą test regularności względem typu (`tests/test_dane.py`): przymiotnikowe -ego/-emu/-im (-ym), żeńskie przymiotnikowe -iej/-ej i -ą, -a i -o z B. -ę, N. -ą, -owa jak przymiotnik, -ówna/-ina/-anka jak rzeczownik, nazwiska kobiet na spółgłoskę bez zmian.
- Kozioł / Kozieł: forma główna z zachowanym tematem, wariant Kozła, Kozłowi, o Koźle (Poradnia UW preferuje zachowanie tematu i dopuszcza wariant).

## Do sprawdzenia przez Adama
- Brak bezpośrednich odwołań do WSO i RJP: GPT oparł się na poradniach. Warto potwierdzić w WSO kilka form z typu „zmiana tematu” (Węgiełek, Gajowiec, Czepiec).
- Liczba mnoga nie jest jeszcze ćwiczona — widoczna tylko w Odmień.
