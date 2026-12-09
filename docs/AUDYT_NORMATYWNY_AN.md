# Audyt normatywny — imiona starożytne (0.15.0, 09.12.2026)

Bank: `data/import/AN_nazwy_GPT_2026-12-09.csv` (GPT, 157 rekordów), reguły `AN_reguly_GPT_2026-12-09.csv`. Import: `tools/migracja_an.py`.

## Weryfikacja
- Formy ocenianych rekordów przechodzą test regularności względem typu (`tests/test_dane.py`); Aleksander (e ruchome) wyłączony z testu wzorca spółgłoskowego.
- 28 rekordów „niepewny” z uzasadnieniem „nie potwierdzono indywidualnie oboczności” przeniesiono do `zgodny_z_regula`, bo miejscownik i wołacz zgadzają się z regularną obocznością (r:rz, t:ci, d:dzi, k:c, ch:sz, st:ści, l → -u): Tantal, Hezjod, Herodot, Plaut, Epikur, Heraklit, Demokryt, Ksenofont, Hektor, Nestor, Ikar, Seneka, Jokasta, Eurydyka, Andromacha, Kasandra, Klitajmestra, Elektra, Fedra, Pandora, Andromeda, Leda, Hera, Afrodyta, Artemida, Westa, Flora, Kleopatra.
- Reguła an_irr: usunięte zdanie o sposobie ćwiczenia.

## Poza oceną (indeks)
Merkury, Gaja, Dydona.

## Do decyzji
- Wenus jako nieodmienna (GPT: WSJP); w tekstach spotyka się też dopełniacz Wenery — sprawdzić w WSO.
