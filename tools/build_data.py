"""ONOMA LOGOS — generowanie bloku danych w index.html z kanonicznego CSV.

Źródło kanoniczne: data/ONOMA_LOGOS_nazwiska.csv (separator ;, UTF-8 z BOM).
Kolumna „zestawy”: etykiety rozdzielone „ | ” (etykieta „Sztuka, muzyka, film” zawiera przecinki).
Kody źródeł: rozdzielone przecinkiem.
W index.html trzy wiersze są generowane i NIE wolno ich edytować ręcznie:
    const people=[...];   rekordy oceniane automatycznie (oceniane=tak)
    const meta={...};     zestawy, źródła i status weryfikacji rekordów ocenianych
    const pending=[...];  indeks badawczy: rekordy nieoceniane (oceniane=nie)
    const extra={...};    liczba mnoga (lm_M, lm_D) i forma żeńska rekordów ocenianych, gdy podane;
                          nazwy geograficzne: rodzaj, przyimek miejscownika, mieszkańcy, przymiotnik
Reguły (rules), zestawy (groups) i źródła (sources) pozostają w index.html.

Użycie (z katalogu repozytorium):
    python -I tools/build_data.py            # przebuduj index.html z CSV
    python -I tools/build_data.py --check    # tylko sprawdź zgodność (kod wyjścia 1 = niezgodne)
    python -I tools/build_data.py --audit-v02  # policz stan archiwum v0.2
"""
import csv
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, 'data', 'ONOMA_LOGOS_nazwiska.csv')
HTML_PATH = os.path.join(ROOT, 'index.html')
CASES = ['D', 'C', 'B', 'N', 'Ms']
COLUMNS = ['ID', 'osoba lub postać', 'nazwisko / nazwa', 'rodzaj', 'zestawy', 'typ fleksyjny',
           'D', 'C', 'B', 'N', 'Ms', 'źródło występowania', 'źródło fleksji', 'status',
           'wymowa', 'oceniane', 'status_weryfikacji', 'podstawa_weryfikacji', 'korekta', 'warianty', 'jezyk',
           'lm_M', 'lm_D', 'forma_zenska', 'W', 'przyimek', 'mieszkaniec', 'mieszkanka', 'przymiotnik']
STATUSES = {'potwierdzony_zrodlem', 'zgodny_z_regula', 'niepewny', 'indeks'}
GENERATED = ('people', 'meta', 'pending', 'extra')


def read_html_consts(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    out = {}
    for i, line in enumerate(lines):
        for name in ('rules', 'people', 'groups', 'meta', 'sources', 'pending', 'extra'):
            prefix = 'const ' + name + '='
            if line.startswith(prefix):
                out[name] = json.loads(line[len(prefix):].rstrip(';'))
                out['_line_' + name] = i
    return lines, out


def read_csv(path=CSV_PATH):
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f, delimiter=';'))
    return rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]


def split_codes(value):
    value = value.strip()
    if not value or value == 'do uzupełnienia':
        return []
    return [c.strip() for c in value.split(',') if c.strip()]


LANGS = ('fr', 'en', 'de', 'pl', 'im', 'it', 'es', 'ru', 'uk', 'hu', 'cs', 'an', 'io', 'wl', 'as', 'sk', 'nl',
         'tp', 'pa', 'ms', 'ge', 'ob')
GEO = ('tp', 'pa', 'ms', 'ge', 'ob')  # nazwy geograficzne: bez płci, z przyimkiem, mieszkańcami i przymiotnikiem


def lang_of(key):
    """Język typu fleksyjnego lub zestawu: przedrostek xx_ z LANGS (bez przedrostka = francuskie)."""
    return key[:2] if key[2:3] == '_' and key[:2] in LANGS else 'fr'


def split_variants(value):
    """Warianty poprawne: pięć form (D, C, B, N, Ms) rozdzielonych ' | ' albo pusto."""
    forms = [f.strip() for f in value.split('|')] if value.strip() else []
    return forms if forms else ''


def forms_of(r):
    """Formy do ćwiczeń: D, C, B, N, Ms; W (wołacz), gdy podany; lm. M. i lm. D. na pozycjach 6–7
    (gdy brak wołacza, pozycja 5 jest pusta)."""
    forms = [r[c] for c in CASES] + ([r['W']] if r['W'].strip() else [])
    if r['lm_M'].strip() and r['lm_D'].strip():
        forms += [''] * (6 - len(forms)) + [r['lm_M'], r['lm_D']]
    return forms


def generate(rows, consts):
    """Zwraca (people, meta, pending) w formacie aplikacji."""
    rules, groups = consts['rules'], consts['groups']
    people, meta, pending, extra = [], {}, [], {}
    for r in rows:
        lang = r['jezyk']
        title_to_type = {x['title']: k for k, x in rules.items() if lang_of(k) == lang}
        label_to_group = {v: k for k, v in groups.items() if lang_of(k) == lang}
        group_codes = [label_to_group[g.strip()] for g in r['zestawy'].split('|') if g.strip()]
        if r['oceniane'] == 'tak':
            people.append([r['ID'], lang, r['osoba lub postać'], r['nazwisko / nazwa'],
                           title_to_type[r['typ fleksyjny']], forms_of(r),
                           '' if lang in GEO else r['rodzaj'], group_codes[0], r['wymowa'],
                           split_variants(r['warianty'])])
            meta[r['ID']] = {'groups': group_codes, 'occ': split_codes(r['źródło występowania']),
                             'norm': split_codes(r['źródło fleksji']), 'status': r['status']}
            if r['lm_M'] or r['forma_zenska']:
                extra[r['ID']] = {'lm': [r['lm_M'], r['lm_D']], 'f': r['forma_zenska']}
            if lang in GEO:
                extra[r['ID']] = {'r': r['rodzaj'], 'pr': r['przyimek'],
                                  'mk': [r['mieszkaniec'], r['mieszkanka']], 'adj': r['przymiotnik']}
        else:
            kind = 'nazwa' if lang in GEO else r['rodzaj'] if r['rodzaj'] not in ('m', 'f') else 'nazwisko'
            item = {'name': r['osoba lub postać'], 's': r['nazwisko / nazwa'],
                    'group': group_codes[0], 'occ': split_codes(r['źródło występowania']),
                    'reason': r['status'], 'kind': kind}
            if lang != 'fr':
                item['lang'] = lang
            pending.append(item)
    return people, meta, pending, extra


def render_lines(people, meta, pending, extra):
    dump = lambda o: json.dumps(o, ensure_ascii=False)
    return {'people': 'const people=' + dump(people) + ';',
            'meta': 'const meta=' + dump(meta) + ';',
            'pending': 'const pending=' + dump(pending) + ';',
            'extra': 'const extra=' + dump(extra) + ';'}


def validate(header, rows, consts):
    errors = []
    if header != COLUMNS:
        errors.append('Nagłówek CSV różni się od schematu: %r' % header)
    ids = [r['ID'] for r in rows]
    if any(not i for i in ids):
        errors.append('Rekordy bez ID: %d' % sum(1 for i in ids if not i))
    dups = sorted({i for i in ids if ids.count(i) > 1})
    if dups:
        errors.append('Powielone ID: %s' % ', '.join(dups))
    titles = {(lang_of(k), r['title']) for k, r in consts['rules'].items()}
    labels = {(lang_of(k), v) for k, v in consts['groups'].items()}
    sources = set(consts['sources'])
    for r in rows:
        rid = r['ID']
        if r['jezyk'] not in LANGS:
            errors.append('%s: jezyk=%r' % (rid, r['jezyk']))
        if r['oceniane'] not in ('tak', 'nie'):
            errors.append('%s: oceniane=%r' % (rid, r['oceniane']))
        if r['status_weryfikacji'] not in STATUSES:
            errors.append('%s: status_weryfikacji=%r' % (rid, r['status_weryfikacji']))
        if r['oceniane'] == 'tak':
            if r['status_weryfikacji'] not in ('potwierdzony_zrodlem', 'zgodny_z_regula'):
                errors.append('%s: rekord oceniany ze statusem %s' % (rid, r['status_weryfikacji']))
            if (r['jezyk'], r['typ fleksyjny']) not in titles:
                errors.append('%s: nieznany typ %r' % (rid, r['typ fleksyjny']))
            if any(not r[c].strip() for c in CASES):
                errors.append('%s: brak formy przypadka' % rid)
            if not split_codes(r['podstawa_weryfikacji']):
                errors.append('%s: brak podstawy weryfikacji' % rid)
        if r['status_weryfikacji'] == 'potwierdzony_zrodlem' and not split_codes(r['podstawa_weryfikacji']):
            errors.append('%s: status źródłowy bez kodu źródła' % rid)
        if r['warianty'].strip() and len(split_variants(r['warianty'])) != len(CASES) + bool(r['W'].strip()):
            errors.append('%s: warianty muszą mieć tyle form, ile przypadków' % rid)
        if r['korekta'].strip() and not split_codes(r['podstawa_weryfikacji']):
            errors.append('%s: korekta bez podstawy' % rid)
        for g in r['zestawy'].split('|'):
            if g.strip() and (r['jezyk'], g.strip()) not in labels:
                errors.append('%s: nieznany zestaw %r' % (rid, g.strip()))
        for col in ('źródło występowania', 'źródło fleksji', 'podstawa_weryfikacji'):
            for code in split_codes(r[col]):
                if code not in sources:
                    errors.append('%s: nieznany kod źródła %r w kolumnie %s' % (rid, code, col))
    return errors


def add_language_column():
    """Jednorazowo: kolumna jezyk na końcu, istniejące wiersze = fr (bez zmiany pozostałych bajtów)."""
    text = open(CSV_PATH, 'rb').read().decode('utf-8')
    lines = text.split('\n')
    if lines[0].rstrip('\r').endswith(';jezyk'):
        print('Kolumna jezyk już istnieje.')
        return 0
    assert lines[-1] == ''
    out = [lines[0] + ';jezyk'] + [l + ';fr' for l in lines[1:-1]] + ['']
    with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(out))
    print('Dodano kolumnę jezyk (%d wierszy fr).' % (len(out) - 2))
    return 0


def add_columns():
    """Jednorazowo (0.10.0): pusta kolumna W (wołacz) na końcu każdego wiersza."""
    text = open(CSV_PATH, encoding='utf-8', newline='').read()
    rows = list(csv.reader(io.StringIO(text.lstrip('\ufeff')), delimiter=';'))
    if rows[0][-1] == 'W':
        print('Kolumny już istnieją.')
        return 0
    out = io.StringIO()
    w = csv.writer(out, delimiter=';', lineterminator='\n')
    w.writerow(rows[0] + ['W'])
    w.writerows(r + [''] for r in rows[1:])
    with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
        f.write(('\ufeff' if text.startswith('\ufeff') else '') + out.getvalue())
    print('Dodano kolumnę W (%d wierszy).' % (len(rows) - 1))
    return 0


def build(check=False):
    header, rows = read_csv()
    lines, consts = read_html_consts(HTML_PATH)
    errors = validate(header, rows, consts)
    if errors:
        print('BŁĘDY CSV:\n  ' + '\n  '.join(errors))
        return 1
    new = render_lines(*generate(rows, consts))
    changed = [n for n in GENERATED if lines[consts['_line_' + n]] != new[n]]
    if check:
        if changed:
            print('NIEZGODNE: index.html ≠ CSV w blokach: ' + ', '.join(changed))
            return 1
        people = sum(1 for r in rows if r['oceniane'] == 'tak')
        print('ZGODNE: index.html = CSV (%d rekordów ocenianych, %d w indeksie, razem %d)'
              % (people, len(rows) - people, len(rows)))
        return 0
    for n in GENERATED:
        lines[consts['_line_' + n]] = new[n]
    with open(HTML_PATH, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(lines))
    print('Zapisano index.html; zmienione bloki: ' + (', '.join(changed) or 'brak'))
    return 0


def audit_v02():
    base = os.path.join(ROOT, 'archiwum', 'v0.2')
    _, c = read_html_consts(os.path.join(base, 'ONOMA_LOGOS_FR_02.html'))
    with open(os.path.join(base, 'ONOMA_LOGOS_nazwiska.csv'), encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f, delimiter=';'))[1:]
    people = c['people']
    print('rekordy treningowe:', len(people))
    print('rekordy uzupełniające:', len(c['pending']))
    print('łącznie (HTML):', len(people) + len(c['pending']), '| wiersze CSV:', len(rows))
    print('formy przypadków zależnych:', sum(len(p[5]) for p in people))
    print('typy:', len(c['rules']), '| źródła:', len(c['sources']), '| zestawy:', len(c['groups']))
    ids = [p[0] for p in people]
    print('powielone ID treningowe:', len(ids) - len(set(ids)), '| CSV bez ID:', sum(1 for r in rows if not r[0]))
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if '--dodaj-kolumny' in sys.argv:
        sys.exit(add_columns())
    if '--dodaj-jezyk' in sys.argv:
        sys.exit(add_language_column())
    if '--audit-v02' in sys.argv:
        sys.exit(audit_v02())
    sys.exit(build(check='--check' in sys.argv))
