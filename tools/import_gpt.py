"""Import banku przygotowanego przez GPT (moduły od 0.9.0: pl, później imiona i inne języki).

Uruchomienie: python -I tools/import_gpt.py <jezyk> <plik_nazwisk.csv> <plik_regul.csv>
Usuwa z data/ONOMA_LOGOS_nazwiska.csv wiersze danego języka i dopisuje je z pliku GPT.
Tytuły typów pochodzą z pliku reguł (kolumna `tytul`). Rekordy `niepewny` → indeks (bez oceny).
Kolumny opcjonalne: lm_M, lm_D, forma_zenska, W (wołacz); `imie` zamiast `nazwisko`.
Reguły (index.html: const rules) dopisuje tools/import_gpt.py --reguly (patrz main).
"""
import csv
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, 'data', 'ONOMA_LOGOS_nazwiska.csv')
HTML_PATH = os.path.join(ROOT, 'index.html')


def codes(value, codemap):
    out = []
    for c in re.split(r'[|,]', value):
        c = c.strip()
        if c:
            out.append(codemap.get(c, c))
    return ', '.join(dict.fromkeys(out))


def main(lang, names, rules_csv, codemap):
    titles = {g['klucz']: g['tytul'] for g in csv.DictReader(open(rules_csv, encoding='utf-8-sig'), delimiter=';')}
    text = open(CSV_PATH, encoding='utf-8', newline='').read()
    rows = list(csv.reader(io.StringIO(text.lstrip('﻿')), delimiter=';'))
    header = rows[0]
    body = [x for x in rows[1:] if x and x[header.index('jezyk')] != lang]
    src = list(csv.DictReader(open(names, encoding='utf-8-sig', newline=''), delimiter=';'))
    out = io.StringIO()
    w = csv.writer(out, delimiter=';', lineterminator='\n')
    w.writerow(header)
    w.writerows(body)
    for r in src:
        unsure = r['status_weryfikacji'] == 'niepewny'
        c = codes(r['podstawa'], codemap)
        geo = 'nazwa' in r  # nazwy geograficzne: kolumny nazwa, opis, przyimek, mieszkańcy, przymiotnik
        d = {'ID': r['ID'], 'osoba lub postać': r['nazwa'] + ', ' + r['opis'] if geo else r['osoba'],
             'nazwisko / nazwa': r['nazwa'] if geo else r.get('nazwisko') or r['imie'],
             'rodzaj': r['rodzaj'] if geo else 'f' if r['rodzaj'] in ('k', 'f') else 'm', 'zestawy': r['zestawy'],
             'przyimek': r.get('przyimek', ''), 'mieszkaniec': r.get('mieszkaniec', ''),
             'mieszkanka': r.get('mieszkanka', ''), 'przymiotnik': r.get('przymiotnik', ''),
             'typ fleksyjny': titles[r['typ']], 'D': r['D'], 'C': r['C'], 'B': r['B'], 'N': r['N'], 'Ms': r['Ms'],
             'źródło występowania': '', 'źródło fleksji': c, 'status': 'Sprawdzono: ' + r['uzasadnienie'],
             'wymowa': r.get('wymowa', ''), 'oceniane': 'nie' if unsure else 'tak',
             'status_weryfikacji': r['status_weryfikacji'], 'podstawa_weryfikacji': c, 'korekta': '',
             'warianty': '' if unsure else r.get('warianty', ''), 'jezyk': lang,
             'lm_M': r.get('lm_M', ''), 'lm_D': r.get('lm_D', ''), 'forma_zenska': r.get('forma_zenska', ''), 'W': r.get('W', '')}
        w.writerow([d.get(h, '') for h in header])
    with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
        f.write(('﻿' if text.startswith('﻿') else '') + out.getvalue())
    print('%s: %d rekordów (%d ocenianych)' % (lang, len(src), sum(r['status_weryfikacji'] != 'niepewny' for r in src)))


def add_rules(rules_csv, order, url_override=None):
    """Dopisuje reguły z pliku GPT do const rules w index.html (klucze z `order`)."""
    s = open(HTML_PATH, encoding='utf-8', newline='').read()
    m = re.search(r'^const rules=(\{.*\});$', s, re.M)
    rules = json.loads(m.group(1))
    G = {g['klucz']: g for g in csv.DictReader(open(rules_csv, encoding='utf-8-sig'), delimiter=';')}
    for k in order:
        g = G[k]
        url = (url_override or {}).get(k) or g['url'].split('|')[0].strip()
        rules[k] = {'title': g['tytul'], 'text': g['tekst'], 'example': g['przyklad'], 'source': g['zrodlo'], 'url': url}
    s = s[:m.start(1)] + json.dumps(rules, ensure_ascii=False) + s[m.end(1):]
    open(HTML_PATH, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1], sys.argv[2], sys.argv[3], {})
