# PROJECT — ONOMA LOGOS

**ID:** `onoma-logos`
**Cel końcowy:** publiczna aplikacja do nauki odmiany nazwisk obcych w polszczyźnie; obecnie nazwiska francuskie i anglojęzyczne (od 0.3.0), z architekturą danych pozwalającą dodać kolejne języki.
**Odbiorcy:** uczniowie szkół podstawowych, licealiści, dorośli; nauczyciele jako prowadzący.
**Właściciel stanu:** repozytorium `KAALogos/onoma-logos` (`docs/STAN_PROJEKTU.md`).
**Data aktualizacji:** 2026-12-01

## Aktualny stan

Patrz `docs/STAN_PROJEKTU.md` (tylko sprawdzone dane, wyniki testów).

## Decyzje zamrożone (polecenie Adama, 26.11.2026)

- nazwa ONOMA LOGOS; ikonografia; układ interfejsu od 0.5.0 (polecenie Adama 4.12.2026): jedna kolumna, zakładki Mapa · Ćwicz · Reguły · Test, ustawienia w zwijanym pasku;
- szata graficzna 0.2.2 (polecenie Adama, 27.11.2026): białe tło, tekst czarny, nagłówki Bleu France `#000091`, akcenty Rouge Marianne `#E1000F`, krój Spectral w nagłówkach; tryb angielski (0.3.1, polecenie Adama 2.12.2026): granat `#012169`, czerwień `#C8102E`, krój Libre Baskerville;
- istniejące mechaniki dydaktyczne i sposób prezentowania informacji zwrotnej; od 0.4.0 (polecenie Adama 4.12.2026) dodatkowo mapa kompetencji jako ekran startowy i testy działów z progiem 4/5;
- trzy ścieżki odbiorców; klikalne filtry typów; filtry przypadków i zestawów lekturowych;
- zakres językowy: francuski; od 0.3.0 także nazwiska anglojęzyczne (paczka Adama z 1.12.2026: rozszerzenie bez regresji części francuskiej);
- istniejące rekordy — zmiany tylko jako udokumentowane korekty; odsyłacze do źródeł.

## Zasoby źródłowe

- Kanoniczny bank: `data/ONOMA_LOGOS_nazwiska.csv`.
- Rejestr metadanych: Logos Registry (`KAALogos/logos-lab`, `registry/data/snapshot.json`, rekord `github:KAALogos/onoma-logos`).
- Pliki oryginalne 0.2: Dysk Logos, folder „ONOMA LOGOS” (prywatny); kopie i SHA-256 w `archiwum/v0.2/`.

## Standardy

`00_CORE.md` oraz 02 (dowody), 05 (zapis), 06 (patch only), 07 (kod i testy), 08 (edukacja), 09 (działania zewnętrzne), 10 (odbiór) z Logos Standards. Dodatkowo: rozróżnienie normy ortograficznej i fleksyjnej; forma z dawnego przekładu nie jest normą.

## Granice

- W zakresie: utrzymanie i weryfikacja banków francuskiego i angielskiego, poprawki błędów, testy.
- Poza zakresem bez polecenia: przeprojektowanie interfejsu, nowe mechaniki, nowe języki, backlog z `docs/STAN_PROJEKTU.md`.
- Bez osobnej zgody nie wolno: publikować materiałów chronionych prawem autorskim, danych uczniów, odsyłaczy do dokumentów wewnętrznych.

## Definicja ukończenia zmiany

CSV zmienione z uzasadnieniem → `tools/build_data.py` → `tests/test_dane.py` i `tests/e2e.py` PASS lokalnie i w CI → wdrożenie na Pages sprawdzone pod adresem produkcyjnym.
