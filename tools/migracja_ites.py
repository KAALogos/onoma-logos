"""Import modułów włoskiego i hiszpańskiego (0.12.0) z banku GPT z 9.12.2026.

Uruchomienie: python -I tools/migracja_ites.py
- podstawy GPT (tekst) → kody źródeł aplikacji (UW, UL, UAM, RJP, NCK, UG, DS, WSO);
  Ortograf.pl i artykuły spoza wykazu pomijane (adres zostaje w uzasadnieniu),
- Franco: nieodmienne (WSO wg Poradni UŁ; RJP 2003 — wyjątek „gen. Franco”) — zostaje w es_o jako wyjątek,
- przykłady reguł bez nazwisk z indeksu (Petrarca, Ortega y Gasset).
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
SRC = os.path.join(ROOT, 'data', 'import', 'ITES_nazwiska_GPT_2026-12-09.csv')
RULES = os.path.join(ROOT, 'data', 'import', 'ITES_reguly_GPT_2026-12-09.csv')
HTML = os.path.join(ROOT, 'index.html')
CODE = [('UŁ', 'UL'), ('UAM', 'UAM'), ('UW', 'UW'), ('UG', 'UG'), ('NCK', 'NCK'), ('RJP', 'RJP'),
        ('Dobry słownik', 'DS'), ('WSO', 'WSO')]
SRCNAME = {'UW': 'Poradnia językowa UW', 'UŁ': 'Poradnia językowa UŁ', 'UAM': 'Wydawnictwo Naukowe UAM',
           'UG': 'Poradnia językowa UG', 'NCK': 'NCK – Ojczysty', 'Dobry słownik': 'Dobry słownik',
           'RJP (porada fleksyjna z 2001 r.)': 'RJP – porada (2001)', 'RJP (porada fleksyjna z 2003 r.)': 'RJP – porada (2003)'}
GROUPS = {}
for l, adj in (('it', 'włoskie'), ('es', 'hiszpańskie')):
    GROUPS.update({l + '_all': 'Wszystkie ' + adj, l + '_writers': 'Pisarze i poeci', l + '_art': 'Sztuka i film',
                   l + '_music': 'Muzyka', l + '_hist': 'Historia i polityka', l + '_science': 'Nauka i odkrycia',
                   l + '_sport': 'Sport', l + '_heroes': 'Bohaterowie lektur'})
ORDER = {'it': ['it_i', 'it_o', 'it_e', 'it_a', 'it_fixed', 'it_particle', 'it_female'],
         'es': ['es_con', 'es_o', 'es_a', 'es_e', 'es_i', 'es_double', 'es_female']}
EXAMPLES = {'it_a': 'Volta → Volty, o Volcie; Verga → Vergi, o Verdze.',
            'es_double': 'Vargas Llosa → Vargasa Llosy; Ramón y Cajal → Ramóna y Cajala.'}


def codes(text):
    out = [c for k, c in CODE if k in text]
    return ' | '.join(dict.fromkeys(out))


def prepare(lang):
    rows = [r for r in csv.DictReader(open(SRC, encoding='utf-8-sig', newline=''), delimiter=';') if r['jezyk'] == lang]
    for r in rows:
        r['podstawa'] = codes(r['podstawa'])
        assert r['podstawa'], r['ID']
        for k in ('D', 'C', 'B', 'N', 'Ms', 'nazwisko', 'warianty'):
            r[k] = r[k].replace("'", '’')
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    path = SRC.replace('.csv', '_%s.csv' % lang)
    open(path, 'w', encoding='utf-8', newline='').write(out.getvalue())
    return path


def rules_file():
    rows = list(csv.DictReader(open(RULES, encoding='utf-8-sig', newline=''), delimiter=';'))
    for r in rows:
        r['zrodlo'] = '; '.join(SRCNAME.get(c.strip(), c.strip()) for c in r['zrodlo'].split(';')
                                if c.strip() and 'Ortograf' not in c and 'artykuł' not in c)
        r['przyklad'] = EXAMPLES.get(r['klucz'], r['przyklad'].replace(' | ', '; ') + '.')
        r['url'] = [u.strip() for u in r['url'].split('|') if 'ortograf.pl' not in u][0]
    path = RULES.replace('.csv', '_przygotowany.csv')
    w = csv.DictWriter(open(path, 'w', encoding='utf-8', newline=''), fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return path


def add_groups():
    s = open(HTML, encoding='utf-8', newline='').read()
    m = re.search(r'^const groups=(\{.*\});$', s, re.M)
    g = {k: v for k, v in json.loads(m.group(1)).items() if not k.startswith(('it_', 'es_'))}
    g.update(GROUPS)
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    open(HTML, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    rf = rules_file()
    import_gpt.add_rules(rf, ORDER['it'] + ORDER['es'])
    add_groups()
    for lang in ('it', 'es'):
        import_gpt.main(lang, prepare(lang), rf, {})
