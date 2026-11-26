# Archiwum wejścia ONOMA LOGOS 0.2

Pliki wejściowe przekazane 26.11.2026 z folderu Dysku „ONOMA LOGOS” (Dysk Logos; identyfikatory plików zapisano w prywatnym rejestrze, nie w publicznym repozytorium). Oryginały pozostają na Dysku i są źródłem odtworzenia wersji 0.2 bajt w bajt.

| Plik | Rozmiar | SHA-256 oryginału | SHA-256 kopii w repo |
| --- | ---: | --- | --- |
| `ONOMA_LOGOS_FR_02.html` | 88 342 B | `92d1e22a283d414d1cf394b14dfb50e6985a0a4bc5fd9dfc54b4bdbc6cd1c6ed` | `0a860a80372b6e965390fcc2131d4e6355e9497d64ebb6df02ed73c2e6e78221` |
| `ONOMA_LOGOS_nazwiska.csv` | 38 943 B | `b162192861d1ef3a97552a95143c42edfbd2e066ecb2b6c16e18b86a8fd8c2ae` | identyczny |
| `ONOMA_LOGOS_zrodla.md` | 4 226 B | `eeeff5e8a0a9184350bffb81435814c333245c0f7098aea537ee9a8d65966cbe` | `c3dcbbe66fe0a7947da373458806388e7699550a460e738306c8986b96e04f71` |

## Jedyna zmiana względem oryginałów

Repozytorium jest publiczne, a oryginały odsyłały do trzech wewnętrznych dokumentów Google, udostępnionych wyłącznie domenie i grupom szkolnym albo tylko właścicielowi (sprawdzono uprawnienia 26.11.2026):

- opracowanie szkolne „Dżuma” (źródło `DZU`),
- opracowanie szkolne „Ojciec Goriot M2026” (źródło `GOR`),
- wcześniejszy audyt „Formy i normy” (źródło `FN`).

W kopiach każdy z tych trzech adresów zastąpiono napisem `#niepubliczne` (HTML: 5 wystąpień, MD: 3). Poza tym pliki są identyczne. Żeby odtworzyć oryginał, podstaw adresy dokumentów z wykazu źródeł na Dysku. Plik CSV nie zawierał tych adresów i jest identyczny z oryginałem.

## Stan zmierzony 26.11.2026 (skrypt `tools/build_data.py --audit-v02`)

- 131 rekordów treningowych, 81 uzupełniających, łącznie 212,
- 655 form przypadków zależnych (131 × 5),
- 13 typów fleksyjnych, 25 źródeł, 17 zestawów (z „Wszystkie”),
- bank HTML a CSV: 131/131 rekordów treningowych zgodnych we wszystkich polach; 81 rekordów indeksu zgodnych treścią, ale w CSV bez ID i z niejednolitym separatorem kodów źródeł („SKA ,SWI”).
