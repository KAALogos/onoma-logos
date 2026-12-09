"""Testy danych ONOMA LOGOS (bez zależności zewnętrznych).
    python -I tests/test_dane.py
Kod wyjścia 0 = wszystkie testy zaliczone.
"""
import csv
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from build_data import (CSV_PATH, HTML_PATH, LANGS, generate, read_csv, read_html_consts,  # noqa: E402
                        render_lines, validate)

A = '’'
OTHER = tuple(l + '_' for l in LANGS if l != 'fr')  # przedrostki kluczy modułów innych niż francuski
results = []


def test(name):
    def wrap(fn):
        try:
            detail = fn()
            results.append((True, name, detail or ''))
        except AssertionError as e:
            results.append((False, name, str(e)))
        return fn
    return wrap


header, rows = read_csv()
lines, consts = read_html_consts(HTML_PATH)
people, meta, pending = consts['people'], consts['meta'], consts['pending']


@test('T13 zgodność banku w index.html z CSV (people, meta, pending)')
def _():
    new = render_lines(*generate(rows, consts))
    for n in ('people', 'meta', 'pending'):
        assert lines[consts['_line_' + n]] == new[n], 'blok %s różni się od CSV' % n
    return '%d ocenianych + %d w indeksie = %d' % (len(people), len(pending), len(rows))


@test('T13b walidacja schematu CSV (statusy, kody źródeł, zestawy, podstawy korekt)')
def _():
    errors = validate(header, rows, consts)
    assert not errors, '; '.join(errors[:10])


@test('T14 brak powielonych identyfikatorów (CSV, people, meta)')
def _():
    ids = [r['ID'] for r in rows]
    assert all(ids), 'puste ID'
    assert len(ids) == len(set(ids)), 'powielone ID w CSV'
    pids = [p[0] for p in people]
    assert len(pids) == len(set(pids)), 'powielone ID w people'
    assert set(pids) == set(meta), 'meta ≠ people'
    return '%d unikalnych ID' % len(ids)


@test('Liczby banku francuskiego (stan 0.2.1–0.2.5)')
def _():
    fr = [r for r in rows if r['jezyk'] == 'fr']
    fp = [p for p in people if p[1] == 'fr']
    assert len(fr) == 212, len(fr)
    assert len(fp) == 128, len(fp)
    assert len([p for p in pending if p.get('lang', 'fr') == 'fr']) == 84
    assert sum(len(p[5]) for p in fp) == 640
    st = {}
    for r in fr:
        st[r['status_weryfikacji']] = st.get(r['status_weryfikacji'], 0) + 1
    assert st == {'potwierdzony_zrodlem': 47, 'zgodny_z_regula': 81, 'niepewny': 3, 'indeks': 81}, st
    return str(st)


@test('Regresja FR: dane francuskie identyczne z wersją 0.7.4 (SHA-256; 0.7.4: korekta Bonaparte)')
def _():
    import json
    h = lambda o: hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    fr_people = [p for p in people if p[1] == 'fr']
    fr_meta = {k: v for k, v in meta.items() if not k.startswith(OTHER)}
    fr_pending = [p for p in pending if p.get('lang', 'fr') == 'fr']
    fr_rules = {k: v for k, v in consts['rules'].items() if not k.startswith(OTHER)}
    fr_groups = {k: v for k, v in consts['groups'].items() if not k.startswith(OTHER)}
    base = {'people': ('0caa7a2789379408979cd1d439e6f8bc91b1f5cf3deeb78691c42782f5e9ab25', fr_people),
            'meta': ('bf5a55c3a37b80b4e9e100709d1c9c0e1104e9b35bbf8e7877f3d42368304181', fr_meta),
            'pending': ('2b8a45797e23dcce12ce00f36d52f0f91572f067ca289c15739bb8cf720c07af', fr_pending),
            'rules': ('fb5aff5067c3e8b88c8078c8c578390ccb2f57026efa4cbddd4459a3f97013f2', fr_rules),
            'groups': ('b07c37c5bdbed1346097e98c108cca507b176d868f1e1fed4bb0b3cb62675a01', fr_groups)}
    for n, (sha, obj) in base.items():
        assert h(obj) == sha, 'zmieniono dane francuskie: ' + n
    return 'people, meta, pending, rules, groups — bez zmian'


@test('Bank angielski: liczby, statusy, język, typy i zestawy')
def _():
    en = [r for r in rows if r['jezyk'] == 'en']
    ep = [p for p in people if p[1] == 'en']
    epend = [p for p in pending if p.get('lang') == 'en']
    assert len(en) == len(ep) + len(epend), (len(en), len(ep), len(epend))
    assert len(ep) >= 150, len(ep)
    assert all(p[0].startswith('en_') and p[4].startswith('en_') for p in ep), 'ID lub typ bez przedrostka en_'
    assert all(all(g.startswith('en_') for g in meta[p[0]]['groups']) for p in ep), 'nazwisko angielskie w zestawie francuskim'
    assert all(not p[0].startswith('en_') and not p[4].startswith('en_') for p in people if p[1] == 'fr')
    assert all(p['group'].startswith('en_') for p in epend)
    st = {}
    for r in en:
        st[r['status_weryfikacji']] = st.get(r['status_weryfikacji'], 0) + 1
    assert set(st) <= {'potwierdzony_zrodlem', 'zgodny_z_regula', 'niepewny', 'indeks'}, st
    types = {}
    for p in ep:
        types[p[4]] = types.get(p[4], 0) + 1
    assert set(types) == {k for k in consts['rules'] if k.startswith('en_')}, types
    return '%d rekordów: %d ocenianych (%d form), %d poza oceną; %s' % (
        len(en), len(ep), sum(len(p[5]) for p in ep), len(epend), st)


@test('Rekordy niepewne nie są oceniane automatycznie, ale są w indeksie')
def _():
    unsure = [r for r in rows if r['status_weryfikacji'] in ('niepewny', 'indeks')]
    pids = {p[0] for p in people}
    assert all(r['oceniane'] == 'nie' and r['ID'] not in pids for r in unsure)
    names = {(p['name'], p['s']) for p in pending}
    assert all((r['osoba lub postać'], r['nazwisko / nazwa']) in names for r in unsure)
    return '%d rekordów poza oceną' % len(unsure)


@test('Liczba mnoga: pozycje 6–7 w ćwiczeniach, regularność M. i D.')
def _():
    bad = []
    lm = [p for p in people if len(p[5]) > 6]
    for p in lm:
        s, f = p[3], p[5]
        if len(f) != 8 or (p[1] != 'im' and f[5] != ''):
            bad.append('%s: układ form %r' % (p[0], f))
            continue
        M, D = f[6], f[7]
        if p[4] == 'pl_adj':
            if D != s + 'ch':
                bad.append('%s lm D: %s' % (p[0], D))
        elif not (M.endswith('owie') and D == M[:-4] + 'ów'):
            bad.append('%s lm: %s / %s' % (p[0], M, D))
        if consts['extra'][p[0]]['lm'] != [M, D]:
            bad.append('%s: extra ≠ formy' % p[0])
    assert not bad, '; '.join(bad)
    assert len(lm) >= 80, len(lm)
    return '%d nazwisk z liczbą mnogą' % len(lm)


@test('Regularność form względem typu fleksyjnego')
def _():
    bad = []
    for p in people:
        strip = lambda x: re.sub(r'^(von der |von |zu |van )', '', x) if p[1] == 'de' else x.replace('de La ', '').replace('de ', '')
        s, t, f = strip(p[3]), p[4], [strip(x) for x in p[5]]
        cons = lambda: [s + 'a', s + 'owi', s + 'a', (s[:-1] + 'kiem') if s.endswith('c') else s + 'em', None]
        sil = lambda: [s + A + 'a', s + A + 'owi', s + A + 'a', s + A + 'em', None]
        kg = s[-1:].lower() in ('k', 'g')
        econ = lambda: [s + 'a', s + 'owi', s + 'a', s + ('iem' if kg else 'em'), None]
        econ2 = lambda: [s + 'a', s + 'owi', s + 'a', (s[:-1] + 'kiem') if s.endswith('c') else s + ('iem' if kg else 'em'), None]
        fa = lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None]
        fixed = lambda: [s] * 5
        fem = lambda: fa() if s.endswith('a') else fixed()
        acc = lambda: [None, None, s, None, None]
        plur = lambda: [None, None, s, f[3] if f[3].endswith('mi') else '?', f[4] if f[4].endswith('ch') else '?']
        exp = {'en_con': econ, 'en_ay': lambda: [s + 'a', s + 'owi', s + 'a', s + 'em', s + 'u'],
               'en_silent': sil, 'en_y': lambda: [s + A + 'ego', s + A + 'emu', s + A + 'ego', s + 'm', s + 'm'],
               'en_ie': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'en_fixed': lambda: [s] * 5, 'en_female': lambda: [s] * 5,
               'en_a': lambda: [s[:-1] + 'y', s[:-1] + 'ie', s[:-1] + 'ę', s[:-1] + 'ą', s[:-1] + 'ie'],
               'con': cons, 'mutecon': cons, 'ay': cons, 'silent': sil, 'silent_es': sil,
               'y': lambda: [s + A + 'ego', s + A + 'emu', s + A + 'ego', s + 'm', s + 'm'],
               'ie': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'vowel': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'vowelx': lambda: [s + A + 'go', s + A + 'mu', s + A + 'go', s + A + 'm', s + A + 'm'],
               'fixed': lambda: [s] * 5, 'female': lambda: [s] * 5,
               'particle': lambda: sil() if s.endswith('e') else cons(),
               'a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'de_con': econ, 'de_particle': econ, 'de_female': lambda: [s] * 5,
               'de_el': lambda: [s[:-2] + 'la', s[:-2] + 'lowi', s[:-2] + 'la', s[:-2] + 'lem', s[:-2] + 'lu'],
               'de_e': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'de_i': lambda: [s + 'ego', s + 'emu', s + 'ego', s + 'm', s + 'm'],
               'de_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'pl_con': econ,
               'pl_mobile': lambda: [None, None, f[0], None, None] if f[0].endswith('a') else ['?'] * 5,
               'pl_adj': lambda: [(s if s.endswith('i') else s[:-1]) + 'ego', (s if s.endswith('i') else s[:-1]) + 'emu',
                                  (s if s.endswith('i') else s[:-1]) + 'ego', (s if s.endswith('i') else s[:-1] + 'y') + 'm',
                                  (s if s.endswith('i') else s[:-1] + 'y') + 'm'],
               'pl_female_adj': lambda: [s[:-1] + ('iej' if s[-2:-1] in 'kg' else 'ej')] * 2 + [s[:-1] + 'ą'] * 2
                                        + [s[:-1] + ('iej' if s[-2:-1] in 'kg' else 'ej')],
               'pl_female': lambda: [s] * 5,
               'pl_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'pl_o': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'pl_owa': lambda: ([s[:-1] + 'ej'] * 2 + [s[:-1] + 'ą'] * 2 + [s[:-1] + 'ej']) if s.endswith('owa')
                                 else [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'it_i': lambda: [(s[:-1] if s.endswith('li') else s) + 'ego', (s[:-1] if s.endswith('li') else s) + 'emu',
                                (s[:-1] if s.endswith('li') else s) + 'ego', s + 'm', s + 'm'],
               'it_e': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'es_e': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'it_o': lambda: [s[:-1] + 'a', s[:-1] + 'owi', s[:-1] + 'a', None, None],
               'es_o': lambda: [s] * 5 if p[0] == 'es_franco' else [s[:-1] + 'a', s[:-1] + 'owi', s[:-1] + 'a', None, None],
               'it_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'es_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'es_con': econ, 'it_fixed': lambda: [s] * 5,
               'it_female': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None] if s.endswith('a') else [s] * 5,
               'es_female': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None] if s.endswith('a') else [s] * 5,
               'an_es': econ, 'an_on': econ, 'an_eus': econ, 'an_usz': econ, 'an_us': econ, 'an_con': lambda: [None] * 5 if s == 'Aleksander' else econ(),
               'an_y': lambda: [s[:-1] + 'ego', s[:-1] + 'emu', s[:-1] + 'ego', s + 'm', s + 'm'],
               'an_a_m': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'an_f_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'an_f_fixed': lambda: [s] * 5, 'an_irr': lambda: [None] * 5,
               'hu_con': econ, 'cs_con': econ,
               'hu_digraph': lambda: [s + 'a', s + 'owi', s + 'a', s + 'em', s + 'u'],
               'hu_i': lambda: [s + 'ego', s + 'emu', s + 'ego', s + 'm', s + 'm'],
               'hu_pol': lambda: [s[:-1] + 'ego', s[:-1] + 'emu', s[:-1] + 'ego', s + 'm', s + 'm'],
               'hu_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'cs_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'hu_female': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None] if s.endswith('a') else [s] * 5,
               'cs_female': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None] if s.endswith('a') else [s] * 5,
               'cs_adj': lambda: [s[:-1] + ('iego' if s[-2] in 'kg' else 'ego'), s[:-1] + ('iemu' if s[-2] in 'kg' else 'emu'),
                                  s[:-1] + ('iego' if s[-2] in 'kg' else 'ego'), s[:-1] + ('im' if s[-2] in 'kg' else 'ym'), None],
               'cs_female_ova': lambda: [s[:-1] + ('iej' if s[-2] in 'kg' else 'ej'), None, s[:-1] + 'ą', s[:-1] + 'ą', None],
               'ru_ow': econ, 'ru_con': econ, 'uk_con': lambda: [None] * 5 if s.endswith('ś') else econ(),
               'ru_oj': lambda: [s + 'a', s + 'owi', s + 'a', s + 'em', s + 'u'],
               'ru_adj': lambda: [(s if s.endswith('i') else s[:-1]) + 'ego', (s if s.endswith('i') else s[:-1]) + 'emu',
                                  (s if s.endswith('i') else s[:-1]) + 'ego', s + 'm', s + 'm'],
               'uk_adj': lambda: [(s if s.endswith('i') else s[:-1]) + 'ego', (s if s.endswith('i') else s[:-1]) + 'emu',
                                  (s if s.endswith('i') else s[:-1]) + 'ego', s + 'm', s + 'm'],
               'ru_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'uk_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'ru_female_noun': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None],
               'ru_female_adj': lambda: [None, None, s[:-1] + 'ą', s[:-1] + 'ą', None],
               'uk_female_adj': lambda: [None, None, None, s[:-1] + 'ą', None],
               'ru_female': lambda: [s] * 5, 'uk_female': lambda: [s] * 5,
               'uk_ko': lambda: [s[:-1] + 'i', s[:-2] + 'ce', s[:-1] + 'ę', s[:-1] + 'ą', s[:-2] + 'ce'],
               'im_m_e': lambda: [s + 'a', s + 'owi', s + 'a', s + ('iem' if kg else 'em'), None, None],
               'im_m_u': lambda: [s + 'a', s + 'owi', s + 'a', s + ('iem' if kg else 'em'), s + 'u', s + 'u'],
               'im_m_mobile': lambda: [None, None, f[0], None, None, None],
               'im_m_y': lambda: [(s[:-1] if s.endswith(('y', 'li')) else s) + 'ego', (s[:-1] if s.endswith(('y', 'li')) else s) + 'emu',
                                  (s[:-1] if s.endswith(('y', 'li')) else s) + 'ego', s + 'm', s + 'm', s],
               'im_m_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None, s[:-1] + 'o'],
               'im_f_a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None, s[:-1] + 'o'],
               'im_f_ia': lambda: ([s[:-2] + 'i'] * 2 + [s[:-1] + 'ę', s[:-1] + 'ą', s[:-2] + 'i', None])
                                  if s.endswith('ja') and s[-3] in 'aeiouy' else
                                  [s[:-1] + 'i', s[:-1] + 'i', s[:-1] + 'ę', s[:-1] + 'ą', s[:-1] + 'i', s[:-1] + 'o'],
               'im_f_dim': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None, None],
               # 0.16.0: imiona obce, władcy, nazwiska azjatyckie, skandynawskie, niderlandzkie
               'io_con': lambda: [None] * 5 if s == 'Ferenc' else econ2(), 'as_con': econ2, 'sk_con': lambda: [None] * 5 if s == 'Nobel' else econ2(),
               'nl_con': lambda: [None] * 5 if s == 'Bruegel' else econ2(), 'sk_sen': econ2,
               'io_mute': lambda: [s + A + 'a', s + A + 'owi', s + A + 'a', s + A + 'em', None, None],
               'io_y': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm', None] if s.endswith('ie') else
                       [s + A + 'ego', s + A + 'emu', s + A + 'ego', s + 'm', s + 'm', None],
               'as_i': lambda: [s + 'ego', s + 'emu', s + 'ego', s + 'm', s + 'm'],
               'io_f_a': fa, 'as_a': fa, 'io_a_m': fa,
               'io_f_fixed': fixed, 'sk_female': fem, 'nl_female': fem, 'as_female': fem,
               'wl_liczebnik': lambda: [x if x.endswith(' ' + s.split()[-1]) else '?' for x in f[:5]],
               # nazwy geograficzne: biernik = mianownik (rodzaj męski nieżywotny, nijaki, liczba mnoga)
               'tp_ow': acc, 'tp_con_a': acc, 'tp_con_u': acc, 'tp_zmiana': acc, 'tp_o': acc,
               'pa_m': acc, 'pa_n': acc, 'ge_m': acc, 'ms_con': acc, 'ms_temat': acc,
               'tp_lm': plur, 'pa_lm': plur, 'ge_lm': plur, 'ms_lm': plur,
               'tp_a': fa, 'pa_a': fa, 'ge_f_a': fa, 'ms_a': fa,
               'pa_fixed': fixed, 'ms_fixed': fixed, 'ge_fixed': fixed}.get(t, lambda: [None] * 6)()
        for i, e in enumerate(exp):
            if e is not None and (i >= len(f) or f[i] != e):
                bad.append('%s %s: %s ≠ %s' % (p[0], ['D', 'C', 'B', 'N', 'Ms', 'W'][i], f[i] if i < len(f) else '—', e))
        if t in ('silent', 'en_silent') and A in f[4] and not f[4].endswith(A + 'u'):
            bad.append('%s Ms: apostrof przy zmianie tematu' % p[0])
    assert not bad, '; '.join(bad)


@test('Apostrof tylko jako ’ (U+2019) w bazie')
def _():
    bad = [p[0] for p in people for x in p[5] if re.search("['‘ʼ]", x)]
    assert not bad, bad


@test('Korekty mają uzasadnienie i podstawę')
def _():
    corr = [r for r in rows if r['korekta']]
    assert corr, 'brak korekt'
    for r in corr:
        assert r['podstawa_weryfikacji'] and len(r['korekta']) > 40, r['ID']
    return ', '.join('%s (%s)' % (r['ID'], r['korekta'].split(' (')[0]) for r in corr)


@test('Źródła: index.html = docs/ONOMA_LOGOS_zrodla.md (kody i adresy)')
def _():
    md = open(os.path.join(ROOT, 'docs', 'ONOMA_LOGOS_zrodla.md'), encoding='utf-8').read()
    md_codes = re.findall(r'^- \*\*([A-Z0-9]+) — ', md, re.M)
    assert md_codes == list(consts['sources']), (md_codes, list(consts['sources']))
    for code, (_, _, url) in consts['sources'].items():
        if url:
            assert '](%s)' % url in md, 'brak adresu %s w MD' % code
    return '%d źródeł' % len(md_codes)


@test('Brak odsyłaczy do niepublicznych dokumentów Google w plikach publikowanych')
def _():
    bad = []
    for dirpath, _, files in os.walk(ROOT):
        if any(x in dirpath for x in ('.git', 'zrodla_oryginalne', 'node_modules')):
            continue
        for f in files:
            if f.endswith(('.html', '.md', '.csv', '.json', '.js', '.py')):
                t = open(os.path.join(dirpath, f), encoding='utf-8', errors='ignore').read()
                if re.search(r'docs\.google\.com/document/d/(172m6q|13zDHV|1ohX0A)', t):
                    bad.append(f)
    assert not bad, bad


@test('Archiwum v0.2: sumy kontrolne zgodne z MANIFEST.md')
def _():
    man = open(os.path.join(ROOT, 'archiwum', 'v0.2', 'MANIFEST.md'), encoding='utf-8').read()
    for f in ('ONOMA_LOGOS_FR_02.html', 'ONOMA_LOGOS_nazwiska.csv', 'ONOMA_LOGOS_zrodla.md'):
        h = hashlib.sha256(open(os.path.join(ROOT, 'archiwum', 'v0.2', f), 'rb').read()).hexdigest()
        assert h in man, f


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for ok, name, detail in results:
        print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, (' — ' + detail) if detail else ''))
    failed = sum(1 for r in results if not r[0])
    print('\n%d/%d zaliczonych' % (len(results) - failed, len(results)))
    sys.exit(1 if failed else 0)
