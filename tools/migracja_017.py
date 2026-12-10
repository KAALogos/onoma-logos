"""Import modułu 0.17.0 (10.12.2026): dzielnice, ulice, obiekty (klucz ob, grupa Nazwy geograficzne).

Uruchomienie: python -I tools/migracja_017.py
Bank GPT: data/import/MIASTO_OBIEKTY_GPT_2026-12-10.csv i ..._reguly_GPT_2026-12-10.csv
(polecenie i wzory na Dysku ONOMA LOGOS/MIASTO_OBIEKTY). Korzysta z funkcji tools/migracja_016.py:
kody źródeł (UŁ → UL, PP pominięte, rekord bez kodu → niepewny), zestawy, reguły.
Korekty:
- nazwy mieszkańców wielką literą — RJP od 1.01.2026 (Krakowianin, Mokotowianin); w 0.16.0 nazwy
  mieszkańców tp i ms błędnie zamieniono na małą literę, fix_case() to cofa,
- lista FIX poniżej.
"""
import csv
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import import_gpt  # noqa: E402
import migracja_016 as m  # noqa: E402

m.DATE = '2026-12-10'
m.ALL['ob'] = 'Wszystkie dzielnice, ulice i obiekty'
m.PROMOTE = set()
FIX = {}  # ID → {kolumna: wartość}
CSV = os.path.join(m.ROOT, 'data', 'ONOMA_LOGOS_nazwiska.csv')

_prepare = m.prepare


def cap(v):
    return v[:1].upper() + v[1:]


LOC = {'Warszawa': 'w Warszawie', 'Kraków': 'w Krakowie', 'Gdańsk': 'w Gdańsku', 'Lublin': 'w Lublinie',
       'Poznań': 'w Poznaniu', 'Wrocław': 'we Wrocławiu', 'Łódź': 'w Łodzi', 'Lwów': 'we Lwowie',
       'Chorzów': 'w Chorzowie', 'Częstochowa': 'w Częstochowie', 'Katowice': 'w Katowicach',
       'Szczecin': 'w Szczecinie', 'Sopot': 'w Sopocie'}
GEN = {'Gdańsk': 'Gdańska', 'Lublin': 'Lublina', 'Poznań': 'Poznania', 'Wrocław': 'Wrocławia', 'Łódź': 'Łodzi'}
KIND = {'Zamek': 'zamek', 'Pałac': 'pałac', 'Park': 'park', 'Ogród': 'park', 'Most': 'most', 'Muzeum': 'muzeum',
        'Stadion': 'stadion', 'Teatr': 'teatr', 'Kopiec': 'kopiec', 'Cmentarz': 'cmentarz', 'Brama': 'brama',
        'Plac': 'plac', 'Aleje': 'aleja', 'Błonia': 'łąki'}


def opis(nazwa, o):
    """Szablony GPT („obiekt w mieście Warszawa”) → zwykła polszczyzna („zamek w Warszawie”)."""
    m_ = __import__('re').match(r'dzielnica lub osiedle (?:miasta )?(\S+)$', o)
    if m_:
        city = m_.group(1)
        return 'część ' + GEN.get(city, city)
    m_ = __import__('re').match(r'(obiekt|ulica lub plac|ulica|miejsce pamięci) w mieście (\S+)$', o)
    if m_:
        kind, city = m_.groups()
        first = nazwa.split()[0]
        if kind in ('obiekt', 'ulica lub plac'):
            kind = KIND.get(first) or ('rynek' if 'Rynek' in nazwa else 'ulica' if kind != 'obiekt' else 'zabytek')
        return kind + ' ' + LOC[city]
    return o


def prepare(name, lang):
    path, rows = _prepare(name, lang)
    for r in rows:
        r['opis'] = opis(r['nazwa'], r['opis'])
        r['mieszkaniec'], r['mieszkanka'] = cap(r['mieszkaniec']), cap(r['mieszkanka'])
        for k, v in FIX.get(r['ID'], {}).items():
            r[k] = v
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    open(path, 'w', encoding='utf-8', newline='').write(out.getvalue())
    return path, rows


def fix_case():
    """Cofa błędną korektę 0.16.0: mieszkańcy miejscowości i miast wielką literą."""
    raw = open(CSV, encoding='utf-8-sig', newline='').read()
    nl = '\r\n' if '\r\n' in raw else '\n'
    rows = list(csv.DictReader(io.StringIO(raw), delimiter=';'))
    n = 0
    for r in rows:
        if r['jezyk'] in ('tp', 'pa', 'ms', 'ge'):
            for k in ('mieszkaniec', 'mieszkanka'):
                if r[k][:1].islower():
                    r[k] = cap(r[k])
                    n += 1
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=';', lineterminator=nl)
    w.writeheader()
    w.writerows(rows)
    open(CSV, 'w', encoding='utf-8-sig', newline='').write(out.getvalue())
    print('Mieszkańcy wielką literą:', n)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    fix_case()
    name = 'MIASTO_OBIEKTY'
    rf, order = m.rules_file(name)
    import_gpt.add_rules(rf, order)
    path, rows = prepare(name, 'ob')
    m.set_groups('ob', rows)
    import_gpt.main('ob', path, rf, {})
    print('Bez kodu źródła → niepewny (%d): %s' % (len(m.DEMOTED), ', '.join(m.DEMOTED)))
