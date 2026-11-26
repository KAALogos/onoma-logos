"""Jednorazowa migracja banku 0.2 → 0.2.1 (audyt normatywny 26.11.2026).

Wejście: archiwum/v0.2/ONOMA_LOGOS_nazwiska.csv + archiwum/v0.2/ONOMA_LOGOS_FR_02.html (wymowa, kody).
Wyjście: data/ONOMA_LOGOS_nazwiska.csv w schemacie 0.2.1 (kolumny dodane na końcu, stare zachowane).

Skrypt dokumentuje każdą decyzję audytu; uruchomienie ponowne daje ten sam plik.
Uzasadnienia i źródła: docs/AUDYT_NORMATYWNY.md.
    python -I tools/migracja_v021.py
"""
import csv
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_data import COLUMNS, ROOT, read_html_consts  # noqa: E402

DATE = '26.11.2026'
CASES = ['D', 'C', 'B', 'N', 'Ms']

# --- Poświadczenia form konkretnego nazwiska w źródle: id -> (kody źródeł, które formy) ---
ATTESTED = {
    'diderot': ('RJP', 'D, C, N, Ms'),
    'comte': ('RJP, FN', 'D, C, N, Ms'),
    'fleury': ('RJP', 'D, C, N, Ms'),
    'littre': ('RJP', 'D, C, N, Ms'),
    'merimee': ('RJP, PV, FN', 'D, C, N, Ms'),
    'depardieu': ('RJP, FN', 'D, C, N, Ms'),
    'rabelais': ('RJP, PV, NCK, FN', 'D, C, N, Ms'),
    'lanvieux': ('RJP', 'D, C, N, Ms'),
    'satie': ('SATIE', 'D, C, B, N, Ms'),
    'moliere': ('MOL', 'D, C, N, Ms'),
    'descartes': ('FN, NCK', 'D, C, N, Ms'),
    'chirac': ('PV, FN', 'D, N, Ms'),
    'renoir': ('PV, FN', 'D, N, Ms'),
    'balzac': ('PV', 'D, N, Ms'),
    'eiffel': ('PV', 'D, Ms'),
    'rimbaud': ('PV, FN', 'D, Ms'),
    'monet': ('PV, FN', 'D, N, Ms'),
    'manet': ('FN', 'D'),
    'camus': ('PV, FN', 'D, Ms'),
    'dumas': ('PV, FN', 'D, Ms'),
    'zola': ('PV', 'B, N, Ms'),
    'derrida': ('PV', 'D, N, Ms'),
    'duruy': ('PV', 'D, Ms'),
    'fontaine': ('PV', 'D, N, Ms'),
    'gaulle': ('PV', 'D, N, Ms'),
    'verne': ('PV', 'D, N, Ms'),
    'zidane': ('PV', 'D, N, Ms'),
    'verlaine': ('PV', 'D, N, Ms'),
    'baudelaire': ('PV', 'D, C, N, Ms'),
    'corneille': ('PV, FN', 'D, C, N, Ms'),
    'sartre': ('PV, FN', 'D, N, Ms'),
    'barthes': ('PV', 'D, N, Ms'),
    'sarkozy': ('PV, FN', 'D, C, N, Ms'),
    'valery': ('PV', 'D, C, N, Ms'),
    'hollande': ('NCK', 'D'),
    'proust': ('FN', 'Ms'),
    'villon': ('FN', 'Ms'),
    'voltaire': ('FN', 'Ms'),
    'pascal': ('FN', 'Ms'),
    'hugo': ('PV, FN', 'nieodmienność'),
    'rousseau': ('PV, FN', 'nieodmienność'),
    'cocteau': ('PV, FN', 'nieodmienność'),
    'clemenceau': ('PV', 'nieodmienność'),
    'dubois': ('PV, ROY', 'nieodmienność'),
    'pompidou': ('FN', 'nieodmienność'),
    'bardot': ('PV', 'nieodmienność'),
}

# --- Podstawa reguły dla rekordów bez indywidualnego poświadczenia: typ -> (kody, opis) ---
RULE_BASIS = {
    'con': ('RJP, PV', 'RJP §10.2.1 pkt 2'),
    'mutecon': ('RJP, PV', 'RJP §10.2.1 pkt 2 (zakończenie w piśmie na spółgłoskę)'),
    'silent': ('RJP, PV', 'RJP §10.2.1 pkt 3 z uwagą o N. i Ms.'),
    'silent_es': ('NCK, FN', 'wzorzec Descartes’a (FN, NCK)'),
    'y': ('RJP, PV', 'RJP §10.2.1 pkt 4'),
    'ie': ('RJP, SATIE', 'RJP §10.2.1 pkt 4'),
    'vowel': ('RJP', 'RJP §10.2.1 pkt 5'),
    'vowelx': ('RJP', 'RJP §10.2.1 pkt 5'),
    'ay': ('RJP, PV', 'RJP §10.2.1 pkt 2'),
    'a': ('PV', 'wzorzec Zoli i Derridy (PV)'),
    'fixed': ('PV', 'nieodmienność nazwisk na -o, -au, -ou, -oi (PV)'),
    'female': ('UW', 'nieodmienność nazwisk kobiet niezakończonych na -a (Poradnia UW)'),
    'particle': ('RJP, PV', 'RJP §10.2.1 pkt 1–3; wzorzec de Gaulle’a i de Balzaca (PV)'),
}

# --- Korekty form: id -> (przypadek, stara, nowa, kody, uzasadnienie) ---
CORRECTIONS = {
    'extra_courfeyrac': ('N', 'Courfeyraciem', 'Courfeyrakiem', 'RJP, PV, FN',
                         'Końcowe -c wymawiane [k]: w narzędniku piszemy -kiem, jak Chirac → Chirakiem, '
                         'de Balzac → de Balzakiem (PV), Jacques → Jakiem (FN). Forma -ciem byłaby wymówiona [ć].'),
}

# --- Rekordy wyłączone z automatycznego oceniania (przeniesione do indeksu badawczego) ---
EXCLUDED = {
    'guillaumevillon': 'Średniowieczne miano z cząstką de i nazwą miejscową (Guillaume de Villon). '
                       'Nie ustalono, czy w polszczyźnie odmienia się człon „Villon”, czy tylko imię; '
                       'wykluczone z oceny do czasu rozstrzygnięcia.',
    'montcorbier': 'Średniowieczne miano rodowe z cząstką de (François de Montcorbier); brak źródła odmiany '
                   'i ustalonej wymowy historycznej. Wykluczone z oceny do czasu rozstrzygnięcia.',
    'cotardv': 'Nazwisko z Wielkiego Testamentu (Cotard / Cotart w różnych wydaniach); wymowa historyczna '
               'i odmiana nieustalone. Wykluczone z oceny do czasu rozstrzygnięcia.',
}


def slug(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', text).strip('-')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    base = os.path.join(ROOT, 'archiwum', 'v0.2')
    _, consts = read_html_consts(os.path.join(base, 'ONOMA_LOGOS_FR_02.html'))
    phon = {p[0]: p[8] for p in consts['people']}
    groups = consts['groups']
    set_labels = {p[0]: ' | '.join(groups[g] for g in consts['meta'][p[0]]['groups']) for p in consts['people']}
    pending_iter = iter(consts['pending'])
    types = {p[0]: p[4] for p in consts['people']}
    with open(os.path.join(base, 'ONOMA_LOGOS_nazwiska.csv'), encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f, delimiter=';'))
    out, used = [], set()
    for r in rows[1:]:
        rec = dict(zip(rows[0], r))
        rec['źródło występowania'] = ', '.join(c.strip() for c in rec['źródło występowania'].split(',') if c.strip()) \
            or rec['źródło występowania']
        rid = rec['ID']
        # v0.2 rozdzielała zestawy przecinkiem, choć etykieta „Sztuka, muzyka, film” zawiera przecinki;
        # zestawy odtwarzamy z kodów w HTML (meta.groups / pending.group), nie z tekstu CSV.
        if rid:
            rec['zestawy'] = set_labels[rid]
        else:
            pnd = next(pending_iter)
            assert pnd['s'] == rec['nazwisko / nazwa'], (pnd, rec)
            rec['zestawy'] = groups[pnd['group']]
        if not rid:  # rekord indeksu z v0.2 bez ID — nadaj stabilne ID
            rid = 'idx-' + slug(rec['nazwisko / nazwa'])
            n = 2
            while rid in used:
                rid = 'idx-%s-%d' % (slug(rec['nazwisko / nazwa']), n)
                n += 1
            rec['ID'] = rid
            rec.update({'wymowa': '', 'oceniane': 'nie', 'status_weryfikacji': 'indeks',
                        'podstawa_weryfikacji': '', 'korekta': ''})
        else:
            rec['wymowa'] = phon[rid]
            rec['korekta'] = ''
            if rid in CORRECTIONS:
                case, old, new, codes, why = CORRECTIONS[rid]
                assert rec[case] == old, (rid, rec[case])
                rec[case] = new
                rec['korekta'] = '%s: %s → %s (%s). %s' % (case, old, new, DATE, why)
            if rid in EXCLUDED:
                rec.update({'oceniane': 'nie', 'status_weryfikacji': 'niepewny', 'podstawa_weryfikacji': '',
                            'status': EXCLUDED[rid]})
            elif rid in ATTESTED:
                codes, forms = ATTESTED[rid]
                rec.update({'oceniane': 'tak', 'status_weryfikacji': 'potwierdzony_zrodlem',
                            'podstawa_weryfikacji': codes})
                if forms == 'nieodmienność':
                    rec['status'] = 'Sprawdzono %s: nieodmienność tego nazwiska podana w źródle (%s).' % (DATE, codes)
                elif forms == 'D, C, N, Ms' or forms == 'D, C, B, N, Ms':
                    rec['status'] = 'Sprawdzono %s: paradygmat tego nazwiska podany w źródle (%s).' % (DATE, codes)
                else:
                    rec['status'] = ('Sprawdzono %s: formy %s tego nazwiska podane w źródle (%s); '
                                     'pozostałe z tej samej reguły.' % (DATE, forms, codes))
            else:
                codes, desc = RULE_BASIS[types[rid]]
                if rid in CORRECTIONS:
                    codes = CORRECTIONS[rid][3]
                rec.update({'oceniane': 'tak', 'status_weryfikacji': 'zgodny_z_regula',
                            'podstawa_weryfikacji': codes})
                rec['status'] = ('Sprawdzono %s: formy według reguły (%s); brak osobnego hasła słownikowego '
                                 'dla tego nazwiska.' % (DATE, desc))
            if rec['korekta']:
                rec['status'] += ' Poprawiono: ' + rec['korekta'].split(' (')[0] + '.'
            norm = [c.strip() for c in rec['źródło fleksji'].split(',') if c.strip()]
            for c in [c.strip() for c in rec['podstawa_weryfikacji'].split(',') if c.strip()]:
                if c not in norm:
                    norm.append(c)
            rec['źródło fleksji'] = ', '.join(norm)
        used.add(rec['ID'])
        out.append([rec[c] for c in COLUMNS])
    path = os.path.join(ROOT, 'data', 'ONOMA_LOGOS_nazwiska.csv')
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\n').writerows([COLUMNS] + out)
    stat = {}
    for r in out:
        stat[r[16]] = stat.get(r[16], 0) + 1
    print('Zapisano', path, '| rekordy:', len(out), '|', stat)


if __name__ == '__main__':
    main()
