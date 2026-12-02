# ONOMA LOGOS — audyt normatywny nazwisk anglojęzycznych (0.3.0)

**Data:** 01.12.2026 · **Zakres:** nazwiska anglojęzyczne, liczba pojedyncza, przypadki D, C, B, N, Ms (M. = forma podstawowa) · **Dane:** `data/ONOMA_LOGOS_nazwiska.csv` (wiersze `jezyk=en`), decyzje w `tools/migracja_en.py`.

## 1. Podstawa

| Kod | Źródło | Rola |
| --- | --- | --- |
| RJP | Zasady pisowni i interpunkcji polskiej, § 10.2.1 pkt 1–4 (wersja od 1.01.2026), odczyt z PDF | norma: pisownia oryginalna (Potter, Smith; Szekspir albo Shakespeare, Waszyngton albo Washington), pkt 2 (Spencer, Macaulay), pkt 3 (Moore’a, o Moorze), pkt 4 (Christie, Fleury) |
| FN | Formy i normy, wyd. II (PWN 2014, e-book 2017), rozdz. 5 „Poprawność fleksyjna – nazwy własne”, ćw. I–XX i klucz | formy potwierdzone dla konkretnych nazwisk; w repozytorium tylko numery ćwiczeń, bez tekstu książki |
| NCKS | NCK, „Odmieniamy nazwiska: pan i pani Smith” | Smitha, o Smicie (wymowa [smit]) albo o Smisie ([smis]); w jednym tekście jedna forma |
| UW | Poradnia UW — nazwiska żeńskie | nazwiska kobiet bez -a nieodmienne |
| WOL | E. Wolańska, A. Wolański, Poradnik Językowy 3/2025 | opis uzusu i **postulat** zmiany zapisu (np. Casey’ego, Coetzee’ego); nie kodyfikacja — użyty tylko do opisu sporów i uzusu (Clooney, Shelley, Kelly, Galsworthy, Montgomery) |

Rozdziałów 4, 16, 17 FN i wcześniejszego audytu (`FORMY_NORMY_AUDYT_NORMATYWNY.md`, prywatny) nie użyto do ustalania form — dotyczą innych zagadnień. Materiały szkolne (przekłady Barańczaka, Rok 1984) nie były odczytywane; źródła występowania postaci lekturowych to wydania angielskie w domenie publicznej (Gutenberg) albo opis bibliograficzny bez odsyłacza.

## 2. Typy fleksyjne

| Typ | Rekordy | Reguła i podstawa |
| --- | ---: | --- |
| Spółgłoska na końcu | 129 | RJP pkt 2; FN (Becketcie, Watcie, Millu) |
| -ay, -ey, -oy | 22 | RJP pkt 2 (Macaulay); FN (Disneya, McCartneyu, Berkeleyem) |
| Nieme -e | 26 | RJP pkt 3 i uwaga (Moore’a, o Moorze); FN (Joysie, Capocie, Greene’em, Cole’em) |
| -y po spółgłosce | 7 | RJP pkt 4; FN (Kennedy’ego, Kennedym, Kelly’ego, Rorty’ego) |
| -ie, -ee, -e wymawiane jak i | 5 | RJP pkt 4 (Christie); FN (Lauriemu, Swayzem) |
| Końcowe -a | 1 | FN rozdz. 5, wzór Wajda |
| Nieodmienne | 2 | FN (Defoe, Donahue bez odmiany) |
| Nazwiska kobiet | 22 | Poradnia UW; FN (Winfrey, Swinton, Grey) |

Reguły miejscownika w typie „Spółgłoska na końcu”: -t/-tt → -cie (Becketcie, Watcie, Roosevelcie), -st → -ście (Froście), -d → -dzie (Fordzie), -r → -rze (Potterze), -n, -m, -p, -s, -f → -ie, -k, -g, -l, -ch, -sh → -u (Churchillu, Bushu); narzędnik po -k, -g: -iem (Welbeckiem). Nieme -e: miejscownik bez e i apostrofu, gdy zmienia się zapis (Moorze, Joysie, Humie, Wildzie, Capocie); po -le apostrof zostaje (Doyle’u, Gable’u) — analogicznie do *o Corneille’u* w części francuskiej.

**Kontrprzykłady w banku:** nazwiska kobiet (Austen, Woolf, Christie — Agatha) bez odmiany obok męskich Christie (Linford — Christiego) i Shelley (Percy — Shelleya); Defoe i Donahue nieodmienne mimo zakończenia na -e; Obama odmieniany jak polskie rzeczowniki na -a.

## 3. Formy potwierdzone w źródłach (status `potwierdzony_zrodlem`, 52 rekordy)

| Rekord | Źródło | Co potwierdzono |
| --- | --- | --- |
| Winston Smith | NCKS | D., Ms. (o Smicie / o Smisie) |
| Adam Smith | NCKS | D., Ms. (o Smicie / o Smisie) |
| Harry Potter | FN | D. (ćw. II) |
| James Joyce | FN | Ms. (ćw. I, VI, XVIII) |
| Samuel Beckett | FN | Ms. (ćw. I, VIII) |
| James Watt | FN | Ms. (ćw. I) |
| Harry Little (detektyw z ćwiczenia) | FN | D., C. (ćw. I) |
| Clark Gable | FN | D. (ćw. I) |
| John F. Kennedy | FN | D., N. (ćw. I, VI, X) |
| Jimmy Carter | FN | D. lm. (ćw. I) |
| Ray Charles | FN | D. (ćw. II) |
| Charlie Chaplin | FN | N. (ćw. II) |
| Jesse James | FN | D. (ćw. II, X) |
| Robert Ford | FN | D. (ćw. II) |
| Patrick Swayze | FN | N. (ćw. II) |
| Truman Capote | FN | D., Ms. (ćw. III) |
| Wayne Rooney | FN | D. (ćw. IV) |
| Danny Welbeck | FN | D. (ćw. IV) |
| Gareth Bale | FN | D. (ćw. IV) |
| Tom Cruise | FN | C. (ćw. IV) |
| Hugh Laurie | FN | C. (ćw. IV) |
| Oprah Winfrey | FN | C. bez odmiany (ćw. IV) |
| Tilda Swinton | FN | C. bez odmiany (ćw. IV) |
| Jennifer Grey | FN | D. bez odmiany (ćw. II) |
| Isaiah Berlin | FN | D. (ćw. IV) |
| Willard Van Orman Quine | FN | D. (ćw. IV) |
| Richard Rorty | FN | D. (ćw. IV) |
| William Butler Yeats | FN | D. (ćw. IV) |
| David Hume | FN | D. (ćw. VI) |
| George Edward Moore | RJP, FN | D., C., N., Ms. (RJP pkt 3); D. (FN ćw. VI) |
| George Berkeley | FN | N. (ćw. VI) |
| John Stuart Mill | FN | Ms. (ćw. VI) |
| Walt Disney | FN | D. (ćw. VI) |
| Lynn White | FN | D. (ćw. VI, X) |
| Cone (zawodnik z ćwiczenia) | FN | C. (ćw. VI) |
| Benny Lesney | FN | D. (ćw. VIII) |
| George Boley | FN | D. (ćw. VIII) |
| Daniel Defoe | FN | D. bez odmiany (ćw. VIII) |
| Gene Kelly | FN | D. (ćw. VIII) |
| Paul McCartney | FN | Ms. (ćw. VIII) |
| Jimi Hendrix | FN | Ms. (ćw. VIII: o Hendriksie / o Hendrixie) |
| Bob Dole | FN | D. (ćw. VIII) |
| Gary Pete Donahue | FN | N. bez odmiany (ćw. VIII) |
| Philip Boyes | FN | D. (ćw. X) |
| Billy Wilder | FN | D. (ćw. X) |
| Graham Greene | FN | N. (ćw. X — nazwisko Greene, inna osoba) |
| Nat King Cole | FN | N. (ćw. X — nazwisko Cole, inna osoba) |
| Joseph Conrad | FN | N. (ćw. X) |
| Ernest Hemingway | FN | D. (ćw. XVIII) |
| William Thackeray | FN | D. (ćw. XX) |
| Herbert Spencer | RJP | D., C., N., Ms. (pkt 2) |
| Thomas Macaulay | RJP | D., C., N., Ms. (pkt 2) |
| Linford Christie | RJP | D., C., N., Ms. (pkt 4, wzór Christie) |
| William Shakespeare | RJP | pisownia oryginalna i spolszczona Szekspir (pkt 1) |
| George Washington | RJP | pisownia oryginalna i spolszczona Waszyngton (pkt 1) |
| John Galsworthy | WOL | opis uzusu: wymowa i zapis typu Kennedy’ego |
| George Clooney | WOL | opis uzusu: odmiana rzeczownikowa jak Disney |
| Percy Bysshe Shelley | WOL | opis uzusu: odmiana rzeczownikowa jak Disney |
| Bernard Montgomery | WOL | opis uzusu: Montgomery’ego, Montgomerym |

Status `zgodny_z_regula` mają tu: rekordy z WOL (opis uzusu, nie kodyfikacja), Shakespeare i Washington (RJP potwierdza pisownię, nie formy przypadków) oraz Carter (FN podaje tylko liczbę mnogą). Pozostałe formy tych nazwisk wynikają z reguły typu.

## 4. Formy z reguły (status `zgodny_z_regula`, 162 rekordy)

Nazwiska bez osobnego hasła w odczytanych źródłach; formy wyprowadzone z reguły RJP § 10.2.1 i wzorców FN (funkcje `forms_*` w `tools/migracja_en.py`, sprawdzane testem „Regularność form względem typu fleksyjnego”). Warianty przyjmowane obok formy wzorcowej: Smith (o Smisie — NCK), Hendrix (o Hendriksie — FN), Shakespeare (Szekspir — RJP pkt 1), Washington (Waszyngton — RJP pkt 1).

## 5. Poza oceną automatyczną (34)

| Nazwa | Status | Powód |
| --- | --- | --- |
| O’Brien (Rok 1984) | niepewny | Apostrof jest częścią nazwiska (O’Briena, o O’Brienie); zadania o apostrofie końcówki dałyby błędne rozstrzygnięcie. |
| Ampleforth (Rok 1984) | niepewny | Zakończenie -th: miejscownik zależy od wymowy (por. NCK: o Smicie / o Smisie); brak źródła dla tego nazwiska. |
| Ebenezer Scrooge | niepewny | Nieme -e po [dż]: brak źródła dla N. i Ms. |
| Makbet (Macbeth) | indeks | Postać tytułowa; w przekładach polskich forma spolszczona Makbet (Makbeta, o Makbecie). |
| Makduf (Macduff) | indeks | Postać szkocka; zapis w przekładach do sprawdzenia w tekście lektury. |
| Banko (Banquo) | indeks | Imię postaci; w przekładach spolszczone. |
| Rosencrantz | indeks | Nazwisko duńsko-niemieckie w dramacie angielskim; nie typ angielski. |
| Guildenstern | indeks | Nazwisko duńsko-niemieckie w dramacie angielskim; nie typ angielski. |
| Kapuleci (Capulet) | indeks | Ród włoski (Capuleti); w przekładach Kapuleci. |
| Montekowie (Montague) | indeks | Ród włoski (Montecchi); w przekładach Montekowie. |
| Poloniusz (Polonius) | indeks | Imię łacińskie, w przekładach spolszczone. |
| Gilbert Blythe | niepewny | Nieme -e po -th: brak źródła dla N. i Ms. |
| Rachel Lynde | indeks | W polskich przekładach nazwisko zmienione (pani Linde); do sprawdzenia w wydaniu szkolnym. |
| Lord Voldemort | niepewny | Pseudonim o wymowie niepewnej (z niemym t lub bez); od niej zależy miejscownik. |
| Digory Kirke | niepewny | Nieme -e po k: brak źródła dla N. (Kirke’em / Kirke’iem) i Ms. |
| John Locke | niepewny | FN potwierdza D. Locke’a (ćw. VI); dla N. i Ms. po -ke brak źródła. |
| William Blake | niepewny | FN potwierdza D. Blake’a (ćw. VIII); dla N. i Ms. po -ke brak źródła. |
| Robert Hooke | niepewny | Nieme -e po k: brak źródła dla N. i Ms. |
| Edgar Allan Poe | niepewny | FN podaje D. Poego albo Poe (ćw. XVIII); paradygmat i status wariantów do rozstrzygnięcia. |
| Christopher Marlowe | niepewny | FN: D. Marlowe’a, Ms. o Marlowe (ćw. III — zakończenie wymawiane [ou], Ms. = M.); typ nieopisany w RJP. |
| Andrew Monroe | niepewny | FN dopuszcza D. Monroe’a i Monroego (ćw. I); dwa wzorce odmiany. |
| George Bernard Shaw | niepewny | FN: D. Shawa albo Shaw (ćw. IV); Ms. przy zakończeniu wymawianym jak samogłoska niepewny. |
| Samuel Taylor Coleridge | niepewny | Nieme -e po [dż]: brak źródła dla N. i Ms. |
| William Wordsworth | niepewny | Zakończenie -th: miejscownik zależy od wymowy; brak źródła. |
| D.H. Lawrence | niepewny | Nieme -e po -nc: Ms. (o Lawrensie?) bez źródła. |
| Jeremy Bentham | niepewny | Zakończenie -tham (wymowa [tam] lub [θam]); brak źródła. |
| Clement Attlee | niepewny | Zakończenie -ee wymawiane jak i: zapis odmiany sporny (PWN: jak Coetzee — Coetzeego; WOL: postulat Coetzee’ego). |
| Benjamin Disraeli | niepewny | Nazwisko pochodzenia włosko-żydowskiego zakończone na -li (por. FN: Batollego); brak źródła. |
| Orville Wright | niepewny | Nieme gh: Ms. (o Wrighcie?) bez źródła. |
| Nicolas Cage | niepewny | Nieme -e po [dż]: brak źródła dla N. i Ms. |
| Kevin Spacey | niepewny | RJP pkt 2: Spaceya (odmiana rzeczownikowa); WOL opisuje utrwalony uzus Spacey’ego. Do rozstrzygnięcia. |
| Leonardo DiCaprio | indeks | Nazwisko włoskie; FN: Leonardowi DiCaprio bez odmiany (ćw. IV). |
| Johnny Staircase | niepewny | Postać zmyślona z ćwiczenia; FN: D. Staircase’a (ćw. VIII); Ms. po -se bez źródła. |
| John Maxwell Coetzee | niepewny | Pisarz południowoafrykański, nazwisko pochodzenia niderlandzkiego. FN: D. Coetzeego (ćw. IV); WOL: postulat Coetzee’ego. |


## 6. Nierozstrzygnięte problemy normatywne

1. **-ey/-ay wymawiane jak i** (Bradley, Presley, Huxley, Weasley, Dursley, Marley, Halley, Dewey, Murray): RJP pkt 2 i FN — odmiana rzeczownikowa bez apostrofu (Bradleya); WOL opisuje dla części takich nazwisk utrwalony uzus przymiotnikowy (Spacey’ego, Casey’ego) i postuluje zmianę zapisu. Bank stosuje RJP; Spacey poza oceną.
2. **-ie, -ee, -e = i** (Laurie, Bowie, Pevensie, Swayze): bank stosuje RJP pkt 4 (Christiego); WOL postuluje Christie’ego, Swayze’ego. Coetzee i Attlee poza oceną.
3. **Nieme -e po k, [dż], th** (Locke, Blake, Scrooge, Coleridge, Blythe) — narzędnik i miejscownik bez źródła.
4. **-th** (Smith, Ampleforth, Wordsworth): miejscownik zależy od wymowy. Smith oceniany z dwoma wariantami (NCK); pozostałe poza oceną.
5. **Miejscowniki typu Whicie, Cruisie, Conie**: konsekwencja uwagi RJP pkt 3 (por. FN: Capocie, Joysie), bez osobnego potwierdzenia dla tych nazwisk.
6. **Postacie Szekspira** w przekładach polskich mają formy spolszczone (Makbet, Kapuleci, Montekowie) — w indeksie, bez oceny.
7. **Wymowa** — kolumna `wymowa` pusta dla nazwisk angielskich; typ przypisano według wymowy powszechnie przyjętej w polszczyźnie, bez źródła wymowy dla każdego nazwiska.
