# Audyt normatywny — antroponimia i nazwy geograficzne (0.16.0, 09.12.2026)

Banki GPT z 9.12.2026: `data/import/<MODUŁ>_GPT_2026-12-09.csv` i `<MODUŁ>_reguly_GPT_2026-12-09.csv`
(IMIONA_OBCE, WLADCY, AZJATYCKIE, SKANDYNAWSKIE_NIDERLANDZKIE, MIEJSCOWOSCI, PANSTWA, MIASTA_SWIATA, GEOGRAFIA).
Polecenia i wzory: Dysk „ONOMA LOGOS/<MODUŁ>”. Import: `tools/migracja_016.py`.

## Weryfikacja
- Formy ocenianych rekordów przechodzą test regularności względem typu (`tests/test_dane.py`): biernik = mianownik w nazwach geograficznych męskich, nijakich i mnogich; -ami / -ach w nazwach mnogich; -ę / -ą w żeńskich na -a; odmiana przymiotnikowa z apostrofem (Harry’ego) i bez niego przy -ie (Charliego); liczebnik rzymski bez zmian.
- Wyjątki od wzorca, zgodne z normą: Ferenc → Ferencem (c = ts), Nobel → Nobla, Bruegel → Bruegla (ruchome e).
- Kontrola automatyczna: przyimek tylko w / we / na; nazwy mieszkańców wielką literą (RJP od 2026).

## Korekty
- Kody źródeł: UŁ → UL; PP pominięte; rekord bez kodu źródła → indeks (Czarnolas, Rysy).
- ~~Mieszkańcy miast (tp, ms) małą literą~~ — **błędna korekta, cofnięta w 0.17.0**: od 1.01.2026 RJP każe pisać nazwy mieszkańców miast, wsi, dzielnic i osiedli wielką literą (Krakowianin); GPT miał rację.
- Węgry: przyimek „na” (GPT: „na | we”).
- Jacques: narzędnik główny Jacques’em, „Jakiem” jako wariant dopuszczalny (GPT podał odwrotnie).
- Przeniesione z „niepewny” do `zgodny_z_regula` (formy regularne; wątpliwość GPT dotyczyła braku osobnego hasła, przyimka lub nazwy mieszkańca): Cesare, Giuseppe, André, René, Jean-Jacques, Jean-Luc, Strindberg, Abel, Brahe, Vinterberg, Edberg, Hammarskjöld, Stoltenberg, Barents, van Persie, Appel, Rutte, Grunwald, Kędzierzyn-Koźle, Sandomierz, Bahrajn, Filipiny, Sri Lanka, Wybrzeże Kości Słoniowej, Fidżi, Nowa Zelandia, Podhale, Kresy, Toskania, Prowansja, Katalonia, Kurdystan, Dallas, Las Vegas, Bordeaux, Rio de Janeiro.

## Poza oceną (indeks)
- Imiona obce: Jean-Pierre, Anne-Marie, Joe (Joe / Joego).
- Władcy: Ryszard Lwie Serce.
- Azjatyckie: Hokusai, Ōe, Tagore (Tagorego / Tagore’a).
- Skandynawskie: Kierkegaard, Munch, Fosse, Lie, Sandemose, Nesbø, Haaland, Borg (wymowa a zapis końcówek).
- Niderlandzkie: Merckx, Mulisch, Rieu.
- Miejscowości: Trzebież, Chyżne, Czarnolas, Hrebenne.
- Geografia: Poprad, Eufrat, Tygrys, Tyber, Balaton, Tanganika, Titicaca, Apeniny, Dolomity, Rysy, Mont Blanc, Olimp, Kilimandżaro (GPT nie podał form).

## Do decyzji
- Jacques: czy w ogóle dopuszczać „Jakiem” (GPT powołuje się na Dobry słownik).
- Nazwy mieszkańców poświadczone tylko w Dobrym słowniku — sprawdzić wyrywkowo w WSO przed użyciem na sprawdzianie.

## Uzupełnienie 0.17.0 (10.12.2026) — Dzielnice, ulice, obiekty

Bank GPT `data/import/MIASTO_OBIEKTY_GPT_2026-12-10.csv` (polecenie: Dysk ONOMA LOGOS/MIASTO_OBIEKTY), import `tools/migracja_017.py`.
- Statusy: potwierdzone źródłem 31, zgodne z regułą 71, niepewne 29 (poza oceną).
- Korekty: szablonowe opisy GPT („obiekt w mieście Warszawa”) zamienione na zwykłe („zamek w Warszawie”, „część Gdańska”).
- Poza oceną (przyimek lub forma bez jednoznacznego źródła): Kazimierz, Kleparz, Grzegórzki, Aleje Jerozolimskie, Aleje Ujazdowskie, Aleje Racławickie, Błonia Krakowskie, Łazienki Królewskie, Powązki Wojskowe, Jasna Góra, Kalwaria Zebrzydowska, Ogród Saski, Brama Floriańska, Cmentarz Rakowicki, Cmentarz Łyczakowski, Pałac Kultury i Nauki, Pałac Staszica, Pałac Krasińskich, Most Poniatowskiego, Most Grunwaldzki, Łazienki, Sukiennice, Barbakan, Biskupin, Majdanek, Żuraw, Birkenau, Dachau, Monte Cassino.
- Dwa przyimki: Wilanów, Białołęka (poradnia UW), Zamek Królewski, Zamek Ujazdowski.
- Do decyzji: „w Alejach” czy „na Alejach” Jerozolimskich (oba spotykane; GPT: niepewne); „na Kazimierzu” (krakowski uzus) — można przenieść do ocenianych po potwierdzeniu w poradni.
