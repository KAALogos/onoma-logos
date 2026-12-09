# Audyt normatywny — nazwiska włoskie i hiszpańskie (0.12.0, 09.12.2026)

Bank: `data/import/ITES_nazwiska_GPT_2026-12-09.csv` (GPT, 174 rekordy), reguły `ITES_reguly_GPT_2026-12-09.csv`. Import: `tools/migracja_ites.py`.

## Weryfikacja
- Wszystkie formy ocenianych rekordów przechodzą test regularności względem typu (`tests/test_dane.py`): it_i, it_o, it_e, it_a, it_fixed, it_female, es_con, es_o, es_a, es_e, es_female.
- Franco — nieodmienne: Poradnia UŁ przytacza WSO (forma nieodmienna); porada RJP (2003) wymienia „gen. Franco” jako wyjątek i zaleca odmianę Zapatero (Zapatera, Zapaterowi). Sprawdzone 09.12.2026.
- Ortograf.pl i artykuł o nazwiskach katalońskich (journals.akademicka.pl) nie są w wykazie źródeł; adresy zostają w uzasadnieniu rekordu.

## Poza oceną (indeks)
IT: Modugno, Petrarca, della Francesca, de’ Medici, D’Annunzio. ES: Castro (RJP: rzadko odmieniane), Murillo, Orozco, Sorolla, Calderón de la Barca, del Valle-Inclán, Di María, García Márquez, Ortega y Gasset, San Martín — powody w kolumnie `status`.

## Do decyzji
- Zapis Dali / Gaudi (bank GPT bez akcentu) obok Martí (z akcentem) — do ujednolicenia po sprawdzeniu w WSO.
