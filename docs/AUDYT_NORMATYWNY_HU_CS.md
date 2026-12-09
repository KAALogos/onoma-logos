# Audyt normatywny — nazwiska węgierskie i czeskie (0.14.0, 09.12.2026)

Bank: `data/import/HUCS_nazwiska_GPT_2026-12-09.csv` (GPT, 140 rekordów), reguły `HUCS_reguly_GPT_2026-12-09.csv`. Import: `tools/migracja_hucs.py`.

## Weryfikacja
- Formy ocenianych rekordów przechodzą test regularności względem typu (`tests/test_dane.py`).
- Poprawka: Dózsa — C i Ms Dózsy (GPT: Dózsie).
- Do potwierdzenia w WSO: węgierskie -y bez apostrofu (Horthyego, Adyego; GPT powołuje RJP § 10.2.3) wobec angielskiego Kennedy’ego.

## Poza oceną (indeks)
HU: Eötvös, Nádas, Kocsis, Kertész, Göncz, Cseh (miejscownik -u przy -s/-sz/-cz), Dózsa. CS: Gott, Menzel, Klaus, Koller, Hašek, Janáček, Mendel (ruchome e bez hasła indywidualnego).
