"""Import modułu imion starożytnych (0.15.0) z banku GPT z 9.12.2026.

Uruchomienie: python -I tools/migracja_an.py
Korekty banku GPT:
- kody źródeł: „IJP PAN” → IJPG, „WSJP PAN” → WSJP; ZPE (materiał edukacyjny) pominięte,
- rekordy „niepewny” z uzasadnieniem „nie potwierdzono indywidualnie oboczności” → zgodny_z_regula,
  jeśli miejscownik i wołacz zgadzają się z regularną obocznością (r:rz, t:ci, d:dzi, k:c, ch:sz, st:ści, n:ni …),
- reguła an_irr bez zdania o sposobie ćwiczenia.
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
SRC = os.path.join(ROOT, 'data', 'import', 'AN_nazwy_GPT_2026-12-09.csv')
RULES = os.path.join(ROOT, 'data', 'import', 'AN_reguly_GPT_2026-12-09.csv')
HTML = os.path.join(ROOT, 'index.html')
CODE = {'IJP PAN': 'IJPG', 'WSJP PAN': 'WSJP', 'DS': 'DS', 'ZPE': None}
SRCNAME = {'IJPG': 'IJP PAN, Gramatyka', 'WSJP': 'Wielki słownik języka polskiego PAN', 'DS': 'Dobry słownik'}
GROUPS = {'an_all': 'Wszystkie starożytne', 'an_phil': 'Filozofowie', 'an_writers': 'Pisarze i poeci',
          'an_rulers': 'Władcy i wodzowie', 'an_gods': 'Bogowie', 'an_heroes': 'Herosi i bohaterowie mitów',
          'an_lektury': 'Bohaterowie lektur'}
ORDER = ['an_es', 'an_on', 'an_eus', 'an_usz', 'an_us', 'an_con', 'an_y', 'an_a_m', 'an_irr', 'an_f_a', 'an_f_fixed']
ALT = [('st', 'ście'), ('tr', 'trze'), ('ch', 'sze'), ('r', 'rze'), ('t', 'cie'), ('d', 'dzie'), ('k', 'ce'), ('g', 'dze'),
       ('n', 'nie'), ('m', 'mie'), ('p', 'pie'), ('b', 'bie'), ('f', 'fie'), ('w', 'wie'), ('s', 'sie'), ('z', 'zie'), ('l', 'lu')]
PROMOTED = []


def loc(stem):
    for a, b in ALT:
        if stem.endswith(a):
            return stem[:-len(a)] + b


def promote(r):
    if r['status_weryfikacji'] != 'niepewny' or 'Nie potwierdzono indywidualnie oboczności' not in r['uzasadnienie'] \
            and 'Tantalu' not in r['uzasadnienie']:
        return
    s = r['nazwisko']
    fem = s.endswith('a')
    stem = s[:-1] if fem else s
    ms = loc(stem)
    w = stem + 'o' if fem else ms
    if ms and r['Ms'] == ms and r['W'] == w and (not fem or r['C'] == ms):
        r['status_weryfikacji'] = 'zgodny_z_regula'
        r['uzasadnienie'] = 'Regularna oboczność w miejscowniku (%s); model fleksji: https://gramsem.ijppan.pl/hasla/fleksja/.' % ms
        PROMOTED.append(s)


def codes(v):
    out = [CODE.get(c.strip(), c.strip()) for c in v.split('|')]
    return ' | '.join(c for c in out if c)


def prepare():
    rows = list(csv.DictReader(open(SRC, encoding='utf-8-sig', newline=''), delimiter=';'))
    for r in rows:
        r['podstawa'] = codes(r['podstawa'])
        promote(r)
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    path = SRC.replace('.csv', '_przygotowany.csv')
    open(path, 'w', encoding='utf-8', newline='').write(out.getvalue())
    return path


def rules_file():
    rows = list(csv.DictReader(open(RULES, encoding='utf-8-sig', newline=''), delimiter=';'))
    for r in rows:
        r['zrodlo'] = '; '.join(SRCNAME.get(CODE.get(c.strip(), c.strip()), c.strip()) for c in r['zrodlo'].split('|') if c.strip())
        r['url'] = r['url'].split('|')[0].strip()
        r['tekst'] = r['tekst'].replace(' Nie mieszaj obu wzorców podczas jednego ćwiczenia.', '')
    path = RULES.replace('.csv', '_przygotowany.csv')
    w = csv.DictWriter(open(path, 'w', encoding='utf-8', newline=''), fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return path


def add_groups():
    s = open(HTML, encoding='utf-8', newline='').read()
    m = re.search(r'^const groups=(\{.*\});$', s, re.M)
    g = {k: v for k, v in json.loads(m.group(1)).items() if not k.startswith('an_')}
    g.update(GROUPS)
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    open(HTML, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    rf = rules_file()
    import_gpt.add_rules(rf, ORDER)
    add_groups()
    import_gpt.main('an', prepare(), rf, {})
    print('Przeniesione do ocenianych (%d):' % len(PROMOTED), ', '.join(PROMOTED))
