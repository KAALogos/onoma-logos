"""Import modułu Imiona (0.10.0) z banku GPT z 8.12.2026.

Uruchomienie: python -I tools/migracja_im.py
Przed importem: apostrof typograficzny (’), imiona na -o (Bruno, Hugo, Iwo, Otto) oceniane
z formą wzorcową UW i wariantem krótszym, Pierre → indeks (brak źródła dla miejscownika).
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
SRC = os.path.join(ROOT, 'data', 'import', 'IM_imiona_GPT_2026-12-08.csv')
RULES = os.path.join(ROOT, 'data', 'import', 'IM_reguly_GPT_2026-12-08.csv')
HTML = os.path.join(ROOT, 'index.html')
GROUPS = {'im_all': 'Wszystkie imiona', 'im_m': 'Imiona męskie', 'im_f': 'Imiona żeńskie',
          'im_dim': 'Zdrobnienia', 'im_heroes': 'Bohaterowie lektur', 'im_tadeusz': 'Pan Tadeusz',
          'im_trylogia': 'Trylogia', 'im_lalka': 'Lalka', 'im_przedwiosnie': 'Przedwiośnie',
          'im_wesele': 'Wesele', 'im_chlopi': 'Chłopi', 'im_ferdydurke': 'Ferdydurke', 'im_dziady': 'Dziady',
          'im_kordian': 'Kordian', 'im_foreign': 'Imiona obce w polskim tekście', 'im_naz': 'Imię i nazwisko'}
ORDER = ['im_m_e', 'im_m_u', 'im_m_mobile', 'im_m_y', 'im_m_a', 'im_m_o', 'im_m_dim',
         'im_f_a', 'im_f_ia', 'im_f_dim', 'im_f_con', 'im_foreign', 'im_naz']
SRCNAME = {'UG': 'Poradnia językowa UG', 'UW': 'Poradnia językowa UW', 'NCK': 'NCK – Ojczysty',
           'RJP': 'RJP, Zasady pisowni'}


def prepare():
    rows = list(csv.DictReader(open(SRC, encoding='utf-8-sig', newline=''), delimiter=';'))
    for r in rows:
        for k in r:
            if k not in ('uzasadnienie',):
                r[k] = r[k].replace("'", '’')
        if r['ID'] in ('im_bruno', 'im_hugo', 'im_iwo', 'im_otto'):
            r['status_weryfikacji'] = 'potwierdzony_zrodlem'
        if r['ID'] == 'im_pierre':
            r['status_weryfikacji'] = 'niepewny'
            r['uzasadnienie'] = 'Miejscownik (o Pierze / o Pierrze) bez potwierdzenia w źródle.'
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
        r['zrodlo'] = '; '.join(SRCNAME.get(c.strip(), c.strip()) for c in r['zrodlo'].split('|') if c.strip())
        if r['klucz'] == 'im_foreign':
            r['przyklad'] = 'John → Johna; George → George’a, o George’u; Jacques → Jacques’a, z Jakiem.'
    path = RULES.replace('.csv', '_przygotowany.csv')
    w = csv.DictWriter(open(path, 'w', encoding='utf-8', newline=''), fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return path


def add_groups():
    s = open(HTML, encoding='utf-8', newline='').read()
    m = re.search(r'^const groups=(\{.*\});$', s, re.M)
    g = json.loads(m.group(1))
    g = {k: v for k, v in g.items() if not k.startswith('im_')}
    g.update(GROUPS)
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    open(HTML, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    rf = rules_file()
    import_gpt.add_rules(rf, ORDER)
    add_groups()
    import_gpt.main('im', prepare(), rf, {})
