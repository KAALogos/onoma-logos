"""Bank nazwisk anglojęzycznych ONOMA LOGOS (0.3.0, 01.12.2026).

Uruchomienie: python -I tools/migracja_en.py
Usuwa z data/ONOMA_LOGOS_nazwiska.csv wszystkie wiersze z jezyk=en i dopisuje je od nowa
z tabeli poniżej. Rekordów francuskich nie zmienia (poza jednorazowym dodaniem kolumny
`jezyk`, wykonywanym przez tools/build_data.py --dodaj-jezyk).

Formy powstają z reguły typu (funkcje forms_*). Każde odstępstwo jest jawne (FORMS,
VARIANTS). Statusy:
  potwierdzony_zrodlem — co najmniej jedna forma tego nazwiska podana w źródle (ATTESTED);
  zgodny_z_regula      — formy z reguły RJP § 10.2.1 / wzorca z FN, bez osobnego hasła;
  niepewny / indeks    — poza oceną automatyczną, z opisem braku dowodu (INDEX).

Źródła: RJP § 10.2.1 pkt 1–4 (2026); FN = Formy i normy, wyd. II, rozdz. 5 i klucz
(ćwiczenia I–XX; w repozytorium tylko identyfikatory ćwiczeń, bez tekstu podręcznika);
NCKS = NCK, „Odmieniamy nazwiska: pan i pani Smith”; WOL = E. Wolańska, A. Wolański,
Poradnik Językowy 3/2025 (postulat zmiany zapisu; tu jako opis uzusu, nie kodyfikacja);
UW = Poradnia UW, nazwiska żeńskie.
"""
import csv
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, 'data', 'ONOMA_LOGOS_nazwiska.csv')
DATE = '01.12.2026'

TITLES = {
    'en_con': 'Spółgłoska na końcu',
    'en_ay': '-ay, -ey, -oy',
    'en_silent': 'Nieme -e',
    'en_y': '-y po spółgłosce',
    'en_ie': '-ie, -ee, -e wymawiane jak i',
    'en_a': 'Końcowe -a',
    'en_fixed': 'Nieodmienne',
    'en_female': 'Nazwiska kobiet',
}

GROUPS = {  # kod: etykieta (kody muszą istnieć w `groups` w index.html)
    'en_1984': 'Rok 1984', 'en_carol': 'Opowieść wigilijna', 'en_shakespeare': 'Szekspir: dramaty',
    'en_garden': 'Tajemniczy ogród', 'en_anne': 'Ania z Zielonego Wzgórza', 'en_potter': 'Harry Potter',
    'en_hobbit': 'Hobbit i Narnia', 'en_writers': 'Pisarze i poeci', 'en_philo': 'Filozofowie i humaniści',
    'en_uk': 'Politycy brytyjscy', 'en_us': 'Prezydenci i politycy USA', 'en_science': 'Nauka',
    'en_culture': 'Kultura: film i muzyka', 'en_sport': 'Sport', 'en_other': 'Pozostałe',
}


def ms_con(s):
    """Miejscownik nazwiska zakończonego w piśmie na spółgłoskę (RJP pkt 2, oboczności jak w polskich wyrazach)."""
    low = s.lower()
    if low.endswith('tt'):
        return s[:-1] + 'cie'          # Beckett → Becketcie, Watt → Watcie (FN)
    if low.endswith('st'):
        return s[:-2] + 'ście'         # Frost → Froście
    if low.endswith('t'):
        return s[:-1] + 'cie'          # Roosevelt → Roosevelcie
    if low.endswith('d'):
        return s + 'zie'               # Ford → Fordzie
    if low.endswith('r'):
        return s + 'ze'                # Potter → Potterze, Spencer → Spencerze (RJP)
    if low.endswith(('ch', 'sh')) or low[-1] in 'kgl':
        return s + 'u'                 # Churchill → Churchillu, Mill → Millu (FN), Welbeck → Welbecku
    if low[-1] in 'nmpbfvsz':
        return s + 'ie'                # Newton → Newtonie, Dickens → Dickensie
    raise ValueError('brak reguły Ms. dla ' + s)


def forms_con(s):
    ins = s + ('iem' if s.lower()[-1] in 'kg' else 'em')
    return [s + 'a', s + 'owi', s + 'a', ins, ms_con(s)]


def forms_ay(s):           # RJP pkt 2: Macaulay – Macaulaya, Macaulayowi, z Macaulayem, o Macaulayu
    return [s + 'a', s + 'owi', s + 'a', s + 'em', s + 'u']


def ms_silent(s):
    """Nieme -e: Ms. bez e i apostrofu, gdy zmienia się zapis spółgłoski (RJP pkt 3, uwaga); po l — 'u."""
    t = s[:-1]
    last = t[-1].lower()
    if last == 'r':
        return t + 'ze'                # Moore → Moorze (RJP)
    if last == 'c':
        return t[:-1] + 'sie'          # Joyce → Joysie (FN)
    if last in 'nmpsv':
        return t + 'ie'                # Hume → Humie, Greene → Greenie
    if last == 't':
        return t[:-1] + 'cie'          # Capote → Capocie (FN)
    if last == 'd':
        return t + 'zie'               # Wilde → Wildzie
    if last == 'l':
        return s + '’u'                # Doyle → Doyle’u (temat bez zmiany; por. PV: o Corneille’u)
    raise ValueError('brak reguły Ms. dla ' + s)


def forms_silent(s):       # RJP pkt 3: Moore – Moore’a, Moore’owi, (z) Moore’em, (o) Moorze
    return [s + '’a', s + '’owi', s + '’a', s + '’em', ms_silent(s)]


def forms_y(s):            # RJP pkt 4: Fleury’ego, Fleury’emu, (z) Fleurym; FN: Kennedy’ego, Kennedym
    return [s + '’ego', s + '’emu', s + '’ego', s + 'm', s + 'm']


def forms_ie(s):           # RJP pkt 4: Christie – Christiego, Christiemu, (z) Christiem
    return [s + 'go', s + 'mu', s + 'go', s + 'm', s + 'm']


def forms_a(s):
    return [s[:-1] + 'y', s[:-1] + 'ie', s[:-1] + 'ę', s[:-1] + 'ą', s[:-1] + 'ie']


def forms_fixed(s):
    return [s] * 5


GEN = {'en_con': forms_con, 'en_ay': forms_ay, 'en_silent': forms_silent, 'en_y': forms_y,
       'en_ie': forms_ie, 'en_a': forms_a, 'en_fixed': forms_fixed, 'en_female': forms_fixed}

# (id, osoba, nazwisko, rodzaj, typ, zestawy, źródło występowania)
RECORDS = [
    # Rok 1984
    ('en_smith', 'Winston Smith', 'Smith', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_parsons', 'Tom Parsons', 'Parsons', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_syme', 'Syme (Rok 1984)', 'Syme', 'm', 'en_silent', ['en_1984'], 'ORW84'),
    ('en_goldstein', 'Emmanuel Goldstein', 'Goldstein', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_charrington', 'pan Charrington', 'Charrington', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_jones', 'Jones (Rok 1984)', 'Jones', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_aaronson', 'Aaronson (Rok 1984)', 'Aaronson', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_tillotson', 'Tillotson (Rok 1984)', 'Tillotson', 'm', 'en_con', ['en_1984'], 'ORW84'),
    ('en_orwell', 'George Orwell', 'Orwell', 'm', 'en_con', ['en_writers', 'en_1984'], 'ORW84'),
    # Opowieść wigilijna
    ('en_marley', 'Jacob Marley', 'Marley', 'm', 'en_ay', ['en_carol'], 'DICKW'),
    ('en_cratchit', 'Bob Cratchit', 'Cratchit', 'm', 'en_con', ['en_carol'], 'DICKW'),
    ('en_fezziwig', 'pan Fezziwig', 'Fezziwig', 'm', 'en_con', ['en_carol'], 'DICKW'),
    ('en_dickens', 'Charles Dickens', 'Dickens', 'm', 'en_con', ['en_writers', 'en_carol'], 'DICKW'),
    # Szekspir
    ('en_shakespeare', 'William Shakespeare', 'Shakespeare', 'm', 'en_silent', ['en_writers', 'en_shakespeare'], 'SHMAK, SHHAM, SHRJ'),
    # Tajemniczy ogród
    ('en_craven', 'Archibald Craven', 'Craven', 'm', 'en_con', ['en_garden'], 'BURN'),
    ('en_sowerby', 'Dickon Sowerby', 'Sowerby', 'm', 'en_y', ['en_garden'], 'BURN'),
    ('en_weatherstaff', 'Ben Weatherstaff', 'Weatherstaff', 'm', 'en_con', ['en_garden'], 'BURN'),
    ('en_lennox', 'Mary Lennox', 'Lennox', 'f', 'en_female', ['en_garden'], 'BURN'),
    ('en_medlock', 'pani Medlock', 'Medlock', 'f', 'en_female', ['en_garden'], 'BURN'),
    ('en_burnett', 'Frances Hodgson Burnett', 'Burnett', 'f', 'en_female', ['en_writers', 'en_garden'], 'BURN'),
    # Ania z Zielonego Wzgórza
    ('en_shirley_anne', 'Ania Shirley', 'Shirley', 'f', 'en_female', ['en_anne'], 'MONT'),
    ('en_cuthbert_matthew', 'Mateusz Cuthbert', 'Cuthbert', 'm', 'en_con', ['en_anne'], 'MONT'),
    ('en_cuthbert_marilla', 'Maryla Cuthbert', 'Cuthbert', 'f', 'en_female', ['en_anne'], 'MONT'),
    ('en_barry_diana', 'Diana Barry', 'Barry', 'f', 'en_female', ['en_anne'], 'MONT'),
    ('en_montgomery_lm', 'Lucy Maud Montgomery', 'Montgomery', 'f', 'en_female', ['en_writers', 'en_anne'], 'MONT'),
    # Harry Potter
    ('en_potter', 'Harry Potter', 'Potter', 'm', 'en_con', ['en_potter'], 'HP'),
    ('en_weasley', 'Ron Weasley', 'Weasley', 'm', 'en_ay', ['en_potter'], 'HP'),
    ('en_granger', 'Hermiona Granger', 'Granger', 'f', 'en_female', ['en_potter'], 'HP'),
    ('en_malfoy', 'Draco Malfoy', 'Malfoy', 'm', 'en_ay', ['en_potter'], 'HP'),
    ('en_dumbledore', 'Albus Dumbledore', 'Dumbledore', 'm', 'en_silent', ['en_potter'], 'HP'),
    ('en_snape', 'Severus Snape', 'Snape', 'm', 'en_silent', ['en_potter'], 'HP'),
    ('en_hagrid', 'Rubeus Hagrid', 'Hagrid', 'm', 'en_con', ['en_potter'], 'HP'),
    ('en_lupin', 'Remus Lupin', 'Lupin', 'm', 'en_con', ['en_potter'], 'HP'),
    ('en_black', 'Syriusz Black', 'Black', 'm', 'en_con', ['en_potter'], 'HP'),
    ('en_longbottom', 'Neville Longbottom', 'Longbottom', 'm', 'en_con', ['en_potter'], 'HP'),
    ('en_dursley', 'Vernon Dursley', 'Dursley', 'm', 'en_ay', ['en_potter'], 'HP'),
    ('en_filch', 'Argus Filch', 'Filch', 'm', 'en_con', ['en_potter'], 'HP'),
    ('en_riddle', 'Tom Riddle', 'Riddle', 'm', 'en_silent', ['en_potter'], 'HP'),
    ('en_rowling', 'J.K. Rowling', 'Rowling', 'f', 'en_female', ['en_writers', 'en_potter'], 'HP'),
    # Hobbit i Narnia
    ('en_baggins', 'Bilbo Baggins', 'Baggins', 'm', 'en_con', ['en_hobbit'], 'TOLH'),
    ('en_tolkien', 'J.R.R. Tolkien', 'Tolkien', 'm', 'en_con', ['en_writers', 'en_hobbit'], 'TOLH'),
    ('en_lewis', 'C.S. Lewis', 'Lewis', 'm', 'en_con', ['en_writers', 'en_hobbit'], 'LEWN'),
    ('en_pevensie', 'Piotr Pevensie', 'Pevensie', 'm', 'en_ie', ['en_hobbit'], 'LEWN'),
    ('en_tumnus', 'pan Tumnus', 'Tumnus', 'm', 'en_con', ['en_hobbit'], 'LEWN'),
    # Pisarze i poeci
    ('en_joyce', 'James Joyce', 'Joyce', 'm', 'en_silent', ['en_writers'], 'FN'),
    ('en_beckett', 'Samuel Beckett', 'Beckett', 'm', 'en_con', ['en_writers'], 'FN'),
    ('en_wilde', 'Oscar Wilde', 'Wilde', 'm', 'en_silent', ['en_writers'], ''),
    ('en_shelley_percy', 'Percy Bysshe Shelley', 'Shelley', 'm', 'en_ay', ['en_writers'], ''),
    ('en_shelley_mary', 'Mary Shelley', 'Shelley', 'f', 'en_female', ['en_writers'], ''),
    ('en_byron', 'George Byron', 'Byron', 'm', 'en_con', ['en_writers'], ''),
    ('en_kipling', 'Rudyard Kipling', 'Kipling', 'm', 'en_con', ['en_writers'], ''),
    ('en_woolf', 'Virginia Woolf', 'Woolf', 'f', 'en_female', ['en_writers'], ''),
    ('en_austen', 'Jane Austen', 'Austen', 'f', 'en_female', ['en_writers'], ''),
    ('en_defoe', 'Daniel Defoe', 'Defoe', 'm', 'en_fixed', ['en_writers'], 'FN'),
    ('en_swift', 'Jonathan Swift', 'Swift', 'm', 'en_con', ['en_writers'], ''),
    ('en_milton', 'John Milton', 'Milton', 'm', 'en_con', ['en_writers'], ''),
    ('en_chaucer', 'Geoffrey Chaucer', 'Chaucer', 'm', 'en_con', ['en_writers'], ''),
    ('en_twain', 'Mark Twain', 'Twain', 'm', 'en_con', ['en_writers'], ''),
    ('en_london', 'Jack London', 'London', 'm', 'en_con', ['en_writers'], ''),
    ('en_steinbeck', 'John Steinbeck', 'Steinbeck', 'm', 'en_con', ['en_writers'], ''),
    ('en_faulkner', 'William Faulkner', 'Faulkner', 'm', 'en_con', ['en_writers'], ''),
    ('en_salinger', 'J.D. Salinger', 'Salinger', 'm', 'en_con', ['en_writers'], ''),
    ('en_golding', 'William Golding', 'Golding', 'm', 'en_con', ['en_writers'], ''),
    ('en_huxley', 'Aldous Huxley', 'Huxley', 'm', 'en_ay', ['en_writers'], ''),
    ('en_conrad', 'Joseph Conrad', 'Conrad', 'm', 'en_con', ['en_writers'], 'FN'),
    ('en_stevenson', 'Robert Louis Stevenson', 'Stevenson', 'm', 'en_con', ['en_writers'], ''),
    ('en_carroll', 'Lewis Carroll', 'Carroll', 'm', 'en_con', ['en_writers'], ''),
    ('en_wells', 'H.G. Wells', 'Wells', 'm', 'en_con', ['en_writers'], ''),
    ('en_christie_agatha', 'Agatha Christie', 'Christie', 'f', 'en_female', ['en_writers'], ''),
    ('en_doyle', 'Arthur Conan Doyle', 'Doyle', 'm', 'en_silent', ['en_writers'], ''),
    ('en_eliot', 'T.S. Eliot', 'Eliot', 'm', 'en_con', ['en_writers'], ''),
    ('en_yeats', 'William Butler Yeats', 'Yeats', 'm', 'en_con', ['en_writers'], 'FN'),
    ('en_thackeray', 'William Thackeray', 'Thackeray', 'm', 'en_ay', ['en_writers'], 'FN'),
    ('en_galsworthy', 'John Galsworthy', 'Galsworthy', 'm', 'en_y', ['en_writers'], ''),
    ('en_scott', 'Walter Scott', 'Scott', 'm', 'en_con', ['en_writers'], ''),
    ('en_keats', 'John Keats', 'Keats', 'm', 'en_con', ['en_writers'], ''),
    ('en_burns', 'Robert Burns', 'Burns', 'm', 'en_con', ['en_writers'], ''),
    ('en_fitzgerald', 'F. Scott Fitzgerald', 'Fitzgerald', 'm', 'en_con', ['en_writers'], ''),
    ('en_melville', 'Herman Melville', 'Melville', 'm', 'en_silent', ['en_writers'], ''),
    ('en_whitman', 'Walt Whitman', 'Whitman', 'm', 'en_con', ['en_writers'], ''),
    ('en_frost', 'Robert Frost', 'Frost', 'm', 'en_con', ['en_writers'], ''),
    ('en_hemingway', 'Ernest Hemingway', 'Hemingway', 'm', 'en_ay', ['en_writers'], 'FN'),
    ('en_capote', 'Truman Capote', 'Capote', 'm', 'en_silent', ['en_writers'], 'FN'),
    ('en_hardy', 'Thomas Hardy', 'Hardy', 'm', 'en_y', ['en_writers'], ''),
    ('en_dickinson', 'Emily Dickinson', 'Dickinson', 'f', 'en_female', ['en_writers'], ''),
    ('en_bronte', 'Charlotte Brontë', 'Brontë', 'f', 'en_female', ['en_writers'], ''),
    ('en_greene', 'Graham Greene', 'Greene', 'm', 'en_silent', ['en_writers'], ''),
    ('en_tennyson', 'Alfred Tennyson', 'Tennyson', 'm', 'en_con', ['en_writers'], ''),
    # Filozofowie i humaniści
    ('en_hume', 'David Hume', 'Hume', 'm', 'en_silent', ['en_philo'], 'FN'),
    ('en_berkeley', 'George Berkeley', 'Berkeley', 'm', 'en_ay', ['en_philo'], 'FN'),
    ('en_mill', 'John Stuart Mill', 'Mill', 'm', 'en_con', ['en_philo'], 'FN'),
    ('en_hobbes', 'Thomas Hobbes', 'Hobbes', 'm', 'en_con', ['en_philo'], ''),
    ('en_russell', 'Bertrand Russell', 'Russell', 'm', 'en_con', ['en_philo'], ''),
    ('en_bacon', 'Francis Bacon', 'Bacon', 'm', 'en_con', ['en_philo'], ''),
    ('en_moore', 'George Edward Moore', 'Moore', 'm', 'en_silent', ['en_philo'], 'FN'),
    ('en_spencer', 'Herbert Spencer', 'Spencer', 'm', 'en_con', ['en_philo'], ''),
    ('en_macaulay', 'Thomas Macaulay', 'Macaulay', 'm', 'en_ay', ['en_philo'], ''),
    ('en_berlin', 'Isaiah Berlin', 'Berlin', 'm', 'en_con', ['en_philo'], 'FN'),
    ('en_quine', 'Willard Van Orman Quine', 'Quine', 'm', 'en_silent', ['en_philo'], 'FN'),
    ('en_rorty', 'Richard Rorty', 'Rorty', 'm', 'en_y', ['en_philo'], 'FN'),
    ('en_james_william', 'William James', 'James', 'm', 'en_con', ['en_philo'], ''),
    ('en_dewey', 'John Dewey', 'Dewey', 'm', 'en_ay', ['en_philo'], ''),
    ('en_whitehead', 'Alfred North Whitehead', 'Whitehead', 'm', 'en_con', ['en_philo'], ''),
    ('en_smith_adam', 'Adam Smith', 'Smith', 'm', 'en_con', ['en_philo'], ''),
    # Politycy brytyjscy
    ('en_churchill', 'Winston Churchill', 'Churchill', 'm', 'en_con', ['en_uk'], ''),
    ('en_thatcher', 'Margaret Thatcher', 'Thatcher', 'f', 'en_female', ['en_uk'], ''),
    ('en_blair', 'Tony Blair', 'Blair', 'm', 'en_con', ['en_uk'], ''),
    ('en_johnson_boris', 'Boris Johnson', 'Johnson', 'm', 'en_con', ['en_uk'], ''),
    ('en_chamberlain', 'Neville Chamberlain', 'Chamberlain', 'm', 'en_con', ['en_uk'], ''),
    ('en_cromwell', 'Oliver Cromwell', 'Cromwell', 'm', 'en_con', ['en_uk'], ''),
    ('en_gladstone', 'William Gladstone', 'Gladstone', 'm', 'en_silent', ['en_uk'], ''),
    ('en_eden', 'Anthony Eden', 'Eden', 'm', 'en_con', ['en_uk'], ''),
    ('en_major', 'John Major', 'Major', 'm', 'en_con', ['en_uk'], ''),
    ('en_cameron', 'David Cameron', 'Cameron', 'm', 'en_con', ['en_uk'], ''),
    ('en_wilson', 'Harold Wilson', 'Wilson', 'm', 'en_con', ['en_uk'], ''),
    ('en_pitt', 'William Pitt', 'Pitt', 'm', 'en_con', ['en_uk'], ''),
    ('en_montgomery_bernard', 'Bernard Montgomery', 'Montgomery', 'm', 'en_y', ['en_uk'], ''),
    # Prezydenci i politycy USA
    ('en_washington', 'George Washington', 'Washington', 'm', 'en_con', ['en_us'], ''),
    ('en_lincoln', 'Abraham Lincoln', 'Lincoln', 'm', 'en_con', ['en_us'], ''),
    ('en_roosevelt', 'Franklin Delano Roosevelt', 'Roosevelt', 'm', 'en_con', ['en_us'], ''),
    ('en_kennedy', 'John F. Kennedy', 'Kennedy', 'm', 'en_y', ['en_us'], 'FN'),
    ('en_nixon', 'Richard Nixon', 'Nixon', 'm', 'en_con', ['en_us'], ''),
    ('en_reagan', 'Ronald Reagan', 'Reagan', 'm', 'en_con', ['en_us'], ''),
    ('en_bush', 'George Bush', 'Bush', 'm', 'en_con', ['en_us'], ''),
    ('en_clinton', 'Bill Clinton', 'Clinton', 'm', 'en_con', ['en_us'], ''),
    ('en_obama', 'Barack Obama', 'Obama', 'm', 'en_a', ['en_us'], ''),
    ('en_trump', 'Donald Trump', 'Trump', 'm', 'en_con', ['en_us'], ''),
    ('en_biden', 'Joe Biden', 'Biden', 'm', 'en_con', ['en_us'], ''),
    ('en_carter', 'Jimmy Carter', 'Carter', 'm', 'en_con', ['en_us'], 'FN'),
    ('en_truman', 'Harry Truman', 'Truman', 'm', 'en_con', ['en_us'], ''),
    ('en_eisenhower', 'Dwight Eisenhower', 'Eisenhower', 'm', 'en_con', ['en_us'], ''),
    ('en_jefferson', 'Thomas Jefferson', 'Jefferson', 'm', 'en_con', ['en_us'], ''),
    ('en_madison', 'James Madison', 'Madison', 'm', 'en_con', ['en_us'], ''),
    ('en_adams', 'John Adams', 'Adams', 'm', 'en_con', ['en_us'], ''),
    ('en_jackson_andrew', 'Andrew Jackson', 'Jackson', 'm', 'en_con', ['en_us'], ''),
    ('en_grant_ulysses', 'Ulysses Grant', 'Grant', 'm', 'en_con', ['en_us'], ''),
    ('en_ford_gerald', 'Gerald Ford', 'Ford', 'm', 'en_con', ['en_us'], ''),
    ('en_hoover', 'Herbert Hoover', 'Hoover', 'm', 'en_con', ['en_us'], ''),
    ('en_dole', 'Bob Dole', 'Dole', 'm', 'en_silent', ['en_us'], 'FN'),
    ('en_bradley', 'Omar Bradley', 'Bradley', 'm', 'en_ay', ['en_us'], ''),
    # Nauka
    ('en_newton', 'Isaac Newton', 'Newton', 'm', 'en_con', ['en_science'], ''),
    ('en_darwin', 'Charles Darwin', 'Darwin', 'm', 'en_con', ['en_science'], ''),
    ('en_hawking', 'Stephen Hawking', 'Hawking', 'm', 'en_con', ['en_science'], ''),
    ('en_faraday', 'Michael Faraday', 'Faraday', 'm', 'en_ay', ['en_science'], ''),
    ('en_maxwell', 'James Clerk Maxwell', 'Maxwell', 'm', 'en_con', ['en_science'], ''),
    ('en_watt', 'James Watt', 'Watt', 'm', 'en_con', ['en_science'], 'FN'),
    ('en_turing', 'Alan Turing', 'Turing', 'm', 'en_con', ['en_science'], ''),
    ('en_fleming', 'Alexander Fleming', 'Fleming', 'm', 'en_con', ['en_science'], ''),
    ('en_dalton', 'John Dalton', 'Dalton', 'm', 'en_con', ['en_science'], ''),
    ('en_kelvin', 'William Thomson, lord Kelvin', 'Kelvin', 'm', 'en_con', ['en_science'], ''),
    ('en_hubble', 'Edwin Hubble', 'Hubble', 'm', 'en_silent', ['en_science'], ''),
    ('en_crick', 'Francis Crick', 'Crick', 'm', 'en_con', ['en_science'], ''),
    ('en_edison', 'Thomas Edison', 'Edison', 'm', 'en_con', ['en_science'], ''),
    ('en_franklin', 'Benjamin Franklin', 'Franklin', 'm', 'en_con', ['en_science', 'en_us'], ''),
    ('en_boyle', 'Robert Boyle', 'Boyle', 'm', 'en_silent', ['en_science'], ''),
    ('en_halley', 'Edmond Halley', 'Halley', 'm', 'en_ay', ['en_science'], ''),
    ('en_bell', 'Alexander Graham Bell', 'Bell', 'm', 'en_con', ['en_science'], ''),
    ('en_rutherford', 'Ernest Rutherford', 'Rutherford', 'm', 'en_con', ['en_science'], ''),
    # Kultura
    ('en_presley', 'Elvis Presley', 'Presley', 'm', 'en_ay', ['en_culture'], ''),
    ('en_jackson_michael', 'Michael Jackson', 'Jackson', 'm', 'en_con', ['en_culture'], ''),
    ('en_bowie', 'David Bowie', 'Bowie', 'm', 'en_ie', ['en_culture'], ''),
    ('en_mccartney', 'Paul McCartney', 'McCartney', 'm', 'en_ay', ['en_culture'], 'FN'),
    ('en_lennon', 'John Lennon', 'Lennon', 'm', 'en_con', ['en_culture'], ''),
    ('en_cruise', 'Tom Cruise', 'Cruise', 'm', 'en_silent', ['en_culture'], 'FN'),
    ('en_chaplin', 'Charlie Chaplin', 'Chaplin', 'm', 'en_con', ['en_culture'], 'FN'),
    ('en_disney', 'Walt Disney', 'Disney', 'm', 'en_ay', ['en_culture'], 'FN'),
    ('en_hitchcock', 'Alfred Hitchcock', 'Hitchcock', 'm', 'en_con', ['en_culture'], ''),
    ('en_kubrick', 'Stanley Kubrick', 'Kubrick', 'm', 'en_con', ['en_culture'], ''),
    ('en_hendrix', 'Jimi Hendrix', 'Hendrix', 'm', 'en_con', ['en_culture'], 'FN'),
    ('en_dylan', 'Bob Dylan', 'Dylan', 'm', 'en_con', ['en_culture'], ''),
    ('en_jagger', 'Mick Jagger', 'Jagger', 'm', 'en_con', ['en_culture'], ''),
    ('en_bogart', 'Humphrey Bogart', 'Bogart', 'm', 'en_con', ['en_culture'], ''),
    ('en_grant_cary', 'Cary Grant', 'Grant', 'm', 'en_con', ['en_culture'], ''),
    ('en_kelly', 'Gene Kelly', 'Kelly', 'm', 'en_y', ['en_culture'], 'FN'),
    ('en_swayze', 'Patrick Swayze', 'Swayze', 'm', 'en_ie', ['en_culture'], 'FN'),
    ('en_laurie', 'Hugh Laurie', 'Laurie', 'm', 'en_ie', ['en_culture'], 'FN'),
    ('en_clooney', 'George Clooney', 'Clooney', 'm', 'en_ay', ['en_culture'], ''),
    ('en_hanks', 'Tom Hanks', 'Hanks', 'm', 'en_con', ['en_culture'], ''),
    ('en_eastwood', 'Clint Eastwood', 'Eastwood', 'm', 'en_con', ['en_culture'], ''),
    ('en_holmes', 'Sherlock Holmes', 'Holmes', 'm', 'en_con', ['en_culture'], ''),
    ('en_watson', 'doktor Watson', 'Watson', 'm', 'en_con', ['en_culture'], ''),
    ('en_bond', 'James Bond', 'Bond', 'm', 'en_con', ['en_culture'], ''),
    ('en_gable', 'Clark Gable', 'Gable', 'm', 'en_silent', ['en_culture'], 'FN'),
    ('en_charles_ray', 'Ray Charles', 'Charles', 'm', 'en_con', ['en_culture'], 'FN'),
    ('en_cole', 'Nat King Cole', 'Cole', 'm', 'en_silent', ['en_culture'], ''),
    ('en_wilder', 'Billy Wilder', 'Wilder', 'm', 'en_con', ['en_culture'], 'FN'),
    ('en_monroe_marilyn', 'Marilyn Monroe', 'Monroe', 'f', 'en_female', ['en_culture'], ''),
    ('en_hepburn', 'Audrey Hepburn', 'Hepburn', 'f', 'en_female', ['en_culture'], ''),
    ('en_streep', 'Meryl Streep', 'Streep', 'f', 'en_female', ['en_culture'], ''),
    ('en_winfrey', 'Oprah Winfrey', 'Winfrey', 'f', 'en_female', ['en_culture'], 'FN'),
    ('en_swinton', 'Tilda Swinton', 'Swinton', 'f', 'en_female', ['en_culture'], 'FN'),
    ('en_grey', 'Jennifer Grey', 'Grey', 'f', 'en_female', ['en_culture'], 'FN'),
    # Sport
    ('en_rooney', 'Wayne Rooney', 'Rooney', 'm', 'en_ay', ['en_sport'], 'FN'),
    ('en_welbeck', 'Danny Welbeck', 'Welbeck', 'm', 'en_con', ['en_sport'], 'FN'),
    ('en_bale', 'Gareth Bale', 'Bale', 'm', 'en_silent', ['en_sport'], 'FN'),
    ('en_beckham', 'David Beckham', 'Beckham', 'm', 'en_con', ['en_sport'], ''),
    ('en_jordan', 'Michael Jordan', 'Jordan', 'm', 'en_con', ['en_sport'], ''),
    ('en_murray', 'Andy Murray', 'Murray', 'm', 'en_ay', ['en_sport'], ''),
    ('en_woods', 'Tiger Woods', 'Woods', 'm', 'en_con', ['en_sport'], ''),
    ('en_bolt', 'Usain Bolt', 'Bolt', 'm', 'en_con', ['en_sport'], ''),
    ('en_kane', 'Harry Kane', 'Kane', 'm', 'en_silent', ['en_sport'], ''),
    ('en_owen', 'Michael Owen', 'Owen', 'm', 'en_con', ['en_sport'], ''),
    ('en_gerrard', 'Steven Gerrard', 'Gerrard', 'm', 'en_con', ['en_sport'], ''),
    ('en_christie_linford', 'Linford Christie', 'Christie', 'm', 'en_ie', ['en_sport'], ''),
    ('en_hamilton', 'Lewis Hamilton', 'Hamilton', 'm', 'en_con', ['en_sport'], ''),
    # Pozostałe (z ćwiczeń FN)
    ('en_little', 'Harry Little (detektyw z ćwiczenia)', 'Little', 'm', 'en_silent', ['en_other'], 'FN'),
    ('en_lesney', 'Benny Lesney', 'Lesney', 'm', 'en_ay', ['en_other'], 'FN'),
    ('en_boley', 'George Boley', 'Boley', 'm', 'en_ay', ['en_other'], 'FN'),
    ('en_cone', 'Cone (zawodnik z ćwiczenia)', 'Cone', 'm', 'en_silent', ['en_other'], 'FN'),
    ('en_white', 'Lynn White', 'White', 'm', 'en_silent', ['en_other'], 'FN'),
    ('en_boyes', 'Philip Boyes', 'Boyes', 'm', 'en_con', ['en_other'], 'FN'),
    ('en_james_jesse', 'Jesse James', 'James', 'm', 'en_con', ['en_other'], 'FN'),
    ('en_ford_robert', 'Robert Ford', 'Ford', 'm', 'en_con', ['en_other'], 'FN'),
    ('en_donahue', 'Gary Pete Donahue', 'Donahue', 'm', 'en_fixed', ['en_other'], 'FN'),
]

# Formy potwierdzone w źródle: id → (kody źródeł, opis potwierdzonych form)
ATTESTED = {
    'en_smith': ('NCKS', 'D., Ms. (o Smicie / o Smisie)'),
    'en_smith_adam': ('NCKS', 'D., Ms. (o Smicie / o Smisie)'),
    'en_potter': ('FN', 'D. (ćw. II)'),
    'en_joyce': ('FN', 'Ms. (ćw. I, VI, XVIII)'),
    'en_beckett': ('FN', 'Ms. (ćw. I, VIII)'),
    'en_watt': ('FN', 'Ms. (ćw. I)'),
    'en_little': ('FN', 'D., C. (ćw. I)'),
    'en_gable': ('FN', 'D. (ćw. I)'),
    'en_kennedy': ('FN', 'D., N. (ćw. I, VI, X)'),
    'en_carter': ('FN', 'D. lm. (ćw. I)'),
    'en_charles_ray': ('FN', 'D. (ćw. II)'),
    'en_chaplin': ('FN', 'N. (ćw. II)'),
    'en_james_jesse': ('FN', 'D. (ćw. II, X)'),
    'en_ford_robert': ('FN', 'D. (ćw. II)'),
    'en_swayze': ('FN', 'N. (ćw. II)'),
    'en_capote': ('FN', 'D., Ms. (ćw. III)'),
    'en_rooney': ('FN', 'D. (ćw. IV)'),
    'en_welbeck': ('FN', 'D. (ćw. IV)'),
    'en_bale': ('FN', 'D. (ćw. IV)'),
    'en_cruise': ('FN', 'C. (ćw. IV)'),
    'en_laurie': ('FN', 'C. (ćw. IV)'),
    'en_winfrey': ('FN', 'C. bez odmiany (ćw. IV)'),
    'en_swinton': ('FN', 'C. bez odmiany (ćw. IV)'),
    'en_grey': ('FN', 'D. bez odmiany (ćw. II)'),
    'en_berlin': ('FN', 'D. (ćw. IV)'),
    'en_quine': ('FN', 'D. (ćw. IV)'),
    'en_rorty': ('FN', 'D. (ćw. IV)'),
    'en_yeats': ('FN', 'D. (ćw. IV)'),
    'en_hume': ('FN', 'D. (ćw. VI)'),
    'en_moore': ('RJP, FN', 'D., C., N., Ms. (RJP pkt 3); D. (FN ćw. VI)'),
    'en_berkeley': ('FN', 'N. (ćw. VI)'),
    'en_mill': ('FN', 'Ms. (ćw. VI)'),
    'en_disney': ('FN', 'D. (ćw. VI)'),
    'en_white': ('FN', 'D. (ćw. VI, X)'),
    'en_cone': ('FN', 'C. (ćw. VI)'),
    'en_lesney': ('FN', 'D. (ćw. VIII)'),
    'en_boley': ('FN', 'D. (ćw. VIII)'),
    'en_defoe': ('FN', 'D. bez odmiany (ćw. VIII)'),
    'en_kelly': ('FN', 'D. (ćw. VIII)'),
    'en_mccartney': ('FN', 'Ms. (ćw. VIII)'),
    'en_hendrix': ('FN', 'Ms. (ćw. VIII: o Hendriksie / o Hendrixie)'),
    'en_dole': ('FN', 'D. (ćw. VIII)'),
    'en_donahue': ('FN', 'N. bez odmiany (ćw. VIII)'),
    'en_boyes': ('FN', 'D. (ćw. X)'),
    'en_wilder': ('FN', 'D. (ćw. X)'),
    'en_greene': ('FN', 'N. (ćw. X — nazwisko Greene, inna osoba)'),
    'en_cole': ('FN', 'N. (ćw. X — nazwisko Cole, inna osoba)'),
    'en_conrad': ('FN', 'N. (ćw. X)'),
    'en_hemingway': ('FN', 'D. (ćw. XVIII)'),
    'en_thackeray': ('FN', 'D. (ćw. XX)'),
    'en_spencer': ('RJP', 'D., C., N., Ms. (pkt 2)'),
    'en_macaulay': ('RJP', 'D., C., N., Ms. (pkt 2)'),
    'en_christie_linford': ('RJP', 'D., C., N., Ms. (pkt 4, wzór Christie)'),
    'en_shakespeare': ('RJP', 'pisownia oryginalna i spolszczona Szekspir (pkt 1)'),
    'en_washington': ('RJP', 'pisownia oryginalna i spolszczona Waszyngton (pkt 1)'),
    'en_galsworthy': ('WOL', 'opis uzusu: wymowa i zapis typu Kennedy’ego'),
    'en_clooney': ('WOL', 'opis uzusu: odmiana rzeczownikowa jak Disney'),
    'en_shelley_percy': ('WOL', 'opis uzusu: odmiana rzeczownikowa jak Disney'),
    'en_montgomery_bernard': ('WOL', 'opis uzusu: Montgomery’ego, Montgomerym'),
}

# Źródło potwierdza tylko pisownię albo liczbę mnogą, nie formę przypadka w lp. → status zgodny_z_regula
NO_CASE_FORM = {'en_shakespeare', 'en_washington', 'en_carter'}

# Warianty poprawne przyjmowane obok formy wzorcowej (pełne paradygmaty)
VARIANTS = {
    'en_smith': ['Smitha', 'Smithowi', 'Smitha', 'Smithem', 'Smisie'],
    'en_smith_adam': ['Smitha', 'Smithowi', 'Smitha', 'Smithem', 'Smisie'],
    'en_hendrix': ['Hendrixa', 'Hendrixowi', 'Hendrixa', 'Hendrixem', 'Hendriksie'],
    'en_shakespeare': ['Szekspira', 'Szekspirowi', 'Szekspira', 'Szekspirem', 'Szekspirze'],
    'en_washington': ['Waszyngtona', 'Waszyngtonowi', 'Waszyngtona', 'Waszyngtonem', 'Waszyngtonie'],
}

# Formy wpisane ręcznie zamiast reguły
FORMS = {
    'en_smith': ['Smitha', 'Smithowi', 'Smitha', 'Smithem', 'Smicie'],          # NCK: [smit] → o Smicie
    'en_smith_adam': ['Smitha', 'Smithowi', 'Smitha', 'Smithem', 'Smicie'],
    'en_hendrix': ['Hendrixa', 'Hendrixowi', 'Hendrixa', 'Hendrixem', 'Hendrixie'],  # FN: Hendriksie/Hendrixie
}

NOTES = {
    'en_goldstein': 'Nazwisko pochodzenia niemiecko-żydowskiego w powieści angielskiej; odmiana jak w typie spółgłoskowym.',
    'en_conrad': 'Pseudonim pisarza pochodzenia polskiego (Józef Teodor Konrad Korzeniowski).',
    'en_bolt': 'Sportowiec jamajski; nazwisko anglojęzyczne.',
    'en_obama': 'Nazwisko pochodzenia kenijskiego; odmiana jak polskie rzeczowniki na -a.',
    'en_wilder': 'Reżyser urodzony w Galicji, tworzący w USA; nazwisko w postaci anglojęzycznej.',
    'en_tumnus': 'Imię fauna (postać literacka), traktowane jak nazwa osobowa.',
    'en_bradley': 'FN potwierdza odmianę rzeczownikową imienia Bradley (Bradleya, ćw. X); WOL opisuje uzus przymiotnikowy dla części nazwisk na -ey wymawianych jak i.',
    'en_hendrix': 'FN dopuszcza o Hendriksie i o Hendrixie.',
    'en_smith': 'NCK: o Smicie przy wymowie [smit], o Smisie przy wymowie [smis]; w jednym tekście jedna forma.',
    'en_smith_adam': 'NCK: o Smicie przy wymowie [smit], o Smisie przy wymowie [smis].',
}

# Poza oceną automatyczną: (id, osoba, nazwisko, rodzaj, zestaw, źródło występowania, status, powód)
INDEX = [
    ('en_obrien', 'O’Brien (Rok 1984)', 'O’Brien', 'nazwa postaci', 'en_1984', 'ORW84', 'niepewny',
     'Apostrof jest częścią nazwiska (O’Briena, o O’Brienie); zadania o apostrofie końcówki dałyby błędne rozstrzygnięcie.'),
    ('en_ampleforth', 'Ampleforth (Rok 1984)', 'Ampleforth', 'nazwa postaci', 'en_1984', 'ORW84', 'niepewny',
     'Zakończenie -th: miejscownik zależy od wymowy (por. NCK: o Smicie / o Smisie); brak źródła dla tego nazwiska.'),
    ('en_scrooge', 'Ebenezer Scrooge', 'Scrooge', 'nazwa postaci', 'en_carol', 'DICKW', 'niepewny',
     'Nieme -e po [dż]: brak źródła dla N. i Ms.'),
    ('en_macbeth', 'Makbet (Macbeth)', 'Macbeth', 'nazwa postaci', 'en_shakespeare', 'SHMAK', 'indeks',
     'Postać tytułowa; w przekładach polskich forma spolszczona Makbet (Makbeta, o Makbecie).'),
    ('en_macduff', 'Makduf (Macduff)', 'Macduff', 'nazwa postaci', 'en_shakespeare', 'SHMAK', 'indeks',
     'Postać szkocka; zapis w przekładach do sprawdzenia w tekście lektury.'),
    ('en_banquo', 'Banko (Banquo)', 'Banquo', 'nazwa postaci', 'en_shakespeare', 'SHMAK', 'indeks',
     'Imię postaci; w przekładach spolszczone.'),
    ('en_rosencrantz', 'Rosencrantz', 'Rosencrantz', 'nazwa postaci', 'en_shakespeare', 'SHHAM', 'indeks',
     'Nazwisko duńsko-niemieckie w dramacie angielskim; nie typ angielski.'),
    ('en_guildenstern', 'Guildenstern', 'Guildenstern', 'nazwa postaci', 'en_shakespeare', 'SHHAM', 'indeks',
     'Nazwisko duńsko-niemieckie w dramacie angielskim; nie typ angielski.'),
    ('en_capulet', 'Kapuleci (Capulet)', 'Capulet', 'nazwa postaci', 'en_shakespeare', 'SHRJ', 'indeks',
     'Ród włoski (Capuleti); w przekładach Kapuleci.'),
    ('en_montague', 'Montekowie (Montague)', 'Montague', 'nazwa postaci', 'en_shakespeare', 'SHRJ', 'indeks',
     'Ród włoski (Montecchi); w przekładach Montekowie.'),
    ('en_polonius', 'Poloniusz (Polonius)', 'Polonius', 'nazwa postaci', 'en_shakespeare', 'SHHAM', 'indeks',
     'Imię łacińskie, w przekładach spolszczone.'),
    ('en_blythe', 'Gilbert Blythe', 'Blythe', 'nazwisko', 'en_anne', 'MONT', 'niepewny',
     'Nieme -e po -th: brak źródła dla N. i Ms.'),
    ('en_lynde', 'Rachel Lynde', 'Lynde', 'nazwisko', 'en_anne', 'MONT', 'indeks',
     'W polskich przekładach nazwisko zmienione (pani Linde); do sprawdzenia w wydaniu szkolnym.'),
    ('en_voldemort', 'Lord Voldemort', 'Voldemort', 'nazwa postaci', 'en_potter', 'HP', 'niepewny',
     'Pseudonim o wymowie niepewnej (z niemym t lub bez); od niej zależy miejscownik.'),
    ('en_kirke', 'Digory Kirke', 'Kirke', 'nazwisko', 'en_hobbit', 'LEWN', 'niepewny',
     'Nieme -e po k: brak źródła dla N. (Kirke’em / Kirke’iem) i Ms.'),
    ('en_locke', 'John Locke', 'Locke', 'nazwisko', 'en_philo', 'FN', 'niepewny',
     'FN potwierdza D. Locke’a (ćw. VI); dla N. i Ms. po -ke brak źródła.'),
    ('en_blake', 'William Blake', 'Blake', 'nazwisko', 'en_writers', 'FN', 'niepewny',
     'FN potwierdza D. Blake’a (ćw. VIII); dla N. i Ms. po -ke brak źródła.'),
    ('en_hooke', 'Robert Hooke', 'Hooke', 'nazwisko', 'en_science', '', 'niepewny',
     'Nieme -e po k: brak źródła dla N. i Ms.'),
    ('en_poe', 'Edgar Allan Poe', 'Poe', 'nazwisko', 'en_writers', 'FN', 'niepewny',
     'FN podaje D. Poego albo Poe (ćw. XVIII); paradygmat i status wariantów do rozstrzygnięcia.'),
    ('en_marlowe', 'Christopher Marlowe', 'Marlowe', 'nazwisko', 'en_writers', 'FN', 'niepewny',
     'FN: D. Marlowe’a, Ms. o Marlowe (ćw. III — zakończenie wymawiane [ou], Ms. = M.); typ nieopisany w RJP.'),
    ('en_monroe_andrew', 'Andrew Monroe', 'Monroe', 'nazwisko', 'en_other', 'FN', 'niepewny',
     'FN dopuszcza D. Monroe’a i Monroego (ćw. I); dwa wzorce odmiany.'),
    ('en_shaw', 'George Bernard Shaw', 'Shaw', 'nazwisko', 'en_writers', 'FN', 'niepewny',
     'FN: D. Shawa albo Shaw (ćw. IV); Ms. przy zakończeniu wymawianym jak samogłoska niepewny.'),
    ('en_coleridge', 'Samuel Taylor Coleridge', 'Coleridge', 'nazwisko', 'en_writers', '', 'niepewny',
     'Nieme -e po [dż]: brak źródła dla N. i Ms.'),
    ('en_wordsworth', 'William Wordsworth', 'Wordsworth', 'nazwisko', 'en_writers', '', 'niepewny',
     'Zakończenie -th: miejscownik zależy od wymowy; brak źródła.'),
    ('en_lawrence', 'D.H. Lawrence', 'Lawrence', 'nazwisko', 'en_writers', '', 'niepewny',
     'Nieme -e po -nc: Ms. (o Lawrensie?) bez źródła.'),
    ('en_bentham', 'Jeremy Bentham', 'Bentham', 'nazwisko', 'en_philo', '', 'niepewny',
     'Zakończenie -tham (wymowa [tam] lub [θam]); brak źródła.'),
    ('en_attlee', 'Clement Attlee', 'Attlee', 'nazwisko', 'en_uk', '', 'niepewny',
     'Zakończenie -ee wymawiane jak i: zapis odmiany sporny (PWN: jak Coetzee — Coetzeego; WOL: postulat Coetzee’ego).'),
    ('en_disraeli', 'Benjamin Disraeli', 'Disraeli', 'nazwisko', 'en_uk', '', 'niepewny',
     'Nazwisko pochodzenia włosko-żydowskiego zakończone na -li (por. FN: Batollego); brak źródła.'),
    ('en_wright', 'Orville Wright', 'Wright', 'nazwisko', 'en_science', '', 'niepewny',
     'Nieme gh: Ms. (o Wrighcie?) bez źródła.'),
    ('en_cage', 'Nicolas Cage', 'Cage', 'nazwisko', 'en_culture', '', 'niepewny',
     'Nieme -e po [dż]: brak źródła dla N. i Ms.'),
    ('en_spacey', 'Kevin Spacey', 'Spacey', 'nazwisko', 'en_culture', 'WOL', 'niepewny',
     'RJP pkt 2: Spaceya (odmiana rzeczownikowa); WOL opisuje utrwalony uzus Spacey’ego. Do rozstrzygnięcia.'),
    ('en_dicaprio', 'Leonardo DiCaprio', 'DiCaprio', 'nazwisko', 'en_culture', 'FN', 'indeks',
     'Nazwisko włoskie; FN: Leonardowi DiCaprio bez odmiany (ćw. IV).'),
    ('en_staircase', 'Johnny Staircase', 'Staircase', 'nazwisko', 'en_other', 'FN', 'niepewny',
     'Postać zmyślona z ćwiczenia; FN: D. Staircase’a (ćw. VIII); Ms. po -se bez źródła.'),
    ('en_coetzee', 'John Maxwell Coetzee', 'Coetzee', 'nazwisko', 'en_writers', 'FN', 'niepewny',
     'Pisarz południowoafrykański, nazwisko pochodzenia niderlandzkiego. FN: D. Coetzeego (ćw. IV); WOL: postulat Coetzee’ego.'),
]


def status_text(rid, typ):
    if rid in ATTESTED:
        src, what = ATTESTED[rid]
        return 'Sprawdzono %s: %s — %s; pozostałe formy z reguły typu „%s”.' % (DATE, src, what, TITLES[typ])
    return 'Sprawdzono %s: formy z reguły typu „%s” (RJP § 10.2.1); brak osobnego hasła dla tego nazwiska.' % (DATE, TITLES[typ])


def basis(rid, typ):
    codes = []
    if rid in ATTESTED:
        codes += [c.strip() for c in ATTESTED[rid][0].split(',')]
    if typ == 'en_female':
        codes.append('UW')
    codes.append('RJP')
    out = []
    for c in codes:
        if c not in out:
            out.append(c)
    return ', '.join(out)


def build_rows(header):
    labels = GROUPS
    rows = []
    for rid, person, surname, sex, typ, groups, occ in RECORDS:
        forms = FORMS.get(rid) or GEN[typ](surname)
        note = NOTES.get(rid, '')
        st = status_text(rid, typ) + ((' ' + note) if note else '')
        attested = rid in ATTESTED and ATTESTED[rid][0] != 'WOL' and rid not in NO_CASE_FORM
        row = {
            'ID': rid, 'osoba lub postać': person, 'nazwisko / nazwa': surname, 'rodzaj': sex,
            'zestawy': ' | '.join(labels[g] for g in groups), 'typ fleksyjny': TITLES[typ],
            'D': forms[0], 'C': forms[1], 'B': forms[2], 'N': forms[3], 'Ms': forms[4],
            'źródło występowania': occ or 'do uzupełnienia', 'źródło fleksji': basis(rid, typ),
            'status': st, 'wymowa': '', 'oceniane': 'tak',
            'status_weryfikacji': 'potwierdzony_zrodlem' if attested else 'zgodny_z_regula',
            'podstawa_weryfikacji': basis(rid, typ), 'korekta': '',
            'warianty': ' | '.join(VARIANTS[rid]) if rid in VARIANTS else '', 'jezyk': 'en',
        }
        rows.append(row)
    for rid, person, surname, kind, group, occ, status, reason in INDEX:
        rows.append({
            'ID': rid, 'osoba lub postać': person, 'nazwisko / nazwa': surname, 'rodzaj': kind,
            'zestawy': labels[group], 'typ fleksyjny': '', 'D': '', 'C': '', 'B': '', 'N': '', 'Ms': '',
            'źródło występowania': occ or 'do uzupełnienia', 'źródło fleksji': '',
            'status': 'Poza oceną (%s): %s' % (DATE, reason), 'wymowa': '', 'oceniane': 'nie',
            'status_weryfikacji': status, 'podstawa_weryfikacji': '', 'korekta': '', 'warianty': '', 'jezyk': 'en',
        })
    return [[r.get(h, '') for h in header] for r in rows]


def main():
    text = open(CSV_PATH, encoding='utf-8-sig', newline='').read()
    rows = list(csv.reader(io.StringIO(text), delimiter=';'))
    header = rows[0]
    if 'jezyk' not in header:
        sys.exit('Brak kolumny jezyk — najpierw: python -I tools/build_data.py --dodaj-jezyk')
    j = header.index('jezyk')
    keep = [r for r in rows[1:] if r[j] != 'en']
    new = build_rows(header)
    ids = [r[0] for r in keep] + [r[0] for r in new]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        sys.exit('Powielone ID: ' + ', '.join(dup))
    # zachowaj bajty części francuskiej: dopisz nowe wiersze na końcu oryginalnego tekstu
    lines = text.split('\n')
    assert lines[-1] == ''
    kept_lines = [l for l in lines[:-1] if not l.rstrip('\r').endswith(';en')]
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=';', lineterminator='\n', quoting=csv.QUOTE_MINIMAL)
    for r in new:
        w.writerow(r)
    bom = '﻿' if open(CSV_PATH, 'rb').read(3) == b'\xef\xbb\xbf' else ''
    out = '\n'.join(kept_lines) + '\n' + buf.getvalue()
    if out.startswith('﻿'):
        out = out[1:]
    with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
        f.write(bom + out)
    graded = sum(1 for r in new if r[header.index('oceniane')] == 'tak')
    print('Zapisano %d rekordów angielskich: %d ocenianych, %d poza oceną.' % (len(new), graded, len(new) - graded))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
