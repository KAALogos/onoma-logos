# ONOMA LOGOS — metodyka (stan 0.2.1)

Opis istniejących mechanik wersji 0.2. Wersja 0.2.1 ich nie zmienia.

## Odbiorcy i ścieżki

Trzy ścieżki (`Ścieżka`): **Szkoła podstawowa** (5 zadań w serii, uzupełnianie z wyborem odpowiedzi, nazwa przypadka bez skrótu), **Liceum** (10 zadań), **Dorosły** (10 zadań, polecenie „w poprawnej polszczyźnie”).

## Kolejność rozumowania

Atlas uczy jednej procedury: najpierw płeć osoby (nazwiska kobiet bez -a są nieodmienne), potem człon *de*, potem zakończenie w wymowie i w piśmie, na końcu przypadek. Tak samo działa zadanie „Rozpoznawanie typu”.

## Mechaniki

| Rodzaj | Co robi uczeń |
| --- | --- |
| Uzupełnianie | wpisuje nazwisko w przypadku w zdaniu kontekstowym |
| Wybór formy | wybiera jedną z czterech form (dystraktory: mianownik, forma bez/z apostrofem, inne przypadki) |
| Poprawianie błędu | poprawia formę z błędem apostrofu lub końcówki |
| Apostrof: decyzja | rozstrzyga, czy dana forma ma apostrof |
| Rozpoznawanie typu | przypisuje nazwisko do typu z atlasu |
| Mieszane | rotacja pięciu rodzajów |

Tryb **Sprawdź się** to diagnoza bez podpowiedzi i bez informacji zwrotnej do końca serii. **Wróć do błędów** zbiera zadania błędne lub rozwiązane z pomocą. Postęp jest zapisywany wyłącznie w przeglądarce (`localStorage`, klucz `onoma-logos-fr-v2`).

## Informacja zwrotna

Rozpoznawane rodzaje błędu: nazwisko pozostawione w mianowniku; odmiana nazwiska nieodmiennego; dobra końcówka, błędny apostrof; forma innego przypadka; błąd wzorca. Po poprawnej odpowiedzi: reguła, przykład i odsyłacz do źródła. Dwie stopniowane podpowiedzi (pytanie przypadka, potem reguła).

## Formy i normy

Mechaniki ćwiczeń (uzupełnianie w kontekście, korekta błędu, formułowanie reguły apostrofu) są inspirowane ćwiczeniami z *Form i norm* (wyd. II). Zadania są autorskie; aplikacja nie przedrukowuje zdań ani kluczy z książki.

## Zestawy

Osiem zestawów lekturowych (*Pieśń o Rolandzie, Wielki Testament, Skąpiec, Świętoszek, Pani Bovary, Nędznicy, Ojciec Goriot, Dżuma*) i dziewięć tematycznych (poeci, pisarze, filozofowie i humaniści — w tym socjologowie — politycy i historia, sztuka, nauka, sport, pozostałe). *Pieśń o Rolandzie* zawiera wyłącznie imiona i przydomki (indeks), więc nie ma w niej zadań — to zamierzone. Wykaz rozróżnia rodzaj nazwy: nazwisko, imię, przydomek, przezwisko, nazwa postaci, nazwa osobowa wieloczłonowa.
