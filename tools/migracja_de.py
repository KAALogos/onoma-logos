"""Bank nazwisk niemieckich ONOMA LOGOS (0.8.0, 07.12.2026).

Uruchomienie: python -I tools/migracja_de.py
Usuwa z data/ONOMA_LOGOS_nazwiska.csv wiersze z jezyk=de i dopisuje je od nowa z pliku
data/import/DE_nazwiska_GPT_2026-12-07.csv (bank przygotowany przez GPT według
POLECENIE_GPT_DE.md, sprawdzony 07.12.2026: cytaty RJP § 10.2.2 zgodne z dokumentem, s. 56–57).
Rekordy ze statusem `niepewny` trafiają do indeksu (bez oceny automatycznej).
Rekordów francuskich i angielskich nie zmienia.
"""
import csv
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, 'data', 'ONOMA_LOGOS_nazwiska.csv')
SRC = os.path.join(ROOT, 'data', 'import', 'DE_nazwiska_GPT_2026-12-07.csv')

TITLES = {
    'de_con': 'Spółgłoska na końcu',
    'de_el': 'Ruchome e w -el',
    'de_e': 'Wymawiane -e',
    'de_i': 'Końcowe -i',
    'de_a': 'Końcowe -a',
    'de_female': 'Nazwiska kobiet',
    'de_particle': 'Nazwiska z von, zu, van',
    'de_fixed': 'Nazwiska na -au',
}
CODES = {'RJP': 'RJPDE', 'NCK': 'NCK', 'WSO': 'WSO'}


def row(r):
    unsure = r['status_weryfikacji'] == 'niepewny'
    codes = ', '.join(CODES[c.strip()] for c in r['podstawa'].split('|') if c.strip())
    return {
        'ID': r['ID'], 'osoba lub postać': r['osoba'], 'nazwisko / nazwa': r['nazwisko'],
        'rodzaj': 'f' if r['rodzaj'] == 'k' else 'm', 'zestawy': r['zestawy'],
        'typ fleksyjny': TITLES[r['typ']],
        'D': r['D'], 'C': r['C'], 'B': r['B'], 'N': r['N'], 'Ms': r['Ms'],
        'źródło występowania': '', 'źródło fleksji': codes,
        'status': 'Sprawdzono 07.12.2026: ' + r['uzasadnienie'],
        'wymowa': r['wymowa'], 'oceniane': 'nie' if unsure else 'tak',
        'status_weryfikacji': r['status_weryfikacji'], 'podstawa_weryfikacji': codes,
        'korekta': '', 'warianty': '' if unsure else r['warianty'], 'jezyk': 'de',
    }


def main():
    text = open(CSV_PATH, encoding='utf-8', newline='').read()
    bom = text.startswith('\ufeff')
    rows = list(csv.reader(io.StringIO(text.lstrip('\ufeff')), delimiter=';'))
    header, body = rows[0], [x for x in rows[1:] if x and x[-1] != 'de']
    src = list(csv.DictReader(open(SRC, encoding='utf-8-sig', newline=''), delimiter=';'))
    out = io.StringIO()
    w = csv.writer(out, delimiter=';', lineterminator='\n')
    w.writerow(header)
    w.writerows(body)
    for r in src:
        d = row(r)
        w.writerow([d.get(c, '') for c in header])
    with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
        f.write(('\ufeff' if bom else '') + out.getvalue())
    print('DE: %d rekordów (%d ocenianych)' % (len(src), sum(r['status_weryfikacji'] != 'niepewny' for r in src)))


if __name__ == '__main__':
    main()
