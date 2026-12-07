# Audyt normatywny — nazwiska niemieckie (0.8.0, 07.12.2026)

Bank: `data/import/DE_nazwiska_GPT_2026-12-07.csv` (GPT, według `POLECENIE_GPT_DE.md` na Dysku Logos), import `tools/migracja_de.py`.

| Status | Liczba |
|---|---|
| potwierdzony_zrodlem | 16 |
| zgodny_z_regula | 88 |
| niepewny (indeks, bez oceny) | 6 |

## Sprawdzone
- RJP, *Zasady pisowni i interpunkcji polskiej*, § 10.2.2 (s. 56–57) podaje dosłownie: Schiller – Schillera, Schillerowi, (z) Schillerem, (o) Schillerze; Matzerath – … (o) Matzeracie; Goethe – Goethego, Goethemu, (z) Goethem, (o) Goethem; Zwingli – Zwingliego, Zwingliemu, (z) Zwinglim. Zgodne z bankiem.
- Wszystkie formy ocenianych rekordów przechodzą test regularności względem typu (`tests/test_dane.py`): -el → -la/-lowi/-lem/-lu, -e → -go/-mu/-m, -i → -ego/-emu/-m, -a → -ę/-ą, spółgłoska → -a/-owi/-em(-iem po k, g).

## Niepewne (poza oceną)
- Murnau, Lenau, Landau, Nordau, Rau: IJP PAN (hasło Krause) — Ms. nieodmienny; poradnia UG — Ms. na -ale (o Murnale).
- Gödel: WSO uzasadnia Gödla, WSPP dopuszcza zachowanie e w nazwiskach mniej utrwalonych.

## Ograniczenia
WSO i Poradnia PWN cytowane pośrednio (przez poradnie uniwersyteckie i NCK); GPT nie miał bezpośredniego dostępu do słownika PWN.
