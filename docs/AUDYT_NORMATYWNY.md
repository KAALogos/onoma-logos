# ONOMA LOGOS — audyt normatywny banku francuskiego

**Data:** 26.11.2026 · **Wersja banku:** 0.2.1 · **Zakres:** 131 rekordów treningowych wersji 0.2 (655 form) oraz 81 rekordów indeksu.
**Wykonanie:** `tools/migracja_v021.py` (każda decyzja zapisana w kodzie), kontrola: `tests/test_dane.py`.

## 1. Podstawa

Aplikacja odróżnia **normę ortograficzną** (jak zapisać nazwisko i czy użyć apostrofu) od **normy fleksyjnej** (czy i według jakiego wzorca odmieniać).

| Kod | Źródło | Co odczytano 26.11.2026 |
| --- | --- | --- |
| RJP | Rada Języka Polskiego, *Zasady pisowni i interpunkcji polskiej* (od 1.01.2026), § 10.2.1, s. 55–56 | pełny tekst pkt 1–5 z PDF RJP (wyekstrahowany lokalnie) |
| PV | A. Obrębska-Woźniczka, *Odmiana nazwisk francuskich w języku polskim* (primumverbum.pl) | wszystkie reguły i przykłady, HTTP 200 |
| FN | *Formy i normy, czyli poprawna polszczyzna w praktyce*, red. K. Kłosińska, wyd. II, PWN 2014 (e-book 2017), ISBN 978-83-01-19482-6 | rozdział o odmianie nazwisk i klucz ćwiczeń (egzemplarz lokalny Logosu; nie publikowany) |
| NCK | NCK, *Kiedy apostrof w odmianie nazwisk?* | typy z apostrofem: -e, -es, -ais |
| SATIE, UW | Poradnia UW: *Satie* (29.10.2026), *nazwiska żeńskie* (17.06.2026) | pełny paradygmat Satie; nieodmienność nazwisk kobiet bez -a |
| ROY | Poradnia UŁ: *Roy* | nieodmienność Roy, Benoit, Dubois |
| MOL | Dobry słownik: *Molière* | Molière’a, Molière’owi, Molière’em, Molièrze |

**Formy i normy — wydanie.** W zasobach Logosu (Dysk Logos, Pobrane, foldery projektów) jest wyłącznie wydanie II. Nowszego wydania nie znaleziono. Wcześniejsza kwerenda nie obejmowała ćwiczeń onomastycznych; w tym audycie odczytano klucz bezpośrednio. Książki ani jej fragmentów nie umieszczono w repozytorium.

## 2. Ustalenia z RJP 2026 istotne dla banku

1. Pisownia oryginalna (pkt 1).
2. Zakończenie w piśmie na spółgłoskę lub na -y po samogłosce → końcówki bez apostrofu: *Diderota, o Diderocie; Macaulaya, o Macaulayu* (pkt 2). Reguła dotyczy zapisu, nie wymowy — obejmuje więc nieme spółgłoski (*Goriot, Thénardier, Boulanger*).
3. Wymowa na spółgłoskę, zapis na -e → apostrof: *Comte’a, Comte’owi, z Comte’em*; **uwaga:** w N. i Ms. nieme e i apostrof odpadają przy zmianie tematu: *o Comcie, o Moorze, z Remarkiem* (pkt 3). Gdy tematu się nie zmienia, apostrof zostaje (*Comte’em*, PV: *o de Gaulle’u, o Corneille’u*).
4. Wymowa -y/-i po spółgłosce → odmiana przymiotnikowa; -y z apostrofem tylko w D., C., B.; -i/-ie bez apostrofu (pkt 4).
5. Wymowa e zapisana -é, -ée, -eu, -ai (+ ewent. s, x) → odmiana przymiotnikowa; po niemym s/x apostrof: *Littrégo, Mériméego, Depardieugo, Rabelais’go, Lanvieux’go* (pkt 5).

FN potwierdza dla typu -es formę ze zredukowanym miejscownikiem: *Descartes’a, Descartes’owi, z Descartes’em, o Descarcie*, i wskazuje Barthes jako ten sam typ (PV: *o Barcie*).

## 3. Statusy weryfikacji (kolumna `status_weryfikacji`)

| Status | Znaczenie | Ocena automatyczna | Liczba |
| --- | --- | --- | ---: |
| `potwierdzony_zrodlem` | formy (lub nieodmienność) **tego** nazwiska podane w źródle; brakujące przypadki z tej samej reguły | tak | 46 |
| `zgodny_z_regula` | brak osobnego hasła; formy wyprowadzone z reguły RJP/PV/FN przy jednoznacznym zapisie i ustalonej wymowie; sprawdzone mechanicznie i ręcznie | tak | 82 |
| `niepewny` | odmiana lub wymowa nierozstrzygnięta — wyłączony z oceny, zachowany w indeksie z formami roboczymi | nie | 3 |
| `indeks` | nazwy z wersji 0.2 poza treningiem (imiona, przydomki, postacie, nazwiska do sprawdzenia) | nie | 81 |

Kolumna `podstawa_weryfikacji` podaje kody źródeł; `status` — zdanie wyświetlane w wykazie aplikacji.

**Potwierdzone źródłem (46):** Diderot, Renoir, Chirac, Comte, Verne, Sartre, Zidane, Descartes, Barthes, Fleury, Sarkozy, Valéry, Satie, Littré, Mérimée, Depardieu, Rabelais, Lanvieux, Duruy, Zola, Derrida, Hugo, Rousseau, Dubois, Pompidou, Bardot, de Gaulle, de Balzac, Camus, Villon, de La Fontaine, Baudelaire, Verlaine, Corneille, Voltaire, Hollande, Rimbaud, Cocteau, Dumas, Proust, Pascal, Clemenceau, Monet, Manet, Eiffel, Molière. Szczegóły (które przypadki w którym źródle): słownik `ATTESTED` w `tools/migracja_v021.py`.

**Zgodne z regułą (82):** pozostałe rekordy oceniane; podstawa według typu w słowniku `RULE_BASIS`.

## 4. Korekty merytoryczne

| Rekord | Przypadek | Było | Jest | Uzasadnienie | Źródła |
| --- | --- | --- | --- | --- | --- |
| `extra_courfeyrac` (Courfeyrac, *Nędznicy*) | N. | Courfeyraciem | **Courfeyrakiem** | końcowe -c wymawiane [k]; w N. -kiem jak *Chirakiem, de Balzakiem* (PV), *Jakiem* (FN); forma z -ciem oznaczałaby wymowę [ć] | RJP pkt 2, PV, FN |
| `bonaparte` (Napoléon Bonaparte) | D./C./B./N./Ms. | Bonaparte’a, Bonaparte’owi, Bonaparte’a, Bonaparte’em, o Bonaparcie | **Bonapartego, Bonapartemu, Bonapartego, Bonapartem, o Bonapartem** | końcowe -e wymawiane — odmiana przymiotnikowa jak *Linde, Handke* (FN rozdz. 5, ćw. I, klucz; lm. *Bonapartów*); korekta 0.7.4 | FN, RJP §10.2.1 |

Kontrola mechaniczna wszystkich 655 form względem wzorców typów (test „Regularność form”) nie wykazała innych odstępstw. Wszystkie 131 miejscowników przejrzano ręcznie.

## 5. Rekordy wyłączone z automatycznego oceniania

| Rekord | Powód |
| --- | --- |
| Guillaume de Villon (`guillaumevillon`) | średniowieczne miano z *de* i nazwą miejscową; nie ustalono, czy odmienia się człon „Villon”, czy tylko imię |
| François de Montcorbier (`montcorbier`) | średniowieczne miano rodowe; brak źródła odmiany i wymowy historycznej |
| Jean Cotard (`cotardv`) | warianty Cotard / Cotart w wydaniach; wymowa historyczna i odmiana nieustalone |

Pozostają w indeksie badawczym (wykaz „Indeks nazw poza treningiem”) i w CSV z formami roboczymi.

## 6. Sprawdzone obszary (lista z zadania)

| Obszar | Wynik |
| --- | --- |
| nieme spółgłoski, samogłoski nosowe | zgodne z RJP pkt 2 (zapis na spółgłoskę) i PV (Rimbaud, Monet, Camus, Dumas) |
| nieme -e, -es | RJP pkt 3 + uwaga o N./Ms.; -es: FN (Descartes), PV (Barthes), NCK |
| -y, -i, -ie | RJP pkt 4; Satie — Poradnia UW |
| -é, -ée, -eu, -ai, -ais, -eux | RJP pkt 5 (przykłady RJP pokrywają się z bankiem); Bourdieu, Homais, Lheureux — z reguły |
| apostrof | zgodnie z RJP; aplikacja przyjmuje ’ ' ‘ ʼ (test T07) |
| zmiana tematu w Ms. | wszystkie 131 form przejrzane; zgodne |
| nazwiska kobiet | nieodmienne bez -a (UW); 23 rekordy |
| wieloczłonowe (de, de La) | de odmienia się z resztą zgodnie z PV (*de Balzaca, de Gaulle’a, de La Fontaine’a*); średniowieczne de + nazwa miejscowa — wyłączone |
| nieodmienne | -o, -au, -ou, -oi, -oix, -ois (PV, ROY, FN) |
| warianty | patrz niżej — aplikacja przyjmuje jedną formę |

## 6a. Formy przyjmowane obok formy z banku (0.2.4, 27.11.2026)

Bank podaje jedną formę wzorcową; aplikacja przyjmuje też poniższe zapisy i pokazuje dopisek z formą wzorcową. Dotyczy zadań z wpisywaniem, wyborem i poprawianiem (nie decyzji o apostrofie ani rozpoznawania typu).

| Zapis | Przykład | Podstawa | Dopisek |
| --- | --- | --- | --- |
| bez cząstki *de* (10 rekordów: de Gaulle, de Balzac, de Rastignac, de Restaud ×2, de La Fontaine, de Ronsard, de Nucingen, de Beauséant, de Beauvoir) | *z Balzakiem* | FN: „Czytam Balzaka” (przykład bez *de*); zwyczaj pomijania *de* przy samym nazwisku — konwencja francuska, w źródłach Logosu niepotwierdzona osobnym hasłem | „bez de też poprawnie…”; dla *de Gaulle’a*: „przy tym nazwisku zwykle zachowuje się cząstkę de” |
| bez francuskich znaków (7 rekordów: Valéry, Littré, Mérimée, de Beauséant, Thénardier ×2, Molière) | *Merimeego*, *Moliere’a* | aplikacja ćwiczy odmianę, nie pisownię francuską; norma zapisu zachowuje znaki | „w starannym zapisie zachowujemy francuskie znaki: …” |
| wariant spolszczony *Molier* (kolumna `warianty`) | *Moliera, Molierowi, Moliera, Molierem, Molierze* | FN: „ojczyzna Moliera” (D.); pozostałe przypadki z reguły dla spółgłoski wymawianej (RJP pkt 2) | „to spolszczona pisownia, poprawna obok formy w pisowni francuskiej” |
| wariant spolszczony *Balzak* (kolumna `warianty`, decyzja Adama 27.11.2026) | *Balzaka, Balzakowi, Balzaka, Balzakiem, Balzaku* (także z *de*) | FN: „Czytam Balzaka” (D.); pozostałe przypadki z reguły (RJP pkt 2) | jak wyżej; *Balzakiem* = forma wzorcowa bez *de*, dopisek o *de* |

Błędne końcówki pozostają błędami także bez *de* i bez znaków (np. *Balzaca* w N., *Merimee’go*); diagnoza błędu porównuje formy z pominięciem *de* i znaków francuskich.

## 7. Nierozstrzygnięte problemy normatywne

1. **Warianty dopuszczalne nie są przyjmowane.** Źródła dopuszczają brak odmiany nazwiska przy odmienionym imieniu dla części nazwisk oksytonicznych (PV: Rimbaud, Monet, Camus, Dumas; FN: *Gérard Depardieu/Depardieugo, Richelieum/Richelieu*) oraz brak odmiany Duruy (PV). Aplikacja ćwiczy samo nazwisko i przyjmuje tylko formę odmienioną. Rozwiązanie wymaga mechanizmu wariantów — poza zakresem 0.2.1.
2. **Hugo.** PV i FN podają nieodmienność; FN odnotowuje rozszerzenie tematu (*Hugona*) jako zjawisko spotykane. Bank: nieodmienne.
3. **Uwaga RJP pkt 3** dosłownie mówi o pomijaniu e i apostrofu w N. i Ms.; przykłady RJP (*z Comte’em*) i PV (*o de Gaulle’u, o Corneille’u*) pokazują, że dotyczy to zmiany tematu. Bank stosuje tę interpretację.
4. **Bergson, Michel, Grand** — wymowa w polskiej recepcji bywa niejednolita; klasyfikacja typu (wymawiana / niema spółgłoska) wpływa wyłącznie na zadanie „Rozpoznawanie typu”, nie na formy.
5. **Rieux** (*Dżuma*) — w recepcji często nieodmienne; poza oceną (opis w atlasie, jak w 0.2).
6. **Dawne przekłady** (np. *Nędznicy* w przekładzie historycznym — źródło MISPL) są dowodem występowania nazwy, nie normy fleksyjnej.
7. 81 rekordów indeksu nie przeszło weryfikacji fleksyjnej.
