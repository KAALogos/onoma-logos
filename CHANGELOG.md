# Zmiany

## 0.18.0 — 10.12.2026

- Parametry adresu wspólne z Gramma Logos: `?poziom=sp46|sp78|lo|pro`, `?dzial=<typ>`, `?temat=<zestaw>`, `?zadania=<liczba>`, `?widok=uczen|tablica`. Nauczyciel może podać uczniom link do konkretnego działu albo zestawu z ustaloną liczbą zadań; poziom z adresu nie jest zapamiętywany. Opis i przykłady: README.
- Widok tablicy: duże litery zadania, polecenia i przycisków, bez przełączników modułów i ustawień.
- Test E2E T33.

## 0.17.0 — 10.12.2026

Nazwy geograficzne:
- Nowe ćwiczenia we wszystkich modułach geograficznych: **Gdzie?** (przyimek w / we / na z miejscownikiem: Byliśmy w Kielcach, na Węgrzech), **Mieszkaniec**, **Mieszkanka** i **Przymiotnik** (To rodowity kielczanin; Ten zwyczaj jest typowo kielecki). Wpisywanie i wybór z listy; filtry w ustawieniach obok przypadków.
- Ocena sprawdza przyimek (osobny komunikat, gdy go brak albo jest zły przy dobrej formie) i wielką literę: mieszkańcy miast, wsi i dzielnic małą, mieszkańcy państw, krain i wysp wielką; przymiotniki małą. Przy dwóch dopuszczalnych przyimkach (na Białorusi / w Białorusi) przyjmowane są oba.
- **Dzielnice, ulice, obiekty** — nowy, piąty moduł grupy (131 nazw, 102 oceniane): dzielnice męskie, żeńskie, nijakie i w liczbie mnogiej (na Mokotowie, na Woli, na Bemowie, na Bałutach), ulice przymiotnikowe (na Piotrkowskiej), ulice i place w mianowniku (na Nowym Świecie, na Placu Zamkowym), nazwy z członem w dopełniaczu (na Kopcu Kościuszki, w Pałacu Kultury i Nauki), obiekty (na Wawelu) i nazwy nieodmienne (na Westerplatte). Dwa przyimki tam, gdzie poradnia UW dopuszcza oba (w / na Wilanowie, w / na Białołęce). Pisownia według zasad RJP od 1.01.2026 (Plac Zamkowy, Aleje Jerozolimskie).

Korekta:
- **Nazwy mieszkańców miast, wsi i dzielnic wielką literą** (Krakowianin, Kielczanin, Mokotowianin) — zgodnie z zasadami RJP obowiązującymi od 1.01.2026. W 0.16.0 nazwy mieszkańców miejscowości polskich i miast świata błędnie zamieniono na małą literę; poprawione 314 form.

Pozostałe:
- Testy: E2E T32 (ćwiczenia geograficzne); zmienna ONOMA_ONLY uruchamia wybrane testy.

## 0.16.0 — 09.12.2026

Antroponimia (domknięcie):
- **Imiona obce** (grupa Imiona): 170 imion w 10 działach, z wołaczem — spółgłoska (Jean → o Jeanie), nieme -e (Pierre → Pierre’a, Jacques → Jacques’em), -y (Harry → Harry’ego, Charlie → Charliego), -o (Pablo, Bruno), męskie na -a (Nikita), -i / -e (Giovanni, Dante, André → Andrégo), złożone (Jean-Jacques, Jean-Luc), żeńskie na -a, na -e i nieodmienne (Ingrid, Carmen).
- **Władcy i święci** (grupa Imiona): 129 nazw w 8 działach — liczebnik (Ludwik XIV → Ludwika XIV, czyt. Czternastego), przydomek przymiotnikowy (Karol Wielki → Karola Wielkiego), rzeczownikowy (Władysław Łokietek → Łokietka), nieodmienny, wyrażenie z przyimkiem (Tomasz z Akwinu), partykuła obca (Leonardo da Vinci, Joanna d’Arc), nazwa rodowa (Zygmunt III Waza), dwa imiona.
- **Nazwiska azjatyckie** (77): chińskie, japońskie, koreańskie, wietnamskie, indyjskie — -a (Kurosawa → Kurosawy), -i (Murakami → Murakamiego), spółgłoska (Kim → Kima), dwuczłonowe (Mao Zedong), nazwiska kobiet.
- **Nazwiska skandynawskie** (55) i **niderlandzkie** (66): -sen / -son (Andersen → o Andersenie), spółgłoska (Strindberg → o Strindbergu, Nobel → Nobla), van / de (van Gogh → van Gogha), nazwiska kobiet.

Toponimia — nowa grupa **Nazwy geograficzne**:
- **Miejscowości polskie** (133, 10 działów): -ów / -in (Kraków), dopełniacz -a i -u (Gdańska, Sopotu), zmiana tematu (Białystok → Białegostoku), żeńskie (Warszawa, Łódź), nijakie (Gniezno → w Gnieźnie), przymiotnikowe (Zakopane → w Zakopanem), tylko liczba mnoga (Kielce → Kielc), złożone (Bielsko-Biała, Nowy Sącz).
- **Państwa i krainy** (156): tylko liczba mnoga (Węgry → na Węgrzech), -ia / -ja, nijakie (Podhale), nieodmienne (Peru, Chile), wieloczłonowe, wybór przyimka w / na.
- **Miasta świata** (148): egzonimy (Mediolan, Kolonia, Ratyzbona), nazwy obce odmienne (Madryt → w Madrycie) i nieodmienne (Monachium, Chicago), wieloczłonowe (Nowy Jork → w Nowym Jorku), tylko liczba mnoga (Ateny), zmiana tematu (Lwów → we Lwowie).
- **Rzeki, góry, wyspy** (122): Wisła, Bug, Ren, Tatry → w Tatrach, Morskie Oko, Hel → na Helu.
- Zdania w ćwiczeniach z nazwami geograficznymi: „Szukam na mapie …”, „Widzę na mapie …”, „Zachwycam się …”, „Byliśmy w / na …” (przyimek z bazy); bez pytania o płeć; pytania pomocnicze „czego? co? czym?”.
- Karta Odmień: miejscownik z przyimkiem, nazwy mieszkańców i przymiotnik (Kielce → w Kielcach, kielczanin, kielczanka, kielecki).
- Nowe źródło: KSNG (Urzędowy wykaz polskich nazw geograficznych świata).

Pozostałe:
- Korekty banków GPT: nazwy mieszkańców miast małą literą (krakowianin), Węgry tylko „na”, Jacques: narzędnik główny Jacques’em; 36 pozycji „niepewnych” z regularnymi formami przeniesionych do ocenianych (lista w docs/AUDYT_NORMATYWNY_016.md).
- Nagłówek na telefonie: cztery grupy w dwóch rzędach; skróty modułów od czterech pozycji w grupie.
- Testy: regularność form nowych typów, E2E T30 (antroponimia) i T31 (nazwy geograficzne).

## 0.15.0 — 09.12.2026

- **Imiona starożytne** (grupa Imiona, obok imion polskich): 154 postacie w 11 działach, z wołaczem — -es (Sokrates → o Sokratesie, Sokratesie!), -on (Platon, Kreon), -eus / -eusz (Zeus → Zeusie, Odyseusz → Odyseuszu), -usz (Owidiusz), -us (Brutus), inna spółgłoska (Homer → o Homerze, Herodot → o Herodocie), -y (Horacy → Horacego), męskie na -a (Seneka → o Senece), temat nieregularny (Apollo → Apollina / Apolla), żeńskie na -a (Antygona → o Antygonie, Antygono!), nieodmienne (Wenus, Erato). Zestawy: filozofowie, pisarze, władcy, bogowie, herosi, bohaterowie lektur.
- Nowe źródła: IJPG (IJP PAN, Gramatyka — fleksja), WSJP (Wielki słownik języka polskiego PAN).
- 28 pozycji, które GPT oznaczył jako niepewne tylko z powodu oboczności w miejscowniku (Hektorze, Kleopatrze, Herodocie), przeszło do ocenianych po sprawdzeniu regularnej oboczności skryptem.
- Przełącznik w grupie Imiona: „Polskie” i „Starożytne”; skróty na telefonie tylko w grupach z wieloma językami.
- Testy: regularność form AN, E2E T29.

## 0.14.0 — 09.12.2026

- **Nazwiska węgierskie:** 62 nazwiska w 7 działach — spółgłoska (Liszt → o Liszcie, Bartók → Bartókiem), dwuznak -ly, -ny, -gy (Nagy → Nagya, o Nagyu; Kodály), -i / -y (Petőfi → Petőfiego, Horthy → Horthyego), -a (Varga → o Vardze), spolszczone (Batory → Batorego, Nemeczek → Nemeczka), nazwiska kobiet (Karikó, Szabó bez odmiany).
- **Nazwiska czeskie:** 64 nazwiska w 6 działach — spółgłoska (Dvořák → o Dvořáku), ruchome e (Čapek → o Čapku, Havel → Havla), -a (Kundera → o Kunderze, Mácha → o Másze), przymiotnikowe (Novotný → Novotnego, Komeński), nazwiska kobiet na -ová / -á (Navrátilová → Navrátilovej, Ledecká → Ledeckiej) i inne.
- Korekta banku GPT: Dózsa → Dózsy w celowniku i miejscowniku.
- Szaty: węgierska (czerwień, biel, zieleń), czeska (błękit i czerwień).
- Przełącznik języków: na telefonie skróty (fr., ang., …, czes.) z pełną nazwą dla czytników ekranu; na tablecie po 5 w rzędzie.
- Testy: regularność form HU/CS, E2E T28.

## 0.13.0 — 09.12.2026

- **Nazwiska rosyjskie:** 85 nazwisk w 9 działach — -ow / -ew / -in / -yn (Czechow → o Czechowie, Puszkin), przymiotnikowe (Dostojewski, Gorki, Bezdomny → Bezdomnego), -skoj / -ckoj (Trubieckoj → Trubieckiego), -oj / -aj (Tołstoj → o Tołstoju), inna spółgłoska (Gogol → o Gogolu), męskie na -a, nazwiska kobiet: przymiotnikowe (Achmatowa → Achmatowej), rzeczownikowe (Rodnina → Rodninie), nieodmienne (Netrebko). Bohaterowie lektur: Raskolnikow, Swidrygajłow, Cziczikow, Chlestakow, Berlioz, Bezdomny.
- **Nazwiska ukraińskie:** 88 nazwisk w 6 działach — -ko / -enko (Szewczenko → o Szewczence, Franko → o France), spółgłoska (Usyk → Usykiem), przymiotnikowe (Zełenski, Chmielnicki), męskie na -a (Bandera, Mazepa), nazwiska kobiet odmienne (Ukrainka → Ukrainki) i nieodmienne (Kostenko).
- Korekta banku GPT: przymiotnikowe na -y — Bezdomnego, Biełego, Myrnego, Chwylowego, Załużnego (GPT podał -yego).
- Szaty: ukraińska (błękit i żółć), rosyjska neutralna (grafit, karmazyn, Palatino).
- Przełącznik języków zawija się do dwóch rzędów także na tabletach.
- Testy: regularność form RU/UK, E2E T27.

## 0.12.0 — 09.12.2026

- **Nazwiska włoskie:** 84 nazwiska w 7 działach — końcowe -i (Puccini → Pucciniego, Botticelli → Botticellego), -o (Caruso → Carusa, o Carusie), -e (Morricone → Morriconego), -a (Volta → o Volcie), nieodmienne (Eco, Fo, Viganò), z cząstką (De Sica → De Siki, da Vinci), nazwiska kobiet.
- **Nazwiska hiszpańskie:** 75 nazwisk w 7 działach — spółgłoska (Cervantes, Velázquez), -o (Picasso → Picassa; wyjątek: Franco nieodmienne), -a (Lorca → o Lorce, Goya → Goi), -e (Aleixandre), -í / -y (Dalí → Dalego, Rey → Reya), nazwiska złożone (Vargas Llosa → Vargasa Llosy, Ramón y Cajal), nazwiska kobiet.
- Szaty: włoska (biel, zieleń, trójkolorowy pas, Bodoni), hiszpańska (czerwień i złoto).
- Przełącznik języków na telefonie zawija się do dwóch rzędów.
- Informacja zwrotna: „Tutaj nazwiska nie odmieniamy” tylko przy formach nieodmiennych (nie przy nazwiskach kobiet na -a).
- Źródła: Poradnia UŁ, artykuł Wydawnictwa UAM, Dobry słownik. 15 nazwisk w indeksie (m.in. Petrarca, D’Annunzio, Castro, García Márquez, Ortega y Gasset).
- Testy: regularność form IT/ES, E2E T26.

## 0.11.0 — 09.12.2026

- **Liczba mnoga:** w nazwiskach polskich dwa nowe przypadki do ćwiczeń — mianownik l. mn. („Przyszli państwo Kowalscy”) i dopełniacz l. mn. („Nie ma dziś państwa Nowaków”). 83 nazwiska męskie, 166 zadań; działa we wpisywaniu, wyborze, poprawianiu i teście działu. Przypadki można wyłączyć w ustawieniach (M lm, D lm).
- Dane: formy l. mn. na pozycjach 6–7 tablicy form (`forms_of` w `tools/build_data.py`); karta Odmień bez zmian.
- Testy: regularność l. mn. (M. -owie / D. -ów, przymiotnikowe D. -ich), E2E T25.

## 0.10.0 — 08.12.2026

- **Imiona:** nowy moduł (przełącznik u góry: Imiona). 159 haseł w 13 działach: męskie z -e i z -u w miejscowniku i wołaczu, z e ruchomym (Paweł → Pawła, Pawle), na -y / -i (Jerzy → Jerzego), na -a, na -o (Bruno → Brunona, wariant Bruna), zdrobnienia męskie i żeńskie (Jaś → Jasiu, Zosia → Zosiu), żeńskie na -a, na -ia / -ja (Maria → Marii, Mario), bez końcowego -a, imiona obce (Jacques → Jacques’a, z Jakiem), połączenia imię + nazwisko (Maria Skłodowska → Marii Skłodowskiej). Zestawy: imiona męskie, żeńskie, zdrobnienia, bohaterowie lektur, imiona obce.
- Nowy przypadek: wołacz (kolumna `W`, zadania „Dzień dobry, …”) — tylko tam, gdzie bank go podaje.
- Odmień: dokładne dopasowanie hasła ma pierwszeństwo (Maria Skłodowska → połączenie, nie samo imię).
- Pierre w indeksie (miejscownik bez potwierdzenia w źródle).
- Testy: regularność form imion, E2E T24.

## 0.9.0 — 08.12.2026

- **Nazwiska polskie:** nowy moduł (przełącznik u góry: Nazwiska obce · Nazwiska polskie). 129 nazwisk, 8 działów: końcowa spółgłoska, zmiana tematu (Dudek → Dudka, Kozioł / Kozła), przymiotnikowe (-ski, -cki, -y), końcowe -a, końcowe -o (Kościuszko → Kościuszki), żeńskie przymiotnikowe, nieodmienne nazwiska kobiet, -owa / -ówna / -ina / -anka. Zestawy: lektury (Pan Tadeusz, Trylogia, Lalka, Przedwiośnie, Wesele, Chłopi, Ferdydurke), pisarze, historia, nauka, kultura, sport, nazwiska częste.
- Odmień pokazuje też liczbę mnogą (państwo Nowakowie, Nowaków) i formę żeńską.
- Szkielet: rejestr modułów (LANGS, MODGROUPS) — przełącznik generowany z rejestru; nawigacja dwupoziomowa (grupa → język). Nowe kolumny banku: lm_M, lm_D, forma_zenska (blok `extra`). Ogólny import banków od GPT: `tools/import_gpt.py`.
- Polska szata: biel i czerwień.
- Testy: regularność form PL, E2E T23.

## 0.8.0 — 07.12.2026

- **Nazwiska niemieckie:** trzeci język w przełączniku (Francuskie · Angielskie · Niemieckie). 110 nazwisk (104 oceniane, 16 potwierdzonych źródłem), 7 działów: spółgłoska na końcu, ruchome e w -el, wymawiane -e, końcowe -i, końcowe -a, von/zu/van, nazwiska kobiet. Zestawy: filozofowie, pisarze, kompozytorzy, historia i polityka, nauka, sztuka i film, sport, *Proces*, *Lalka*, *Blaszany bębenek*.
- Nazwiska na -au (Murnau, Lenau, Landau, Nordau, Rau) i Gödel w indeksie, bez oceny: źródła podają różne formy.
- Szata DE: czarny nagłówek, pasy czerwony i złoty, kanciaste panele.
- Bank przygotował GPT (`data/import/`, `tools/migracja_de.py`); cytaty RJP § 10.2.2 sprawdzone w dokumencie RJP (s. 56–57). Testy: regularność form DE, E2E T22.

## 0.7.4 — 07.12.2026

- **Korekta: Bonaparte** odmienia się przymiotnikowo (końcowe -e wymawiane): Bonapartego, Bonapartemu, Bonapartego, Bonapartem, o Bonapartem (FN rozdz. 5, ćw. I). Wcześniej błędnie jak nieme -e (Bonaparte’a, o Bonaparcie). Status: potwierdzony źródłem; test regresji FR ma nową sumę kontrolną.

## 0.7.3 — 07.12.2026

- **Reguły nie znikają:** „Ćwicz ten typ” zawęża tylko bieżący trening (znacznik z „×”, zakładka „Ćwicz” też go zdejmuje), nie zmienia ustawień typów; Reguły zawsze pokazują wszystkie typy i wszystkie przykłady. Typy wyłączone wcześniej tym przyciskiem włączone z powrotem (jednorazowa migracja zapisu `typesV:2`).
- Test E2E T11 sprawdza, że po „Ćwicz ten typ” reguły zostają w komplecie.

## 0.7.2 — 07.12.2026

- **Nawigacja:** każda sekcja i test działu mają własny adres (`#train`, `#learn`, `#test-en_ay` …); przycisk Wstecz/Dalej przeglądarki przełącza sekcje, odświeżenie zostaje w bieżącym miejscu; w teście działu i diagnozie przycisk „Przerwij test”.
- **Jeden wspólny poziom** (pełny bank, dawne „Liceum”); wybór ścieżki ukryty, ścieżka „Szkoła podstawowa” wstrzymana.
- Testy: E2E T21 (Wstecz/Dalej, odświeżenie w teście, przerwanie testu, wspólny poziom); usunięte testy ścieżek.

## 0.7.1 — 05.12.2026

- **Zgłoszenia włączone:** arkusz Google „ONOMA LOGOS — zgłoszenia” + Apps Script (aplikacja internetowa) na koncie właściciela; adres w `index.html`. Formularz „Zaproponuj” i przycisk przy nazwisku spoza bazy są widoczne. Każde zgłoszenie: wiersz ze statusem „do zatwierdzenia” i e-mail. Sprawdzone zgłoszeniem testowym ze strony (polskie znaki poprawne), wiersze testowe usunięte.
- Testy przechwytują wysyłkę (T20), więc testy lokalne, CI i produkcyjne nie wysyłają prawdziwych zgłoszeń.

## 0.7.0 — 05.12.2026

- **Zakładka „Odmień”:** pole z podpowiedziami po pierwszych literach (bieżący język, potem drugi język i indeks; klawiatura: strzałki, Enter, Esc); karta: pięć przypadków z pytaniami, warianty, zasada z przykładem i źródłem, odsyłacz do drugiego języka, „Ćwicz ten typ” / „Test działu”. Nazwisko spoza bazy: komunikat i (gdy włączone zgłoszenia) „Zaproponuj to nazwisko”. Lista wszystkich nazwisk w zwijanym panelu.
- **Formularz „Zaproponuj”** (Reguły → Zaproponuj): osoba (imię, nazwisko, tytuł) albo tytuł (tytuł, rodzaj: książka/film/serial/sztuka/inne, imię i nazwisko); język według panelu; pole-pułapka na automaty. Wysyła pod `window.ONOMA_SUBMIT_URL`; bez tego adresu ukryty. Zaplecze: `tools/zgloszenia_apps_script.gs` (arkusz Google „Zgłoszenia” ze statusem „do zatwierdzenia” + e-mail), wdrożenie `docs/ZGLOSZENIA.md`.
- **Wygląd:** jasnoniebieskie tło i pionowy trójkolor przy tytule (FR); granat z ukośnym wzorem i znak krzyża (EN); zakładki z podkreśleniem; kółka postępu na mapie; wyraźne miejsce na odpowiedź; łagodne pojawianie się informacji zwrotnej (wyłączone przy ograniczeniu animacji); karta odmiany: tabela obok zasady.
- Testy: E2E T20 (podpowiedzi, karta, brak w bazie, formularz z przechwyconym POST), T02 (5 zakładek).

## 0.6.0 — 04.12.2026

Ścieżka dobiera nazwiska (polecenie Adama).

- **Szkoła podstawowa:** tylko typy spółgłoska na końcu, nazwiska kobiet, końcowe -a, nieodmienne; bez zestawów z lektur licealnych (Dżuma, Ojciec Goriot, Pieśń o Rolandzie, Wielki Testament, Świętoszek, Pani Bovary, Nędznicy, Rok 1984, Szekspir) i bez nazwisk występujących tylko w nich. Zostają Skąpiec, Opowieść wigilijna, Tajemniczy ogród, Ania z Zielonego Wzgórza, Harry Potter, Hobbit i Narnia oraz zestawy tematyczne. Dostępne: 38 nazwisk francuskich, 147 angielskich. Mapa i testy działów — tylko te typy.
- **Liceum:** cały bank (bez zmian).
- **Dorosły:** cały bank; w treningu najpierw typy trudniejsze (nieme -e/-es, spółgłoska niema, -é/-ais/-eux, de, -y, -ie, -ay/-ey).
- Test E2E T03 sprawdza dobór dla SP i dorosłych.

## 0.5.1 — 04.12.2026

- Usunięte teksty opisujące aplikację zamiast treści (polecenie Adama): hasło pod tytułem, linia „Logos · Pracownia języka”, opisy ścieżek, dopiski o serii, zapisie wyników i informacji zwrotnej, wstęp i bloki „Zakres i źródła”, „Metodyka”, „Rieux” w regułach, instrukcja na mapie, komentarz w wykazie. Źródła pozostają w wykazie i przy regułach.

## 0.5.0 — 04.12.2026

Uproszczenie interfejsu (polecenie Adama z 4.12.2026). Ćwiczenia, informacja zwrotna, ścieżki, testy działów i dane bez zmian.

- **Jedna kolumna bez panelu bocznego.** Na górze 4 zakładki: **Mapa · Ćwicz · Reguły · Test** (było 7 przycisków).
- **Reguły** łączą „Poznaj reguły”, „Słownik nazwisk” i „Wykaz nazw i źródeł” jako podstrony; odsyłacze do drugiego języka są przy regułach.
- **Powtórka błędów** jako przycisk „Powtórz błędy (N)” na mapie (gdy są błędy) i po serii; panel „Postęp lokalny” zastąpiony podsumowaniem na mapie.
- **Ustawienia** w jednym zwijanym pasku (zwinięty, z podsumowaniem: ścieżka · zestaw · rodzaj ćwiczeń); filtry typów i przypadków w części „Zaawansowane”.
- **Mapa** w zwartych wierszach (nazwa, status, wynik, „Ćwicz”, „Test działu”).
- **Ekran zadania:** „Pokaż rozwiązanie” dopiero po pierwszej błędnej próbie; bez dopisku pod zadaniem.
- Testy E2E dostosowane do nowej nawigacji (T02: 4 zakładki i podnawigacja Reguł; T09: rozwiązanie po błędzie, powtórka z mapy).

## 0.4.1 — 04.12.2026

- **Przełącznik języka w nagłówku** („Francuskie | Angielskie”; na telefonie na całą szerokość); zastępuje listę w panelu bocznym.
- **Wyraźnie odrębny wygląd trybu angielskiego** (polecenie Adama): granatowy nagłówek z białym tytułem i pasem czerwień–biel–granat, tło w kolorze kości słoniowej, kanciaste panele z granatową belką, karty działów z czerwonym brzegiem, aktywny przycisk w pełnym granacie. Tryb francuski bez zmian.

## 0.4.0 — 04.12.2026

Nawigacja i zaliczenia (decyzja Adama z 4.12.2026 po porównaniu z podglądem UX Codexa z 28.11). Dane bez zmian.

- **Mapa kompetencji jako ekran startowy** (pierwszy przycisk menu; zastępuje „Mój postęp”): dla każdego typu status (do opanowania / w trakcie / zaliczono), wynik ćwiczeń, liczba nazw, przyciski „Ćwicz” i „Test działu”; licznik „Zaliczone działy: X z N” osobno dla języka.
- **Test działu:** 5 zadań danego typu, każde w innym przypadku (D, C, B, N, Ms), bez informacji zwrotnej w trakcie; zaliczenie od 4 poprawnych. Po niezaliczeniu lista błędów i „Ćwicz ten typ” / „Spróbuj ponownie”. Zapis `passed` w przeglądarce (najlepszy wynik, zaliczenie). Ścieżka SP: test z wyborem formy.
- **Odsyłacze między językami** przy typach o odpowiedniku (spółgłoska, nieme -e, -y, -ie, -ay/-ey, -a, nieodmienne, nazwiska kobiet) — na mapie i w „Poznaj reguły”.
- **Telefon:** „Ustawienia ćwiczeń” w rozwijanym panelu (zwinięte poniżej 761 px, z podsumowaniem: ścieżka · język · zestaw); „Język nazwisk” zawsze widoczny; zadanie wyświetla się przed panelem postępu.
- Testy: E2E T19 (mapa, test działu 5/5 i 3/5, zapis, odsyłacze, układ telefonu); dotychczasowe testy zaczynają od treningu.

## 0.3.1 — 02.12.2026

- **Szata trybu angielskiego w barwach Zjednoczonego Królestwa** (polecenie Adama): granat #012169 i czerwień #C8102E flagi brytyjskiej; pod nagłówkiem pas granat–biel–czerwień–biel–granat (motyw krzyża św. Jerzego); nagłówki i zdania ćwiczeń w kroju Libre Baskerville (wolna wersja angielskiego kroju J. Baskerville’a, OFL; pliki w `fonts/`). Tryb francuski bez zmian (Bleu France, Rouge Marianne, Spectral). Motyw przełącza atrybut `data-lang` na elemencie `html`.

## 0.3.0 — 01.12.2026 (lokalnie, nieopublikowane)

Moduł nazwisk anglojęzycznych (paczka Adama z 1.12.2026). Część francuska bez zmian — potwierdzone sumami SHA-256 danych (test „Regresja FR”).

- **Przełącznik „Język nazwisk”** (francuskie / angielskie): zestawy, typy fleksyjne, słownik, wykaz, reguły, mapa kompetencji i postęp liczone osobno dla każdego języka; wybór zapamiętany w przeglądarce.
- **Bank angielski:** 248 rekordów — 214 ocenianych (1070 form), 34 poza oceną w indeksie; 8 typów (spółgłoska, -ay/-ey/-oy, nieme -e, -y po spółgłosce, -ie/-ee/-e = i, -a, nieodmienne, nazwiska kobiet); 15 zestawów (Rok 1984, Opowieść wigilijna, Szekspir, Tajemniczy ogród, Ania z Zielonego Wzgórza, Harry Potter, Hobbit i Narnia oraz tematyczne).
- **Źródła:** RJP § 10.2.1 pkt 1–4; Formy i normy, rozdz. 5 i klucz (52 rekordy z formą potwierdzoną, numery ćwiczeń w kolumnie `status`); NCK (Smith: o Smicie / o Smisie); Wolańscy 2025 jako opis uzusu i postulat. Audyt: `docs/AUDYT_NORMATYWNY_EN.md`.
- **Warianty:** o Smisie, o Hendriksie, Szekspir, Waszyngton; dopisek rozróżnia wariant pojedynczej formy od pisowni spolszczonej.
- **CSV:** nowa kolumna `jezyk` (`fr` dla 212 dotychczasowych wierszy, bez zmiany pozostałych pól); `tools/build_data.py` mapuje typy i zestawy w obrębie języka, `--dodaj-jezyk` dodaje kolumnę.
- **Testy:** test danych „Regresja FR” (SHA-256 people/meta/pending/rules/groups z 0.2.5) i „Bank angielski”; reguły form angielskich w teście regularności; E2E T04 dla zestawów obu języków, nowy T18 (moduł angielski).

## 0.2.5 — 28.11.2026

Ścieżki odbiorców (zgłoszenie Adama: „ścieżki nie działają”). W 0.2 wybór ścieżki zmieniał tylko długość serii (SP: 5) i jedno zdanie polecenia; liceum i dorosły były praktycznie takie same, a SP dostawała trudne zadania z apostrofem, poprawianiem i typami.

- **Szkoła podstawowa:** 5 zadań; w ćwiczeniach mieszanych tylko wpisywanie (z listą form) i wybór; przy przypadku pytanie pomocnicze (*komu? czemu?*).
- **Liceum:** 10 zadań, wszystkie pięć rodzajów ćwiczeń (bez zmian).
- **Dorosły:** 10 zadań bez wyboru z listy (wpisywanie, poprawianie, apostrof, typ); nazwa przypadku ukryta — trzeba ją rozpoznać ze zdania, pierwsza podpowiedź ją podaje.
- Pod listą „Ścieżka” opis wybranej ścieżki. Wybór konkretnego rodzaju ćwiczeń działa jak dotąd na każdej ścieżce. Test T03 sprawdza różnice.

## 0.2.4 — 27.11.2026

Ocenianie odpowiedzi (polecenie Adama z 27.11.2026).

- Przyjmowane są formy **bez cząstki *de*** (*z Balzakiem*) i **bez francuskich znaków** (*Merimeego*, *Moliere’a*), z dopiskiem o formie wzorcowej; dla *de Gaulle’a* dopisek, że *de* zwykle się zachowuje.
- **Wariant *Molier*:** nowa kolumna `warianty` w CSV (pięć form D–Ms); *Moliera* poświadczone w FN, pozostałe przypadki z reguły. `tools/build_data.py` przenosi warianty do aplikacji i sprawdza ich liczbę.
- **Wariant *Balzak*:** *Balzaka, Balzakowi, Balzaka, Balzakiem, Balzaku* (FN: „Czytam Balzaka”; reszta z reguły).
- Diagnoza błędu (mianownik, apostrof, inny przypadek) pomija różnice w *de* i znakach francuskich.
- Podstawy i zakres: `docs/AUDYT_NORMATYWNY.md` § 6a. Test T07 obejmuje 13 przypadków, w tym formy nadal odrzucane.

## 0.2.3 — 27.11.2026

Poprawki obsługi i zadań (polecenia Adama z 27.11.2026). Dane bez zmian.

- **Poprawianie błędu:** błędna forma to zwykle właściwy przypadek z błędem zapisu (np. *Rambert’owi*, *Comteowi*, *Chirac’iem*, *Comte’ie*); błędna końcówka (forma innego przypadku) tylko w ok. 15% zadań. Wybór stały dla zadania. Wcześniej forma łączyła zły przypadek ze zbędnym apostrofem (*Przyglądam się Rambert’a*).
- **Enter:** po zatwierdzeniu odpowiedzi Enterem fokus przechodzi na „Następne →”, więc drugi Enter otwiera kolejne zadanie (kursor wraca do pola odpowiedzi).
- **Wstecz:** przycisk „← Wstecz” pokazuje poprzednie zadania (odpowiedź ucznia, poprawna forma i typ; w diagnozie tylko odpowiedź), z powrotem do bieżącego zadania.
- **Płeć osoby:** przy imieniu i nazwisku przycisk „pokaż płeć” (po najechaniu podpowiedź, po kliknięciu napis *kobieta* / *mężczyzna*); dane z kolumny `rodzaj` banku.
- **Rozpoznawanie typu:** krótsze polecenie („Do którego typu należy to nazwisko?”), zasada pierwszeństwa w jednym zdaniu pod spodem, pierwsza podpowiedź podaje płeć, człon de i wymowę. Usunięto z poleceń słowo „atlas” (zakładka nazywa się „Poznaj reguły”).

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
