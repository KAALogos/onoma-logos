"""Import modułów 0.16.0 (9.12.2026): domknięcie antroponimii i nazwy geograficzne.

Uruchomienie: python -I tools/migracja_016.py
Banki GPT (data/import/*_GPT_2026-12-09.csv, polecenia na Dysku ONOMA LOGOS/<MODUŁ>):
  io imiona obce, wl władcy i święci, as nazwiska azjatyckie, sk/nl skandynawskie i niderlandzkie,
  tp miejscowości polskie, pa państwa i krainy, ms miasta świata, ge rzeki, góry, wyspy.
Korekty banku GPT:
- kody źródeł: UŁ → UL; PP (bez adresu w źródłach aplikacji) pominięte; rekord oceniany bez kodu → niepewny,
- nazwy mieszkańców: wielka litera zgodnie z GPT (Krakowianin; RJP od 1.01.2026). Pierwotna zamiana na małą
  literę w 0.16.0 była błędem — cofnięta w 0.17.0,
- Węgry: przyimek tylko „na” (GPT podał też „we”); Jacques: N główne Jacques’em, wariant Jakiem,
- PROMOTE: rekordy „niepewne”, których formy są regularne, a wątpliwość GPT dotyczyła tylko braku
  osobnego hasła, przyimka albo nazwy mieszkańca (lista poniżej) → zgodny_z_regula.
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
IMP = os.path.join(ROOT, 'data', 'import')
HTML = os.path.join(ROOT, 'index.html')
DATE = '2026-12-09'
MODULES = [('IMIONA_OBCE', ['io']), ('WLADCY', ['wl']), ('AZJATYCKIE', ['as']),
           ('SKANDYNAWSKIE_NIDERLANDZKIE', ['sk', 'nl']), ('MIEJSCOWOSCI', ['tp']), ('PANSTWA', ['pa']),
           ('MIASTA_SWIATA', ['ms']), ('GEOGRAFIA', ['ge'])]
ALL = {'io': 'Wszystkie imiona obce', 'wl': 'Wszyscy władcy i święci', 'as': 'Wszystkie azjatyckie',
       'sk': 'Wszystkie skandynawskie', 'nl': 'Wszystkie niderlandzkie', 'tp': 'Wszystkie miejscowości',
       'pa': 'Wszystkie państwa i krainy', 'ms': 'Wszystkie miasta', 'ge': 'Wszystkie rzeki, góry i wyspy'}
CODE = {'UŁ': 'UL', 'PP': None}
SRCNAME = {'RJP': 'RJP, Zasady pisowni i interpunkcji polskiej', 'WSO': 'Wielki słownik ortograficzny PWN',
           'WSJP': 'Wielki słownik języka polskiego PAN', 'DS': 'Dobry słownik', 'UG': 'Poradnia językowa UG',
           'UW': 'Poradnia językowa UW', 'UL': 'Poradnia językowa UŁ', 'UAM': 'Poradnia językowa UAM',
           'NCK': 'Ojczysty – dodaj do ulubionych (NCK)', 'KSNG': 'KSNG, urzędowe polskie nazwy geograficzne świata',
           'PP': 'Poradnia językowa PWN'}
PROMOTE = {'Cesare', 'Giuseppe', 'André', 'René', 'Jean-Jacques', 'Jean-Luc', 'Strindberg', 'Edberg', 'Stoltenberg',
           'Vinterberg', 'Hammarskjöld', 'Barents', 'Abel', 'Appel', 'Rutte', 'van Persie', 'Brahe', 'Grunwald',
           'Sandomierz', 'Kędzierzyn-Koźle', 'Czarnolas', 'Bahrajn', 'Filipiny', 'Sri Lanka', 'Nowa Zelandia',
           'Podhale', 'Kresy', 'Toskania', 'Prowansja', 'Katalonia', 'Kurdystan', 'Wybrzeże Kości Słoniowej', 'Fidżi',
           'Dallas', 'Las Vegas', 'Rio de Janeiro', 'Bordeaux'}
PROMOTED, DEMOTED = [], []


def slug(s):
    t = s.lower()
    for a, b in zip('ąćęłńóśźżáéíóúöüőűčřšžýěůåäøæ', 'acelnoszzaeiouououcrszyeuaaoa'):
        t = t.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '_', t).strip('_')[:24]


def codes(v):
    out = [CODE.get(c.strip(), c.strip()) for c in v.split('|')]
    return ' | '.join(dict.fromkeys(c for c in out if c))


def prepare(name, lang):
    rows = [r for r in csv.DictReader(open(os.path.join(IMP, '%s_GPT_%s.csv' % (name, DATE)), encoding='utf-8-sig',
                                           newline=''), delimiter=';') if r['jezyk'] == lang]
    for r in rows:
        r['podstawa'] = codes(r['podstawa'])
        nm = r.get('nazwisko') or r.get('nazwa')
        if r['status_weryfikacji'] == 'niepewny' and nm in PROMOTE:
            assert all(r[c].strip() for c in ('D', 'C', 'B', 'N', 'Ms')), nm
            r['status_weryfikacji'] = 'zgodny_z_regula'
            PROMOTED.append(nm)
        if r['status_weryfikacji'] != 'niepewny' and not r['podstawa']:
            r['status_weryfikacji'] = 'niepewny'
            DEMOTED.append(nm)
        if lang in ('tp', 'ms'):
            r['mieszkaniec'] = r['mieszkaniec'][:1].upper() + r['mieszkaniec'][1:]
            r['mieszkanka'] = r['mieszkanka'][:1].upper() + r['mieszkanka'][1:]
        if nm == 'Węgry':
            r['przyimek'] = 'na'
        if r['ID'] == 'io_jacques':  # GPT: N „Jakiem” jako forma główna; główna Jacques’em, Jakiem jako wariant
            r['N'] = 'Jacques’em'
            r['warianty'] = 'Jacques’a | Jacques’owi | Jacques’a | Jakiem | Jacques’u | Jacques’u'
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    path = os.path.join(IMP, '%s_GPT_%s_%s.csv' % (name, DATE, lang))
    open(path, 'w', encoding='utf-8', newline='').write(out.getvalue())
    return path, rows


def src_name(part):
    part = part.strip()
    code = part.split(',')[0].split(' ')[0]
    code2 = CODE.get(code, code)
    if code2 is None:
        return ''
    return SRCNAME.get(code2, code2) + part[len(code):] if code2 in SRCNAME else part


def rules_file(name):
    rows = list(csv.DictReader(open(os.path.join(IMP, '%s_reguly_GPT_%s.csv' % (name, DATE)), encoding='utf-8-sig',
                                    newline=''), delimiter=';'))
    for r in rows:
        r['zrodlo'] = '; '.join(x for x in (src_name(p) for p in r['zrodlo'].split('|')) if x)
        r['url'] = r['url'].split('|')[0].strip()
    path = os.path.join(IMP, '%s_reguly_GPT_%s_przygotowany.csv' % (name, DATE))
    w = csv.DictWriter(open(path, 'w', encoding='utf-8', newline=''), fieldnames=list(rows[0]), delimiter=';',
                       lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return path, [r['klucz'] for r in rows]


def set_groups(lang, rows):
    labels = list(dict.fromkeys(g.strip() for r in rows for g in r['zestawy'].split('|') if g.strip()))
    s = open(HTML, encoding='utf-8', newline='').read()
    m = re.search(r'^const groups=(\{.*\});$', s, re.M)
    g = {k: v for k, v in json.loads(m.group(1)).items() if not k.startswith(lang + '_')}
    g[lang + '_all'] = ALL[lang]
    for lb in labels:
        g[lang + '_' + slug(lb)] = lb
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    open(HTML, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for name, langs in MODULES:
        rf, order = rules_file(name)
        import_gpt.add_rules(rf, order)
        for lang in langs:
            path, rows = prepare(name, lang)
            set_groups(lang, rows)
            import_gpt.main(lang, path, rf, {})
    print('Przeniesione do ocenianych (%d): %s' % (len(PROMOTED), ', '.join(PROMOTED)))
    print('Bez kodu źródła → niepewny (%d): %s' % (len(DEMOTED), ', '.join(DEMOTED)))
