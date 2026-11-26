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
from build_data import (CSV_PATH, HTML_PATH, generate, read_csv, read_html_consts,  # noqa: E402
                        render_lines, validate)

A = '’'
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


@test('Liczby banku 0.2.1')
def _():
    assert len(rows) == 212, len(rows)
    assert len(people) == 128, len(people)
    assert len(pending) == 84, len(pending)
    assert sum(len(p[5]) for p in people) == 640
    st = {}
    for r in rows:
        st[r['status_weryfikacji']] = st.get(r['status_weryfikacji'], 0) + 1
    assert st == {'potwierdzony_zrodlem': 46, 'zgodny_z_regula': 82, 'niepewny': 3, 'indeks': 81}, st
    return str(st)


@test('Rekordy niepewne nie są oceniane automatycznie, ale są w indeksie')
def _():
    unsure = [r for r in rows if r['status_weryfikacji'] in ('niepewny', 'indeks')]
    pids = {p[0] for p in people}
    assert all(r['oceniane'] == 'nie' and r['ID'] not in pids for r in unsure)
    names = {(p['name'], p['s']) for p in pending}
    assert all((r['osoba lub postać'], r['nazwisko / nazwa']) in names for r in unsure)
    return '%d rekordów poza oceną' % len(unsure)


@test('Regularność form względem typu fleksyjnego')
def _():
    bad = []
    for p in people:
        strip = lambda x: x.replace('de La ', '').replace('de ', '')
        s, t, f = strip(p[3]), p[4], [strip(x) for x in p[5]]
        cons = lambda: [s + 'a', s + 'owi', s + 'a', (s[:-1] + 'kiem') if s.endswith('c') else s + 'em', None]
        sil = lambda: [s + A + 'a', s + A + 'owi', s + A + 'a', s + A + 'em', None]
        exp = {'con': cons, 'mutecon': cons, 'ay': cons, 'silent': sil, 'silent_es': sil,
               'y': lambda: [s + A + 'ego', s + A + 'emu', s + A + 'ego', s + 'm', s + 'm'],
               'ie': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'vowel': lambda: [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm'],
               'vowelx': lambda: [s + A + 'go', s + A + 'mu', s + A + 'go', s + A + 'm', s + A + 'm'],
               'fixed': lambda: [s] * 5, 'female': lambda: [s] * 5,
               'particle': lambda: sil() if s.endswith('e') else cons(),
               'a': lambda: [None, None, s[:-1] + 'ę', s[:-1] + 'ą', None]}[t]()
        for i, e in enumerate(exp):
            if e is not None and f[i] != e:
                bad.append('%s %s: %s ≠ %s' % (p[0], ['D', 'C', 'B', 'N', 'Ms'][i], f[i], e))
        if t == 'silent' and A in f[4] and not f[4].endswith(A + 'u'):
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
