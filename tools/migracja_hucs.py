"""Import modułów węgierskiego i czeskiego (0.14.0) z banku GPT z 9.12.2026.

Uruchomienie: python -I tools/migracja_ruuk.py
Korekty banku GPT:
- Dózsa: C i Ms Dózsy (temat na ż, jak róża → róży); GPT podał Dózsie,
- adres reguł RJP → dokument RJP z wykazu źródeł.
"""
import csv
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import import_gpt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data', 'import', 'HUCS_nazwiska_GPT_2026-12-09.csv')
RULES = os.path.join(ROOT, 'data', 'import', 'HUCS_reguly_GPT_2026-12-09.csv')
HTML = os.path.join(ROOT, 'index.html')
SRCNAME = {'NCK': 'NCK, Ojczysty – dodaj do ulubionych', 'WSO': 'Wielki słownik ortograficzny PWN', 'UW': 'Poradnia językowa UW', 'UG': 'Poradnia językowa UG', 'RJP': 'RJP, Zasady pisowni', 'DS': 'Dobry słownik'}
GROUPS = {}
for l, adj in (('hu', 'węgierskie'), ('cs', 'czeskie')):
    GROUPS.update({l + '_all': 'Wszystkie ' + adj, l + '_writers': 'Pisarze i poeci', l + '_heroes': 'Bohaterowie lektur',
                   l + '_music': 'Muzyka', l + '_art': 'Sztuka i film', l + '_hist': 'Historia i polityka',
                   l + '_science': 'Nauka', l + '_sport': 'Sport'})
ORDER = {'hu': ['hu_con', 'hu_digraph', 'hu_i', 'hu_a', 'hu_pol', 'hu_mobile', 'hu_female'],
         'cs': ['cs_con', 'cs_mobile', 'cs_a', 'cs_adj', 'cs_female_ova', 'cs_female']}
FIXED_Y = []


def fix_y(r):
    if r['nazwisko'] == 'Dózsa' and r['C'] == 'Dózsie':
        FIXED_Y.append(r['nazwisko'])
        r['C'] = r['Ms'] = 'Dózsy'


def prepare(lang):
    rows = [r for r in csv.DictReader(open(SRC, encoding='utf-8-sig', newline=''), delimiter=';') if r['jezyk'] == lang]
    for r in rows:
        fix_y(r)
        r['podstawa'] = ' | '.join(c.strip() for c in r['podstawa'].split('|') if c.strip())
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    path = SRC.replace('.csv', '_%s.csv' % lang)
    open(path, 'w', encoding='utf-8', newline='').write(out.getvalue())
    return path


def rules_file(rjp_url):
    rows = list(csv.DictReader(open(RULES, encoding='utf-8-sig', newline=''), delimiter=';'))
    for r in rows:
        r['zrodlo'] = '; '.join(SRCNAME.get(c.strip(), c.strip()) for c in re.split(r'[;|]', r['zrodlo']) if c.strip())
        r['url'] = rjp_url if 'rjp.pan.pl' in r['url'] else r['url'].split('|')[0].strip()
    path = RULES.replace('.csv', '_przygotowany.csv')
    w = csv.DictWriter(open(path, 'w', encoding='utf-8', newline=''), fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return path


def add_groups():
    s = open(HTML, encoding='utf-8', newline='').read()
    m = re.search(r'^const groups=(\{.*\});$', s, re.M)
    g = {k: v for k, v in json.loads(m.group(1)).items() if not k.startswith(('hu_', 'cs_'))}
    g.update(GROUPS)
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    open(HTML, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    s = open(HTML, encoding='utf-8').read()
    rjp = json.loads(re.search(r'^const sources=(\{.*\});$', s, re.M).group(1))['RJP'][2]
    rf = rules_file(rjp)
    import_gpt.add_rules(rf, ORDER['hu'] + ORDER['cs'])
    add_groups()
    for lang in ('hu', 'cs'):
        import_gpt.main(lang, prepare(lang), rf, {})
    print('Poprawione:', ', '.join(FIXED_Y))
