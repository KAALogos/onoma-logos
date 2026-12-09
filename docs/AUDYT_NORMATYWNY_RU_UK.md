# Audyt normatywny — nazwiska rosyjskie i ukraińskie (0.13.0, 09.12.2026)

Bank: `data/import/RUUK_nazwiska_GPT_2026-12-09.csv` (GPT, 180 rekordów), reguły `RUUK_reguly_GPT_2026-12-09.csv`. Import: `tools/migracja_ruuk.py`.

## Weryfikacja
- Wszystkie formy ocenianych rekordów przechodzą test regularności względem typu (`tests/test_dane.py`).
- Błąd banku GPT poprawiony przy imporcie: przymiotnikowe na -y (Bezdomny, Bieły, Myrny, Chwylowy, Załużny) miały D/C/B na -yego/-yemu; poprawnie -ego/-emu jak w polskim przymiotniku (Wesoły → Wesołego).
- Adres reguł przymiotnikowych zamieniony na dokument RJP z wykazu źródeł.

## Poza oceną (indeks)
RU: Babel (Babela wg poradni / Babla wg Dobrego słownika), Wrubel, Mitta, Łuria, Tatiana Tołstoj (wahanie Tołstoj / Tołstaja). UK: Czornowił, Bohomołeć.
