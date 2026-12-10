"""Testy E2E ONOMA LOGOS w Playwright + Chromium.

    python -I tests/e2e.py                      # lokalnie: serwer HTTP z katalogu repo
    python -I tests/e2e.py --url https://...    # wdrożona wersja
    python -I tests/e2e.py --links              # dodatkowo sprawdza zewnętrzne odsyłacze (sieć)
Zmienna ONOMA_BROWSER_CHANNEL=chrome używa zainstalowanego Chrome zamiast Chromium z Playwright.
Wynik: tabela PASS/FAIL na stdout, JSON w tests/wyniki/ (gdy podano --save), zrzuty w tests/wyniki/zrzuty/.
"""
import functools
import http.server
import json
import os
import re
import socketserver
import sys
import threading
import time
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'tests', 'wyniki')
results = []


def record(code, name, ok, detail=''):
    results.append({'id': code, 'test': name, 'wynik': 'PASS' if ok else 'FAIL', 'szczegoly': detail})


def check(code, name):
    def deco(fn):
        def run(*a):
            only = os.environ.get('ONOMA_ONLY')
            if only and code not in only.split(','):
                return
            try:
                detail = fn(*a)
                record(code, name, True, detail or '')
            except Exception as e:  # noqa: BLE001 — każdy wyjątek to FAIL testu
                record(code, name, False, '%s: %s' % (type(e).__name__, str(e)[:400]))
        run.__name__ = fn.__name__
        return run
    return deco


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    handler.log_message = lambda *a: None
    httpd = socketserver.TCPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, 'http://127.0.0.1:%d/' % httpd.server_address[1]


JS_SOLVE = "() => { const q = queue[idx]; return {sol: solution(q), correct: q.correct, kind: q.kind, type: q.p[4], s: q.p[3], forms: q.p[5], j: q.j, id: q.p[0]}; }"


def fresh(page, url, view='train'):
    page.goto(url)
    page.evaluate("() => localStorage.clear()")
    page.reload()
    page.wait_for_selector('#main .panel')
    open_settings(page)
    if view:
        page.evaluate("v => start(v)", view)
        page.wait_for_selector('#main .panel')


def go(page, view):
    page.evaluate("v => start(v)", view)
    page.wait_for_selector('#main .panel')


def open_settings(page):
    page.evaluate("() => { $('settings').open = true; $('advanced').open = true; }")


def set_lang(page, jl):
    page.click('.langswitch button[data-jl=%s]' % jl)
    page.wait_for_selector('#main .panel')


def set_mode(page, mode):
    page.select_option('#mode', mode)
    page.wait_for_selector('#main .panel')


def answer(page, text):
    """Wpisuje odpowiedź (lub klika przycisk wyboru) i zatwierdza."""
    box = page.locator('#choiceBox button')
    if box.count():
        target = box.filter(has_text=re.compile('^' + re.escape(text) + '$'))
        if target.count():
            target.first.click()
        else:
            page.fill('#ans', text)
    else:
        page.fill('#ans', text)
    page.click('#answerForm button[type=submit]')


def run_all(base, check_links):
    with sync_playwright() as pw:
        channel = os.environ.get('ONOMA_BROWSER_CHANNEL') or None
        browser = pw.chromium.launch(channel=channel)
        record('ENV', 'Przeglądarka', True, '%s %s; adres: %s' % (channel or 'chromium', browser.version, base))
        ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
        page = ctx.new_page()
        console_errors, not_found = [], []
        page.on('response', lambda r: not_found.append(r.url) if r.status == 404 else None)
        # Przeglądarka sama żąda /favicon.ico; aplikacja nie deklaruje ikony, więc 404 tego żądania
        # nie jest błędem aplikacji. Każde inne 404 lub błąd konsoli = FAIL.
        favicon_404 = []

        def on_console(m):
            if m.type != 'error':
                return
            if (m.location or {}).get('url', '').endswith('/favicon.ico'):
                favicon_404.append(m.text)
            else:
                console_errors.append(m.text)
        page.on('console', on_console)

        def real_errors():
            return list(console_errors)
        page.on('pageerror', lambda e: console_errors.append(str(e)))

        @check('T01', 'Uruchomienie bez błędów konsoli')
        def t01():
            resp = page.goto(base)
            assert resp.status == 200, resp.status
            page.wait_for_selector('#main .panel')
            assert page.title().startswith('ONOMA LOGOS'), page.title()
            for v in ['train', 'learn', 'test', 'review', 'dictionary', 'catalogue', 'progress']:
                go(page, v)
            time.sleep(0.3)
            assert not real_errors(), real_errors()
            assert not not_found, not_found
            return 'HTTP %d, 0 błędów konsoli aplikacji po przejściu wszystkich zakładek%s' % (
                resp.status, '; przeglądarka zgłasza tylko 404 automatycznego żądania /favicon.ico' if favicon_404 else '')
        t01()

        @check('T02', 'Wszystkie zakładki')
        def t02():
            fresh(page, base)
            seen = []
            for v, marker in [('train', 'Trening'), ('learn', 'Poznaj reguły'), ('test', 'Diagnoza'),
                              ('review', 'Brak zadań'), ('dictionary', 'Odmień nazwisko'),
                              ('catalogue', 'Wykaz nazw i źródeł'), ('progress', 'Co już umiesz?')]:
                go(page, v)
                txt = page.inner_text('#main').lower()
                assert marker.lower() in txt, '%s: brak „%s”' % (v, marker)
                tab = {'review': 'train', 'unit': 'progress', 'catalogue': 'learn', 'propose': 'learn'}.get(v, v)
                assert page.get_attribute('#nav button[data-view=%s]' % tab, 'aria-current') == 'page', v
                seen.append(v)
            tabs = page.locator('#nav button').all_inner_texts()
            assert tabs == ['Mapa', 'Ćwicz', 'Odmień', 'Reguły', 'Test'], tabs
            go(page, 'learn')
            page.locator('.subnav button', has_text='Wykaz i źródła').click()
            assert page.evaluate("() => view") == 'catalogue'
            return '7 widoków przez 4 zakładki (Mapa, Ćwicz, Odmień, Reguły, Test) i podnawigację Reguł: ' + ', '.join(seen)
        t02()

        @check('T03', 'Filtrowanie typów nazwisk i przypadków')
        def t03():
            fresh(page, base)
            n_types = page.locator('#types button').count()
            assert n_types == 13, n_types
            page.click('#noTypes')
            assert 'Brak zadań' in page.inner_text('#main')
            assert page.locator('#types button[aria-pressed=true]').count() == 0
            page.locator('#types button').filter(has_text=re.compile(r'^Nieme -e$')).click()
            types = page.evaluate("() => queue.map(q => q.p[4])")
            assert types and set(types) == {'silent'}, types
            page.click('#allTypes')
            assert page.locator('#types button[aria-pressed=true]').count() == 13
            for c in ['D', 'C', 'B', 'N']:
                page.locator('#caseFilters button', has_text=c + ' · ').click()
            cases = page.evaluate("() => queue.map(q => q.c[0])")
            assert cases and set(cases) == {'Ms'}, cases
            page.locator('#caseFilters button', has_text='Ms · ').click()
            assert 'Brak zadań' in page.inner_text('#main')
            return '13 przycisków typów; filtr „Nieme -e” → tylko silent; filtr Ms → tylko Ms'
        t03()

        @check('T04', 'Filtrowanie zestawów lekturowych i tematycznych')
        def t04():
            fresh(page, base)
            out = []
            for jl in ('fr', 'en'):
              set_lang(page, jl)
              page.wait_for_selector('#main .panel')
              groups = page.evaluate("jl => Object.keys(groups).filter(k => ofLang(k) === jl)", jl)
              opts = page.evaluate("() => [...document.querySelectorAll('#lang option')].map(o => o.value)")
              assert opts == groups, (jl, opts)
              for g in groups:
                page.select_option('#lang', g)
                page.wait_for_selector('#main .panel')
                expected = page.evaluate("([g, jl]) => people.filter(p => p[1] === jl && (isAll(g) || meta[p[0]].groups.includes(g))).length", [g, jl])
                q = page.evaluate("([g, jl]) => queue.every(q => q.p[1] === jl && (isAll(g) || meta[q.p[0]].groups.includes(g))) ? queue.length : -1", [g, jl])
                assert q != -1, '%s: zadanie spoza zestawu lub języka' % g
                if expected == 0:
                    assert 'Brak zadań' in page.inner_text('#main'), g
                else:
                    assert q == min(10, expected), (g, q, expected)
                out.append('%s=%d' % (g, expected))
            set_lang(page, 'fr')
            return 'nazwiska w treningu wg zestawu (FR i EN): ' + ', '.join(out)
        t04()

        @check('T05/T06', 'Mechaniki zadań: odpowiedź poprawna i błędna (5 rodzajów + diagnoza)')
        def t05():
            out = []
            for mode in ['write', 'choice', 'edit', 'apost', 'classify']:
                fresh(page, base)
                set_mode(page, mode)
                info = page.evaluate(JS_SOLVE)
                wrong = 'Zzz' if mode in ('write', 'edit') else None
                if mode == 'choice':
                    opts = page.locator('#choiceBox button').all_inner_texts()
                    assert len(opts) >= 2 and info['sol'] in opts, opts
                    wrong = [o for o in opts if o != info['sol']][0]
                elif mode == 'apost':
                    wrong = 'Nie' if info['sol'] == 'Tak' else 'Tak'
                elif mode == 'classify':
                    opts = page.locator('#choiceBox button').all_inner_texts()
                    assert info['sol'] in opts, opts
                    wrong = [o for o in opts if o != info['sol']][0]
                answer(page, wrong)
                assert 'Jeszcze nie.' in page.inner_text('#feedback'), (mode, 'brak informacji o błędzie')
                answer(page, info['sol'])
                fb = page.inner_text('#feedback')
                assert '✓' in fb and 'Poprawna forma' in fb, (mode, fb[:120])
                out.append(mode)
            # deterministycznie: nazwisko nieodmienne w trybie wyboru (opcje Hugo, Hugo’a, Hugoa…)
            fresh(page, base)
            set_mode(page, 'choice')
            page.evaluate("() => { const q = people.find(p => p[0]==='hugo'); queue=[{id:'hugo-1|choice', p:q, c:cases[1], j:1, correct:q[5][1], kind:'choice'}]; idx=0; reset(); render(); }")
            opts = page.locator('#choiceBox button').all_inner_texts()
            assert 'Hugo' in opts and len(opts) == 4, opts
            answer(page, [o for o in opts if o != 'Hugo'][0])
            assert 'nie odmieniamy' in page.inner_text('#feedback')
            answer(page, 'Hugo')
            assert '✓' in page.inner_text('#feedback'), 'Hugo w trybie wyboru'
            fresh(page, base)
            go(page, 'test')
            n = page.evaluate('() => queue.length')
            for i in range(n):
                info = page.evaluate(JS_SOLVE)
                answer(page, info['sol'] if i % 2 == 0 else 'Zzz')
                assert page.evaluate("() => done") and page.inner_text('#feedback').strip() == ''
                page.locator('.end button.primary').click()
            summary = page.inner_text('#main')
            assert 'Seria zakończona' in summary and '%d / %d' % ((n + 1) // 2, n) in summary, summary[:200]
            return 'tryby: %s (+ Hugo w wyborze: %s); diagnoza %d zadań, wynik %d/%d zgodny' % (', '.join(out), ' / '.join(opts), n, (n + 1) // 2, n)
        t05()

        @check('T07', 'Akceptowanie równoważnych zapisów apostrofu (’ \' ‘ ʼ)')
        def t07():
            fresh(page, base)
            set_mode(page, 'write')
            page.evaluate("() => { const q = people.find(p => p[0]==='comte'); queue=[{id:'comte-0|write', p:q, c:cases[0], j:0, correct:q[5][0], kind:'write'}]; idx=0; reset(); render(); }")
            ok = []
            for apo in ["'", '‘', 'ʼ', '’']:
                page.evaluate("() => { reset(); render(); }")
                answer(page, 'Comte%sa' % apo)
                assert '✓' in page.inner_text('#feedback'), apo
                ok.append('U+%04X' % ord(apo))
            page.evaluate("() => { reset(); render(); }")
            answer(page, '  comte’A ')
            assert '✓' in page.inner_text('#feedback'), 'wielkość liter/spacje'
            # cząstka de, francuskie znaki, wariant spolszczony
            res = page.evaluate("""() => { const t = (id, j, a) => { const p = people.find(x => x[0]===id); const r = accept({id:id+'-'+j, p, c:cases[j], j, correct:p[5][j], kind:'write'}, a); return [id, a, r.ok, r.note || '']; };
                return [t('balzac',3,'Balzakiem'), t('balzac',3,'de Balzakiem'), t('gaulle',0,'Gaulle’a'), t('merimee',0,'Merimeego'), t('valery',0,'Valery’ego'),
                        t('moliere',0,'Moliera'), t('moliere',0,'Moliere’a'), t('moliere',4,'Molierze'), t('ronsard',0,'Ronsarda'),
                        t('balzac',0,'Balzaka'), t('balzac',4,'de Balzaku'), t('balzac',3,'Balzaca'), t('merimee',0,'Merimee’go'), t('chirac',3,'Chiracem'), t('moliere',0,'Molierea')]; }""")
            exp = [True, True, True, True, True, True, True, True, True, True, True, False, False, False, False]
            assert [r[2] for r in res] == exp, res
            notes = {r[0]+':'+r[1]: r[3] for r in res}
            assert 'bez de też poprawnie' in notes['balzac:Balzakiem'] and notes['balzac:de Balzakiem'] == ''
            assert 'zachowuje się cząstkę de' in notes['gaulle:Gaulle’a']
            assert 'francuskie znaki' in notes['merimee:Merimeego'] and 'francuskie znaki' in notes['moliere:Moliere’a']
            assert 'spolszczona pisownia' in notes['moliere:Moliera']
            assert 'spolszczona pisownia' in notes['balzac:Balzaka'] and 'spolszczona pisownia' in notes['balzac:de Balzaku']
            fresh(page, base)
            set_mode(page, 'write')
            page.evaluate("() => { const q = people.find(p => p[0]==='balzac'); queue=[{id:'balzac-3|write', p:q, c:cases[3], j:3, correct:q[5][3], kind:'write'}]; idx=0; reset(); render(); }")
            answer(page, 'Balzakiem')
            fb = page.inner_text('#feedback')
            assert '✓' in fb and 'bez de też poprawnie' in fb, fb
            ok.append('bez de / bez francuskich znaków / Moliera — z dopiskiem; złe końcówki nadal odrzucane')
            return 'Comte’a przyjęte z: ' + ', '.join(ok) + '; ignoruje wielkość liter i spacje'
        t07()

        @check('T08', 'Informacja zwrotna adekwatna do rodzaju błędu')
        def t08():
            fresh(page, base)
            set_mode(page, 'write')
            cases_ = [('comte', 0, 'Comte', 'pozostało w mianowniku'),
                      ('comte', 0, 'Comtea', 'apostrofu'),
                      ('comte', 0, 'Comcie', 'w innym przypadku'),
                      ('hugo', 0, 'Hugona', 'nie odmieniamy'),
                      ('chirac', 3, 'Chiracem', 'wzorzec odmiany'),
                      ('duras', 3, 'Marguerite Duras', 'samo nazwisko'),
                      ('comte', 3, 'Auguste Comte’em', 'samo nazwisko')]
            for pid, j, wrong, expect in cases_:
                page.evaluate("([pid,j]) => { const q = people.find(p => p[0]===pid); queue=[{id:pid+'-'+j+'|write', p:q, c:cases[j], j, correct:q[5][j], kind:'write'}]; idx=0; reset(); render(); }", [pid, j])
                answer(page, wrong)
                fb = page.inner_text('#feedback')
                assert expect in fb, (wrong, fb)
            page.evaluate("() => { const q = people.find(p => p[0]==='comte'); queue=[{id:'comte-0|apost', p:q, c:cases[0], j:0, correct:q[5][0], kind:'apost'}]; idx=0; reset(); render(); }")
            answer(page, 'Nie')
            assert 'wymaga apostrofu' in page.inner_text('#feedback')
            page.click('text=Podpowiedź')
            assert 'Wskazówka 1' in page.inner_text('#feedback')
            # Poprawianie błędu: właściwy przypadek z błędem zapisu; błędna końcówka rzadziej
            stat = page.evaluate("""() => { const r = people.flatMap(p => cases.slice(0, p[5].length).filter((c,j) => p[5][j]).map((c) => { const j = cases.indexOf(c); const q = {id:p[0]+'-'+j+'|edit', p, c, j, correct:p[5][j], kind:'edit'}; const w = wrongForm(q); return {w, c:p[5][j], end:p[5].some(f => norm(f)===norm(w))}; }));
                return {n:r.length, same:r.filter(x => norm(x.w)===norm(x.c)).length, end:r.filter(x => x.end).length}; }""")
            assert stat['same'] == 0, stat
            assert 0.05 <= stat['end'] / stat['n'] <= 0.30, stat
            page.evaluate("() => { const q = people.find(p => p[0]==='rambert'); queue=[{id:'rambert-1', p:q, c:cases[1], j:1, correct:q[5][1], kind:'edit'}]; idx=0; reset(); render(); }")
            assert 'Rambert’owi' in page.inner_text('.question'), page.inner_text('.question')
            # Enter zatwierdza, drugi Enter przechodzi dalej
            page.evaluate("() => { const ps = ['comte','rambert'].map(id => people.find(p => p[0]===id)); queue = ps.map(q => ({id:q[0]+'-3|write', p:q, c:cases[3], j:3, correct:q[5][3], kind:'write'})); idx=0; reset(); render(); }")
            page.fill('#ans', 'Comte’em'); page.press('#ans', 'Enter')
            assert page.evaluate("() => document.activeElement.id") == 'nextBtn'
            page.keyboard.press('Enter')
            assert page.evaluate("() => idx") == 1 and page.evaluate("() => document.activeElement.id") == 'ans'
            # Wstecz: podgląd poprzedniego zadania i powrót
            page.click('#backBtn')
            pv = page.inner_text('#main').lower()
            assert 'podgląd' in pv and 'comte’em' in pv and 'mężczyzna' in pv, pv
            page.keyboard.press('Enter')
            assert 'podgląd' not in page.inner_text('#main').lower() and page.evaluate("() => idx") == 1
            # płeć na kliknięcie (title na najechanie)
            sx = page.locator('h2 .sex')
            assert sx.get_attribute('title') == 'mężczyzna' and 'pokaż płeć' in sx.inner_text()
            sx.click()
            assert 'mężczyzna' in sx.inner_text()
            page.evaluate("() => { const q = people.find(p => p[0]==='duras'); queue=[{id:'duras-1|classify', p:q, c:cases[1], j:1, correct:q[5][1], kind:'classify'}]; idx=0; reset(); render(); }")
            assert page.locator('h2 .sex').get_attribute('title') == 'kobieta'
            assert 'atlas' not in page.inner_text('#main').lower()
            page.click('text=Podpowiedź')
            assert 'To kobieta.' in page.inner_text('#feedback')
            edit_info = '; poprawianie błędu: %d zadań, błędna końcówka %d (%.0f%%), reszta błąd zapisu; Enter → Następne; Wstecz z podglądem; płeć na kliknięcie' % (stat['n'], stat['end'], 100*stat['end']/stat['n'])
            return '6 typów błędu w uzupełnianiu (w tym imię i nazwisko zamiast samego nazwiska) + decyzja o apostrofie + podpowiedź' + edit_info
        t08()

        @check('T09', 'Zapisywanie postępu i powtórka błędów')
        def t09():
            fresh(page, base)
            set_mode(page, 'write')
            info = page.evaluate(JS_SOLVE)
            assert page.locator('text=Pokaż rozwiązanie').count() == 0, 'rozwiązanie przed pierwszą próbą'
            answer(page, 'Zzz')
            page.click('text=Pokaż rozwiązanie')
            assert 'wróci w powtórce' in page.inner_text('#feedback')
            stored = page.evaluate("() => JSON.parse(localStorage.getItem('onoma-logos-fr-v2'))")
            key = [k for k in stored['records'] if stored['records'][k]['needs']]
            assert key, stored
            page.reload()
            page.wait_for_selector('#main .panel')
            assert page.evaluate("() => langStats().needs") == 1
            assert page.input_value('#mode') == 'write', 'tryb nie odtworzony'
            go(page, 'progress')
            page.locator('button', has_text='Powtórz błędy (1)').click()
            rq = page.evaluate('() => queue.map(q => q.id)')
            assert rq == [key[0]], (rq, key)
            answer(page, page.evaluate(JS_SOLVE)['sol'])
            page.locator('.end button.primary').click()
            go(page, 'review')
            assert 'Brak zadań' in page.inner_text('#main'), 'zadanie nie zniknęło z powtórki'
            go(page, 'progress')
            assert 'prób' in page.inner_text('#main') and 'Powtórz błędy' not in page.inner_text('#main')
            return 'błąd %s zapisany w localStorage, przetrwał przeładowanie, wrócił w powtórce i zniknął po poprawie' % info['id']
        t09()

        @check('T10', 'Wyszukiwarka w słowniku nazwisk')
        def t10():
            fresh(page, base)
            go(page, 'dictionary')
            page.evaluate("() => document.querySelector('.allnames').open = true")
            total = page.locator('details.entry').count()
            page.fill('#searchName', 'gorio')
            visible = page.locator('details.entry:visible').count()
            names = page.locator('details.entry:visible summary').all_inner_texts()
            assert visible == 1 and names[0].startswith('Jean-Joachim Goriot'), names
            page.fill('#searchName', 'qqqq')
            assert page.locator('details.entry:visible').count() == 0
            page.fill('#searchName', '')
            assert page.locator('details.entry:visible').count() == total
            return '%d haseł; „gorio” → 1; brak wyniku → 0; czyszczenie → %d' % (total, total)
        t10()

        @check('T11', 'Atlas reguł')
        def t11():
            fresh(page, base)
            go(page, 'learn')
            rules = page.locator('#atlasContent > .rule').count()
            assert rules == 13, rules
            n = page.evaluate("() => [...document.querySelectorAll('#atlasContent details summary')].map(s => +s.textContent.match(/\\((\\d+)\\)/)[1]).reduce((a,b)=>a+b,0)")
            assert n == 128, n
            page.locator('#atlasContent .rule').nth(2).locator('button', has_text='Ćwicz ten typ').click()
            assert page.locator('#types button[aria-pressed=true]').count() == 13, 'ustawienia typów zmienione'
            assert page.locator('.focuschip').count() == 1
            go(page, 'learn')
            assert page.locator('#atlasContent > .rule').count() == 13, 'reguły zniknęły po „Ćwicz ten typ”'
            page.locator('#atlasContent .rule').nth(2).locator('button', has_text='Ćwicz ten typ').click()
            assert set(page.evaluate("() => queue.map(q => q.p[4])")) == {'silent'}
            return '13 reguł, 128 przykładów odmiany w szczegółach, „Ćwicz ten typ” zawęża tylko trening (znacznik ×), reguły zostają w komplecie'
        t11()

        links = {}

        @check('T12', 'Odsyłacze do źródeł')
        def t12():
            fresh(page, base)
            for v in ['learn', 'catalogue']:
                go(page, v)
                for a in page.locator('#main a').all():
                    links[a.get_attribute('href')] = a.get_attribute('target')
            bad = [h for h in links if not h or h.startswith('#') or 'docs.google.com' in h]
            assert not bad, bad
            no_blank = [h for h, t in links.items() if t != '_blank']
            detail = '%d unikalnych adresów w atlasie i wykazie; brak pustych i niepublicznych' % len(links)
            if no_blank:
                detail += '; bez target=_blank: %d' % len(no_blank)
            if not check_links:
                return detail + '; dostępność sieciowa niesprawdzana w tym uruchomieniu (--links)'
            status = {}
            for h in sorted(links):
                try:
                    req = urllib.request.Request(h, headers={'User-Agent': 'Mozilla/5.0 (onoma-logos link check)'})
                    with urllib.request.urlopen(req, timeout=25) as r:
                        status[h] = r.status
                except urllib.error.HTTPError as e:
                    status[h] = e.code
                except Exception as e:  # noqa: BLE001
                    status[h] = type(e).__name__
            failing = {h: s for h, s in status.items() if s != 200}
            os.makedirs(OUT, exist_ok=True)
            json.dump(status, open(os.path.join(OUT, 'odsylacze.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            assert not failing, '%d/%d bez HTTP 200: %s' % (len(failing), len(status), failing)
            return detail + '; %d/%d HTTP 200' % (len(status), len(status))
        t12()

        @check('T15', 'Pusty wynik filtrowania')
        def t15():
            fresh(page, base)
            page.select_option('#lang', 'roland')
            txt = page.inner_text('#main')
            assert 'Brak zadań w wybranym zakresie' in txt
            page.locator('#main button', has_text='Ćwicz').click()
            go(page, 'catalogue')
            assert page.locator('#main h3:has-text("Nazwiska w treningu") + .rule').count() == 0 and 'Indeks nazw poza treningiem' in page.inner_text('#main')
            go(page, 'progress')
            assert not real_errors(), real_errors()
            return '„Pieśń o Rolandzie” (tylko indeks): komunikat, wykaz 0 treningowych, bez błędów'
        t15()

        @check('T16', 'Responsywność: telefon, tablet, komputer')
        def t16():
            os.makedirs(os.path.join(OUT, 'zrzuty'), exist_ok=True)
            out = []
            for name, w, h in [('telefon', 375, 812), ('tablet', 768, 1024), ('komputer', 1280, 900)]:
                c = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
                p = c.new_page()
                p.goto(base)
                p.wait_for_selector('#main .panel')
                for v in ['progress', 'train', 'learn', 'catalogue']:
                    p.evaluate("v => start(v)", v)
                    over = p.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                    assert over <= 0, '%s/%s: przewijanie poziome %dpx' % (name, v, over)
                p.evaluate("() => start('train')")
                p.screenshot(path=os.path.join(OUT, 'zrzuty', '%s_%d.png' % (name, w)), full_page=True)
                small = p.evaluate("() => [...document.querySelectorAll('button')].filter(b => b.offsetParent && b.getBoundingClientRect().height < 24).length")
                out.append('%s %dpx: bez przewijania poziomego, przyciski <24px: %d' % (name, w, small))
                c.close()
            return '; '.join(out)
        t16()

        @check('T17', 'Dostępność podstawowa: klawiatura, etykiety, kontrast')
        def t17():
            fresh(page, base)
            set_mode(page, 'write')
            unlabeled = page.evaluate("""() => [...document.querySelectorAll('input,select')].filter(e => !(e.labels && e.labels.length) && !e.getAttribute('aria-label')).map(e => e.id)""")
            assert not unlabeled, unlabeled
            nameless = page.evaluate("() => [...document.querySelectorAll('button')].filter(b => !b.textContent.trim() && !b.getAttribute('aria-label')).length")
            assert nameless == 0, nameless
            assert page.get_attribute('#main', 'aria-live') == 'polite'
            assert page.get_attribute('html', 'lang') == 'pl'
            page.focus('#ans')
            info = page.evaluate(JS_SOLVE)
            page.keyboard.type(info['sol'])
            page.keyboard.press('Enter')
            assert '✓' in page.inner_text('#feedback'), 'Enter nie zatwierdza'
            page.focus('#nav button[data-view=learn]')
            page.keyboard.press('Enter')
            assert 'poznaj reguły' in page.inner_text('#main').lower(), 'nawigacja klawiaturą'
            outline = page.evaluate("() => { const b=document.querySelector('#nav button'); b.focus(); const s=getComputedStyle(b); return s.outlineStyle + ' ' + s.outlineWidth; }")
            contrast = page.evaluate("""() => {
              const L = c => { const v = c.match(/\\d+(\\.\\d+)?/g).slice(0,3).map(x => { x/=255; return x<=0.03928 ? x/12.92 : ((x+0.055)/1.055)**2.4 }); return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2]; };
              const ratio = (a,b) => { const [x,y] = [L(a),L(b)].sort((p,q)=>q-p); return (x+0.05)/(y+0.05); };
              const bg = el => { while (el) { const c = getComputedStyle(el).backgroundColor; if (c && !c.endsWith(', 0)') && c !== 'transparent') return c; el = el.parentElement; } return 'rgb(255,255,255)'; };
              const worst = []; document.querySelectorAll('#main *, aside *, header *').forEach(el => {
                if (!el.offsetParent || ![...el.childNodes].some(n => n.nodeType===3 && n.textContent.trim())) return;
                const s = getComputedStyle(el); const r = ratio(s.color, bg(el)); const big = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && +s.fontWeight >= 700);
                if (r < (big ? 3 : 4.5)) worst.push(el.tagName + '.' + el.className + ' ' + r.toFixed(2) + ' „' + el.textContent.trim().slice(0,30) + '”'); });
              return worst; }""")
            assert not contrast, 'kontrast poniżej WCAG AA: %s' % contrast[:8]
            return 'pola mają etykiety, przyciski nazwy, Enter zatwierdza, nawigacja klawiaturą działa, kontrast AA dla widocznego tekstu; styl fokusu: %s' % outline
        t17()

        @check('T18', 'Moduł angielski: przełącznik języka, typy, odpowiedzi, warianty, odrębny postęp, brak mieszania')
        def t18():
            fresh(page, base)
            fr_types = page.locator('#types button').count()
            set_lang(page, 'en')
            page.wait_for_selector('#main .panel')
            assert page.evaluate("() => document.documentElement.dataset.lang") == 'en'
            assert 'angielskie' in page.title()
            th = page.evaluate("() => [document.documentElement.dataset.lang, getComputedStyle(document.documentElement).getPropertyValue('--bleu').trim(), getComputedStyle(document.querySelector('h1')).fontFamily]")
            assert th[0] == 'en' and th[1].lower() == '#012169' and 'Libre Baskerville' in th[2], th
            n_types = page.locator('#types button').count()
            assert n_types == 8 and fr_types == 13, (n_types, fr_types)
            assert page.evaluate("() => queue.length > 0 && queue.every(q => q.p[1] === 'en')")
            # odpowiedzi: apostrof prosty i typograficzny, warianty, nieodmienne nazwisko kobiety
            res = page.evaluate("""() => { const t = (id, j, a) => { const p = people.find(x => x[0]===id); const r = accept({id:id+'-'+j, p, c:cases[j], j, correct:p[5][j], kind:'write'}, a); return [id, a, r.ok, r.note || '']; };
                return [t('en_kennedy',0,"Kennedy'ego"), t('en_kennedy',0,'Kennedy’ego'), t('en_kennedy',3,'Kennedym'), t('en_kennedy',0,'Kennedyego'),
                        t('en_moore',4,'Moorze'), t('en_moore',4,'Moore’ie'), t('en_joyce',4,'Joysie'), t('en_smith',4,'Smicie'), t('en_smith',4,'Smisie'),
                        t('en_shakespeare',0,'Szekspira'), t('en_washington',4,'Waszyngtonie'), t('en_austen',1,'Austen'), t('en_austen',1,'Austenowi'),
                        t('en_disney',4,'Disneyu'), t('en_mccartney',4,'McCartneyu'), t('en_bronte',0,'Bronte')]; }""")
            exp = [True, True, True, False, True, False, True, True, True, True, True, True, False, True, True, True]
            assert [r[2] for r in res] == exp, res
            notes = {r[0] + ':' + r[1]: r[3] for r in res}
            assert 'spolszczona' in notes['en_shakespeare:Szekspira'] and 'oryginalnej' in notes['en_shakespeare:Szekspira']
            assert 'oryginalne znaki' in notes['en_bronte:Bronte']
            assert 'wariant poprawny' in notes['en_smith:Smisie'] and 'spolszczona' not in notes['en_smith:Smisie'], notes['en_smith:Smisie']
            # informacja zwrotna i rozpoznawanie typu tylko z typów angielskich
            set_mode(page, 'write')
            page.evaluate("() => { const q = people.find(p => p[0]==='en_austen'); queue=[{id:'en_austen-1|write', p:q, c:cases[1], j:1, correct:q[5][1], kind:'write'}]; idx=0; reset(); render(); }")
            answer(page, 'Austenowi')
            assert 'nie odmieniamy' in page.inner_text('#feedback')
            page.evaluate("() => { const q = people.find(p => p[0]==='en_hume'); queue=[{id:'en_hume-0|classify', p:q, c:cases[0], j:0, correct:q[5][0], kind:'classify'}]; idx=0; reset(); render(); }")
            opts = page.locator('#choiceBox button').all_inner_texts()
            en_titles = page.evaluate("() => Object.entries(rules).filter(([k]) => k.startsWith('en_')).map(([,r]) => r.title)")
            assert len(opts) == 4 and all(o in en_titles for o in opts) and 'Nieme -e' in opts, opts
            assert not re.search(r'de', page.inner_text('.tip')), page.inner_text('.tip')
            # odrębny postęp
            page.evaluate("() => { const q = people.find(p => p[0]==='en_potter'); queue=[{id:'en_potter-4|write', p:q, c:cases[4], j:4, correct:q[5][4], kind:'write'}]; idx=0; reset(); render(); }")
            answer(page, 'Potterze')
            assert '✓' in page.inner_text('#feedback')
            stored = page.evaluate("() => Object.keys(JSON.parse(localStorage.getItem('onoma-logos-fr-v2')).records)")
            assert stored and all(k.startswith('en_') for k in stored), stored
            en_stat = str(page.evaluate("() => langStats().n"))
            set_lang(page, 'fr')
            page.wait_for_selector('#main .panel')
            fr_stat = str(page.evaluate("() => langStats().n"))
            assert en_stat == '1' and fr_stat == '0', (en_stat, fr_stat)
            assert page.evaluate("() => queue.every(q => q.p[1] === 'fr')")
            th = page.evaluate("() => [getComputedStyle(document.documentElement).getPropertyValue('--bleu').trim(), getComputedStyle(document.querySelector('h1')).fontFamily]")
            assert th[0].lower() == '#000091' and 'Spectral' in th[1], th
            # słownik, wykaz i reguły w wybranym języku
            set_lang(page, 'en')
            go(page, 'dictionary')
            page.evaluate("() => document.querySelector('.allnames').open = true")
            page.fill('#searchName', 'potter')
            vis = page.locator('details.entry:visible summary').all_inner_texts()
            assert vis == ['Harry Potter · Spółgłoska na końcu'], vis
            go(page, 'catalogue')
            cat = page.inner_text('#main')
            assert 'O’Brien' in cat and 'Goriot' not in cat, 'wykaz miesza języki'
            go(page, 'learn')
            assert page.locator('#atlasContent > .rule').count() == 8
            assert 'angielskie' in page.inner_text('#main h2')
            page.reload()
            page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'en', 'wybór języka nie przetrwał przeładowania'
            set_lang(page, 'fr')
            n_en = page.evaluate("() => people.filter(p => p[1]==='en').length")
            return 'EN: 8 typów, %d nazwisk ocenianych; apostrof prosty i typograficzny, warianty Smisie/Szekspira/Waszyngtonie, kobiety bez odmiany; postęp EN=1, FR=0; słownik/wykaz/reguły bez mieszania' % n_en
        t18()

        @check('T19', 'Mapa kompetencji jako start, test działu (próg 4/5), odsyłacze FR↔EN, ustawienia zwijane na telefonie')
        def t19():
            fresh(page, base, view=None)
            assert page.evaluate("() => view") == 'progress', 'ekran startowy to nie mapa'
            assert 'Co już umiesz?' in page.inner_text('#main')
            cards = page.locator('#main .maprow').count()
            assert cards == 13, cards
            # test działu: 5 zadań, po jednym w każdym przypadku; 5 poprawnych → zaliczony
            page.locator('#rule-silent button', has_text='Test działu').click()
            info = page.evaluate("() => ({n: queue.length, cases: queue.map(q => q.j), types: [...new Set(queue.map(q => q.p[4]))]})")
            assert info['n'] == 5 and sorted(info['cases']) == [0, 1, 2, 3, 4] and info['types'] == ['silent'], info
            for _ in range(5):
                sol = page.evaluate("() => solution(queue[idx])")
                page.fill('#ans', sol); page.press('#ans', 'Enter')
                assert page.evaluate("() => done") and page.inner_text('#feedback').strip() == ''
                page.keyboard.press('Enter')
            txt = page.inner_text('#main')
            assert 'Dział zaliczony' in txt and '5 / 5' in txt, txt[:300]
            # niezaliczenie: 3 poprawne
            page.evaluate("() => unitTest('con')")
            for i in range(5):
                sol = page.evaluate("() => solution(queue[idx])")
                page.fill('#ans', sol if i < 3 else 'Zzz'); page.press('#ans', 'Enter'); page.keyboard.press('Enter')
            txt = page.inner_text('#main')
            assert 'Jeszcze nie tym razem' in txt and '3 / 5' in txt and 'Ćwicz ten typ' in txt, txt[:300]
            stored = page.evaluate("() => JSON.parse(localStorage.getItem('onoma-logos-fr-v2')).passed")
            assert stored['silent'] == {'ok': True, 'best': 5} and stored['con'] == {'ok': False, 'best': 3}, stored
            page.goto(base); page.wait_for_selector('#main .maprow')
            assert 'Zaliczone działy: 1 z 13' in page.inner_text('#main')
            assert '✓ Zaliczono' in page.inner_text('#rule-silent')
            # odsyłacz do reguły angielskiej i osobne zaliczenia
            go(page, 'learn')
            page.locator('#rule-silent button.twin').click()
            assert page.evaluate("() => JL()") == 'en'
            assert page.locator('#atlasContent > .rule').count() == 8
            go(page, 'progress')
            assert page.locator('#main .maprow').count() == 8
            assert 'Zaliczone działy: 0 z 8' in page.inner_text('#main')
            go(page, 'learn')
            back = page.locator('#rule-en_silent button.twin')
            assert 'francuskich' in back.inner_text()
            # telefon: ustawienia zwinięte, zadanie nad panelem postępu
            page.set_viewport_size({'width': 375, 'height': 812})
            page.evaluate("() => localStorage.clear()"); page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => $('settings').open") is False
            page.evaluate("() => start('train')")
            pos = page.evaluate("() => ({main: document.querySelector('#main').getBoundingClientRect().top + scrollY, h: innerHeight, ans: document.querySelector('#ans').getBoundingClientRect().bottom + scrollY})")
            assert pos['main'] < pos['h'] / 2 and pos['ans'] < pos['h'], pos
            assert 'Wszystkie' in page.inner_text('#setSum')
            page.set_viewport_size({'width': 1280, 'height': 900})
            return 'start: mapa (13 działów FR, 8 EN); test działu 5/5 → zaliczony, 3/5 → do powtórki; zapis po przeładowaniu; odsyłacz FR↔EN; telefon: ustawienia zwinięte, zadanie od %d px, pole odpowiedzi kończy się na %d px' % (pos['main'], pos['ans'])
        t19()

        @check('T20', 'Odmień nazwisko: podpowiedzi, karta odmiany z zasadą, nazwisko spoza bazy; formularz zgłoszenia')
        def t20():
            fresh(page, base, view='dictionary')
            page.click('#searchName'); page.keyboard.type('cam', delay=30)
            sugg = page.locator('#sugg li').all_inner_texts()
            assert sugg and sugg[0].startswith('Camus'), sugg
            assert page.get_attribute('#searchName', 'aria-expanded') == 'true'
            page.keyboard.press('ArrowDown'); page.keyboard.press('Enter')
            card = page.inner_text('#lookupCard')
            assert 'Camusowi' in card and 'Camusie' in card and 'RJP' in card and 'komu? czemu?' in card, card[:300]
            page.fill('#searchName', ''); page.click('#searchName'); page.keyboard.type('shell', delay=30)
            page.keyboard.press('Enter')
            assert page.evaluate("() => JL()") == 'en'
            card = page.inner_text('#lookupCard')
            assert 'Shelleya' in card and 'Shelleyu' in card and '-ay, -ey, -oy' in card, card[:300]
            page.fill('#searchName', 'Xyzowski'); page.keyboard.press('Enter')
            assert 'Nie ma nazwiska' in page.inner_text('#lookupCard')
            assert page.locator('#goPropose').count() == 1, 'brak przycisku zgłoszenia'
            # formularz z podstawionym adresem: dane trafiają do POST
            sent = []
            ctx = browser.new_context(); pg2 = ctx.new_page()
            pg2.route('https://script.google.com/macros/**', lambda route: (sent.append(route.request.post_data), route.fulfill(status=200, body='ok')))
            pg2.goto(base); pg2.wait_for_selector('#main .panel')
            pg2.click('.langswitch button[data-jl=en]')
            pg2.evaluate("() => start('dictionary')")
            pg2.fill('#searchName', 'Lovecraft'); pg2.press('#searchName', 'Enter')
            pg2.click('#goPropose')
            assert pg2.input_value('#pLast') == 'Lovecraft'
            pg2.fill('#pFirst', 'Howard'); pg2.fill('#pWork', 'Zew Cthulhu')
            pg2.click('#propForm button[type=submit]')
            pg2.wait_for_selector('#propMsg p')
            assert 'Dziękujemy' in pg2.inner_text('#propMsg'), pg2.inner_text('#propMsg')
            import json as _j
            d = _j.loads(sent[0])
            assert d['lang'] == 'en' and d['kind'] == 'name' and d['first'] == 'Howard' and d['last'] == 'Lovecraft' and d['work'] == 'Zew Cthulhu', d
            pg2.evaluate("() => start('propose')")
            pg2.check('input[name=kind][value=title]')
            pg2.click('#propForm button[type=submit]')
            assert 'Wpisz tytuł' in pg2.inner_text('#propMsg') and len(sent) == 1
            ctx.close()
            return 'cam → Camus; karta: 5 przypadków z pytaniami, zasada i źródło; shell → Shelley (przełącza na angielskie); nazwisko spoza bazy → komunikat; formularz: POST {lang, kind, first, last, work}, walidacja tytułu'
        t20()

        @check('T21', 'Nawigacja: Wstecz przeglądarki, odświeżenie, wyjście z testu działu; jeden wspólny poziom')
        def t21():
            fresh(page, base, view=None)
            assert page.evaluate("() => level()") == 'lo' and not page.locator('#level').is_visible()
            set_lang(page, 'en')
            page.click('#nav button[data-view=learn]')
            page.locator('#rule-en_ay button', has_text='Test działu').click()
            assert page.evaluate("() => view") == 'unit' and page.url.endswith('#test-en_ay'), page.url
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => [view, unitType]") == ['unit', 'en_ay'], 'odświeżenie zgubiło test'
            page.click('#exitBtn'); page.wait_for_timeout(300)
            assert page.evaluate("() => view") != 'unit', 'Przerwij test nie działa'
            page.locator('#nav button[data-view=train]').click()
            page.locator('#nav button[data-view=dictionary]').click()
            page.go_back(); page.wait_for_timeout(300)
            assert page.evaluate("() => view") == 'train', page.evaluate("() => view")
            page.go_back(); page.wait_for_timeout(300)
            v1 = page.evaluate("() => view")
            page.go_forward(); page.wait_for_timeout(300)
            assert page.evaluate("() => view") == 'train'
            return 'test działu z Reguł → #test-en_ay; odświeżenie zostaje w teście; „Przerwij test” wraca; Wstecz/Dalej przeglądarki przełączają sekcje (%s ↔ train); poziom wspólny (lo), wybór ścieżki ukryty' % v1
        t21()

        @check('T22', 'Moduł niemiecki: przełącznik, barwy, mapa, odpowiedź, Odmień, odsyłacze reguł')
        def t22():
            fresh(page, base, view=None)
            set_lang(page, 'de')
            assert page.evaluate("() => document.documentElement.dataset.lang") == 'de'
            bg = page.evaluate("() => getComputedStyle(document.querySelector('header')).backgroundColor")
            assert bg == 'rgb(17, 17, 17)', bg
            assert page.locator('.maprow').count() == 7
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            p = page.evaluate("() => queue[idx].p")
            assert p[1] == 'de', p
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Hegel'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Hegla' in card and 'Heglu' in card, card
            page.fill('#searchName', 'Murnau'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            go(page, 'learn')
            tw = page.locator('#rule-de_con .twin').all_inner_texts()
            assert len(tw) == page.evaluate("() => twins('de_con').length") >= 4, tw
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'de', 'język nie zapamiętany'
            n = page.evaluate("() => people.filter(p => p[1] === 'de').length")
            return '%d nazwisk DE; czarny nagłówek; 7 działów; poprawna odpowiedź przyjęta; Odmień: Hegel → Hegla, o Heglu; reguła de_con odsyła do pozostałych języków; język zapamiętany' % n
        t22()

        @check('T23', 'Nazwiska polskie: nawigacja obce/polskie, mapa, odpowiedź, liczba mnoga i warianty w Odmień')
        def t23():
            fresh(page, base, view=None)
            set_lang(page, 'de')
            page.click('.modsw button[data-grp=pl]'); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'pl'
            assert page.locator('.langswitch').is_hidden(), 'podprzełącznik języków obcych widoczny w module polskim'
            assert page.locator('.maprow').count() == 8
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'pl'
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Kozioł'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Koziołowie' in card and 'Kozłowi' in card and 'Koziole' in card, card
            page.fill('#searchName', 'Kościuszko'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Kościuszce' in page.locator('#lookupCard').inner_text()
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'pl', 'moduł nie zapamiętany'
            page.click('.modsw button[data-grp=obce]'); page.wait_for_selector('#main .panel')
            jl = page.evaluate("() => JL()")
            assert jl == 'de', 'powrót do obcych nie trafia na ostatni język: ' + jl
            n = page.evaluate("() => people.filter(p => p[1] === 'pl').length")
            return '%d nazwisk PL; 8 działów; poprawna odpowiedź przyjęta; Odmień: Kozioł (lm. Koziołowie, wariant Kozłowi), Kościuszko → o Kościuszce; moduł zapamiętany; powrót do obcych → %s' % (n, jl)
        t23()

        @check('T24', 'Imiona: moduł, mapa, wołacz w treningu, karta Odmień, połączenie imię + nazwisko')
        def t24():
            fresh(page, base, view=None)
            page.click('.modsw button[data-grp=imiona]'); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'im'
            assert page.locator('.langswitch button').all_inner_texts() == ['Polskie', 'Starożytne', 'Obce', 'Władcy i święci'], page.locator('.langswitch button').all_inner_texts()
            n_rules = page.locator('.maprow').count()
            assert n_rules == 13, n_rules
            assert 'imion' in page.title(), page.title()
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'im'
            assert page.evaluate("() => items().some(q => q.c[0] === 'W')"), 'brak pytań o wołacz'
            assert not page.evaluate("() => items().some(q => !q.correct)"), 'pytanie bez formy'
            page.evaluate("() => { const q = items().find(q => q.c[0] === 'W'); queue = [{...q, id: q.id + '|write', kind: 'write'}]; idx = 0; reset(); render(); }")
            assert page.evaluate("() => queue[idx].c[0]") == 'W'
            assert 'Dzień dobry,' in page.inner_text('#main')
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Piotr'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Piotrze' in card and 'Piotrowi' in card, card
            page.fill('#searchName', 'Maria Skłodowska'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Marii Skłodowskiej' in card, card
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'im'
            page.click('.modsw button[data-grp=pl]'); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'pl'
            assert not page.evaluate("() => items().some(q => q.c[0] === 'W')"), 'wołacz w nazwiskach'
            n = page.evaluate("() => people.filter(p => p[1] === 'im').length")
            return '%d imion; 13 działów; wołacz w treningu przyjęty; Odmień: Piotr → Piotrze, Maria Skłodowska → Marii Skłodowskiej; nazwiska bez wołacza' % n
        t24()

        @check('T25', 'Liczba mnoga: zadania lm. M. i lm. D. w nazwiskach polskich (wpisywanie i wybór), brak w innych modułach')
        def t25():
            fresh(page, base, view=None)
            page.click('.modsw button[data-grp=pl]'); page.wait_for_selector('#main .panel')
            page.click('#nav button[data-view=train]')
            n = page.evaluate("() => items().filter(q => q.c[0].endsWith(' lm')).length")
            assert n >= 160, n
            assert not page.evaluate("() => items().some(q => !q.correct)")
            set_mode(page, 'write')
            page.evaluate("() => { const q = items().find(q => q.p[0] === 'pl_kowalski' && q.c[0] === 'M lm'); queue = [{...q, id: q.id + '|write', kind: 'write'}]; idx = 0; reset(); render(); }")
            assert 'Przyszli państwo' in page.inner_text('#main')
            answer(page, 'Kowalscy')
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            page.evaluate("() => { const q = items().find(q => q.p[0] === 'pl_nowak' && q.c[0] === 'D lm'); queue = [{...q, id: q.id + '|write', kind: 'write'}]; idx = 0; reset(); render(); }")
            answer(page, 'Nowakowie')
            assert '✓' not in page.inner_text('#feedback'), 'zła forma przyjęta'
            opts = page.evaluate("() => { const q = items().find(q => q.p[0] === 'pl_nowak' && q.c[0] === 'D lm'); return choices({...q, kind: 'choice'}); }")
            assert 'Nowaków' in opts and len(set(opts)) == 4, opts
            page.click('.modsw button[data-grp=obce]'); page.wait_for_selector('#main .panel')
            for l in ('fr', 'en', 'de'):
                set_lang(page, l)
                assert not page.evaluate("() => items().some(q => q.c[0].endsWith(' lm'))"), l
            page.click('.modsw button[data-grp=imiona]'); page.wait_for_selector('#main .panel')
            assert not page.evaluate("() => items().some(q => q.c[0].endsWith(' lm'))"), 'im'
            return '%d zadań l. mn.; Kowalscy przyjęte, Nowakowie w D. odrzucone; wybór: %s' % (n, ' / '.join(opts))
        t25()

        @check('T26', 'Nazwiska włoskie i hiszpańskie: przełącznik, barwy, mapa, odpowiedź, Odmień, wyjątek Franco')
        def t26():
            fresh(page, base, view=None)
            set_lang(page, 'it')
            assert page.evaluate("() => JL()") == 'it'
            n_it = page.locator('.maprow').count()
            assert n_it == 7, n_it
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'it'
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Puccini'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Pucciniego' in page.locator('#lookupCard').inner_text()
            fresh(page, base, view=None)
            set_lang(page, 'es')
            bg = page.evaluate("() => getComputedStyle(document.querySelector('header')).backgroundColor")
            assert bg == 'rgb(170, 21, 27)', bg
            n_es = page.locator('.maprow').count()
            assert n_es == 7, n_es
            go(page, 'dictionary')
            page.fill('#searchName', 'Lorca'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Lorce' in page.locator('#lookupCard').inner_text()
            page.fill('#searchName', 'Franco'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Franca' not in card and 'Franco' in card, card
            tw = page.evaluate("() => twins('it_a')")
            assert 'es_a' in tw and 'pl_a' in tw, tw
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'es'
            n = page.evaluate("() => [people.filter(p => p[1] === 'it').length, people.filter(p => p[1] === 'es').length]")
            return 'IT %d, ES %d nazwisk; 7 + 7 działów; czerwony nagłówek ES; Puccini → Pucciniego, Lorca → o Lorce, Franco nieodmienne; odsyłacze it_a ↔ es_a, pl_a' % tuple(n)
        t26()

        @check('T27', 'Nazwiska rosyjskie i ukraińskie: przełącznik, barwy, mapa, odpowiedź, Odmień, przymiotnikowe na -y, -enko')
        def t27():
            fresh(page, base, view=None)
            set_lang(page, 'ru')
            assert page.evaluate("() => JL()") == 'ru'
            n_ru = page.locator('.maprow').count()
            assert n_ru == 9, n_ru
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'ru'
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Czechow'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Czechowie' in page.locator('#lookupCard').inner_text()
            page.fill('#searchName', 'Bezdomny'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Bezdomnego' in card and 'Bezdomnyego' not in card, card
            fresh(page, base, view=None)
            set_lang(page, 'uk')
            bg = page.evaluate("() => getComputedStyle(document.querySelector('header')).backgroundColor")
            assert bg == 'rgb(0, 87, 183)', bg
            n_uk = page.locator('.maprow').count()
            assert n_uk == 6, n_uk
            go(page, 'dictionary')
            page.fill('#searchName', 'Szewczenko'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Szewczence' in page.locator('#lookupCard').inner_text()
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'uk'
            n = page.evaluate("() => [people.filter(p => p[1] === 'ru').length, people.filter(p => p[1] === 'uk').length]")
            return 'RU %d, UK %d nazwisk; 9 + 6 działów; niebieski nagłówek UK; Czechow → o Czechowie, Bezdomny → Bezdomnego, Szewczenko → o Szewczence' % tuple(n)
        t27()

        @check('T28', 'Nazwiska węgierskie i czeskie: przełącznik, barwy, mapa, odpowiedź, Odmień, skróty języków na telefonie')
        def t28():
            fresh(page, base, view=None)
            set_lang(page, 'hu')
            assert page.evaluate("() => JL()") == 'hu'
            assert page.locator('.maprow').count() == 7, page.locator('.maprow').count()
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'hu'
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Petőfi'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Petőfiego' in page.locator('#lookupCard').inner_text()
            fresh(page, base, view=None)
            set_lang(page, 'cs')
            assert page.locator('.maprow').count() == 6
            go(page, 'dictionary')
            page.fill('#searchName', 'Čapek'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Čapku' in card, card
            page.set_viewport_size({'width': 375, 'height': 812})
            page.wait_for_timeout(200)
            short = page.evaluate("() => [...document.querySelectorAll('#langSub button, .langswitch button')].filter(b => b.offsetParent).map(b => [b.innerText.trim(), b.getAttribute('aria-label')])")
            page.set_viewport_size({'width': 1280, 'height': 800})
            assert any(s == 'czes.' and a == 'Czeskie' for s, a in short), short
            n = page.evaluate("() => [people.filter(p => p[1] === 'hu').length, people.filter(p => p[1] === 'cs').length]")
            return 'HU %d, CS %d nazwisk; 7 + 6 działów; Petőfi → Petőfiego, Čapek → o Čapku; telefon: skróty z pełną etykietą dostępności' % tuple(n)
        t28()

        @check('T29', 'Imiona starożytne: grupa Imiona, przełącznik, mapa, odpowiedź, wołacz, Odmień')
        def t29():
            fresh(page, base, view=None)
            page.click('.modsw button[data-grp=imiona]')
            page.wait_for_selector('#main .panel')
            set_lang(page, 'an')
            assert page.evaluate("() => JL()") == 'an'
            assert page.locator('.maprow').count() == 11, page.locator('.maprow').count()
            bg = page.evaluate("() => getComputedStyle(document.querySelector('header')).backgroundColor")
            assert bg == 'rgb(31, 26, 23)', bg
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'an'
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            go(page, 'dictionary')
            page.fill('#searchName', 'Antygona'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'Antygonie' in card and 'Antygono' in card, card
            page.fill('#searchName', 'Zeus'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'Zeusie' in page.locator('#lookupCard').inner_text()
            n = page.evaluate("() => people.filter(p => p[1] === 'an').length")
            return 'AN %d imion; 11 działów; ciemny nagłówek; Antygona → o Antygonie, Antygono!; Zeus → Zeusie' % n
        t29()

        @check('T30', 'Antroponimia 0.16: imiona obce, władcy i święci, nazwiska azjatyckie, skandynawskie, niderlandzkie')
        def t30():
            fresh(page, base, view=None)
            out = []
            for l, name, form, maps in (('io', 'Harry', 'Harry’ego', 10), ('wl', 'Ludwik XIV', 'Ludwiku XIV', 8),
                                        ('as', 'Murakami', 'Murakamiego', 7), ('sk', 'Ibsen', 'Ibsenie', 5),
                                        ('nl', 'van Gogh', 'van Goghu', 6)):
                page.evaluate("l => setJL(l)", l)
                go(page, 'progress')
                assert page.locator('.maprow').count() == maps, (l, page.locator('.maprow').count())
                go(page, 'dictionary')
                page.fill('#searchName', name); page.keyboard.press('Enter'); page.wait_for_timeout(300)
                card = page.locator('#lookupCard').inner_text()
                assert form in card, (l, card)
                out.append('%s → %s' % (name, form))
            page.evaluate("() => setJL('wl')")
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            assert page.evaluate("() => queue[idx].p[1]") == 'wl'
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            assert 'samą nazwę' in page.inner_text('#main') or 'samą nazwę' in page.inner_text('label[for=ans]')
            return '; '.join(out) + '; trening „Władcy i święci” — samą nazwę'
        t30()

        @check('T31', 'Nazwy geograficzne: grupa, zdania bez osoby, przyimek w/na, mieszkańcy i przymiotnik w Odmień')
        def t31():
            fresh(page, base, view=None)
            page.click('.modsw button[data-grp=geo]')
            page.wait_for_selector('#main .panel')
            assert page.evaluate("() => JL()") == 'tp'
            assert page.locator('.langswitch button').all_inner_texts() == ['Miejscowości polskie', 'Państwa i krainy', 'Miasta świata', 'Rzeki, góry, wyspy', 'Dzielnice, ulice, obiekty'], page.locator('.langswitch button').all_inner_texts()
            go(page, 'dictionary')
            page.fill('#searchName', 'Kielce'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            card = page.locator('#lookupCard').inner_text()
            assert 'w Kielcach' in card and 'Kielczanin' in card and 'kielecki' in card and 'mężczyzna' not in card, card
            set_lang(page, 'pa')
            go(page, 'dictionary')
            page.fill('#searchName', 'Węgry'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'na Węgrzech' in page.locator('#lookupCard').inner_text()
            page.click('#nav button[data-view=train]')
            set_mode(page, 'write')
            ctx = page.evaluate("() => { const q = queue.find(q => q.p[0] === 'pa_wegry' && q.j === 4) || {p: people.find(p => p[0] === 'pa_wegry'), j: 4, c: cases[4]}; return ctx(q) }")
            assert ctx == 'Byliśmy na', ctx
            assert page.locator('button.sex').count() == 0
            assert 'Rozmawiam z' not in page.inner_text('#main')
            answer(page, page.evaluate("() => solution(queue[idx])"))
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            set_lang(page, 'ms')
            go(page, 'dictionary')
            page.fill('#searchName', 'Monachium'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
            assert 'w Monachium' in page.locator('#lookupCard').inner_text()
            n = page.evaluate("() => people.filter(p => ['tp','pa','ms','ge','ob'].includes(p[1])).length")
            return '%d nazw geograficznych; Kielce → w Kielcach, Kielczanin, kielecki; Węgry → na Węgrzech (zdanie „Byliśmy na …”); Monachium → w Monachium' % n
        t31()

        @check('T32', 'Nazwy geograficzne: ćwiczenia gdzie?, mieszkaniec, mieszkanka, przymiotnik; przyimek i wielka litera')
        def t32():
            fresh(page, base, view=None)
            page.click('.modsw button[data-grp=geo]')
            page.wait_for_selector('#main .panel')
            open_settings(page)
            labels = page.locator('#caseFilters button').all_inner_texts()
            assert any(t.startswith('Gdzie?') for t in labels) and any(t.startswith('Przymiotnik') for t in labels), labels
            page.click('#nav button[data-view=train]')
            page.evaluate("() => { const q = items().find(q => q.p[0] === 'tp_kielce' && q.j === 8); queue = [{...q, id: q.id + '|write', kind: 'write'}]; idx = 0; reset(); render(); }")
            assert 'Byliśmy' in page.inner_text('#main .question')
            answer(page, 'Kielcach')
            assert 'przyimek' in page.inner_text('#feedback'), page.inner_text('#feedback')
            page.fill('#ans', 'na Kielcach'); page.press('#ans', 'Enter')
            assert 'Zmień przyimek' in page.inner_text('#feedback'), page.inner_text('#feedback')
            page.fill('#ans', 'w Kielcach'); page.press('#ans', 'Enter')
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            page.evaluate("() => { const q = items().find(q => q.p[0] === 'tp_kielce' && q.j === 9); queue = [{...q, id: q.id + '|write', kind: 'write'}]; idx = 0; reset(); render(); }")
            answer(page, 'kielczanin')
            assert 'wielką literą' in page.inner_text('#feedback'), page.inner_text('#feedback')
            page.fill('#ans', 'Kielczanin'); page.press('#ans', 'Enter')
            assert '✓' in page.inner_text('#feedback'), page.inner_text('#feedback')
            set_lang(page, 'pa')
            r = page.evaluate("() => { const q = items().find(q => q.p[0] === 'pa_wegry' && q.j === 9); return [q.correct, accept(q, 'węgier').ok, mistake(q, 'węgier')] }")
            assert r[0] == 'Węgier' and r[1] is False and 'wielką literą' in r[2], r
            set_lang(page, 'ob')
            r = page.evaluate("() => { const g = items().find(q => q.p[0] === 'ob_mokotow' && q.j === 8), w = items().find(q => q.p[0] === 'ob_wilanow' && q.j === 8); return [g.correct, accept(w, 'w Wilanowie').ok, accept(w, 'na Wilanowie').ok] }")
            assert r == ['na Mokotowie', True, True], r
            n = page.evaluate("() => people.filter(p => ['tp','pa','ms','ge','ob'].includes(p[1])).flatMap(geoItems).length")
            kinds = page.evaluate("() => { start('train'); return [...new Set(queue.filter(q => q.j >= 8).map(q => q.kind))] }")
            assert all(k in ('write', 'choice') for k in kinds), kinds
            return '%d zadań: w Kielcach (bez przyimka i z błędnym przyimkiem — komunikaty), Kielczanin i Węgier wielką literą (RJP 2026); na Mokotowie; w / na Wilanowie' % n
        t32()

        @check('T33', 'Parametry adresu wspólne z Gramma Logos: ?poziom, ?dzial, ?temat, ?zadania, ?widok')
        def t33():
            def opened(q):
                page.goto(base.rstrip('/') + '/?' + q)
                page.wait_for_selector('#main .panel')
                return page.evaluate("() => ({jl: JL(), view, level: level(), focus: focusType, lang: lang(), n: queue.length, types: [...new Set(queue.map(q => q.p[4]))], url: location.search + location.hash})")
            fresh(page, base, view=None)
            s = opened('dzial=en_ay')
            assert s['jl'] == 'en' and s['view'] == 'train' and s['types'] == ['en_ay'] and s['level'] == 'lo', s
            assert s['url'].startswith('?dzial=en_ay'), s
            page.reload(); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => [view, focusType]") == ['train', 'en_ay']
            s = opened('temat=tp_miasta_wojewodzkie&zadania=3')
            assert s['jl'] == 'tp' and s['lang'] == 'tp_miasta_wojewodzkie' and s['n'] == 3, s
            assert opened('poziom=sp78&dzial=en_ay')['level'] == 'sp' and opened('poziom=sp46')['level'] == 'sp'
            assert opened('poziom=pro')['level'] == 'adult' and opened('poziom=lo')['level'] == 'lo'
            s = opened('poziom=xyz&dzial=brak&temat=brak&zadania=abc')
            assert s['level'] == 'lo' and s['view'] == 'progress' and s['focus'] is None, s
            page.goto(base.rstrip('/') + '/?widok=tablica&dzial=en_ay')
            page.wait_for_selector('#main .question')
            size = page.evaluate("() => parseFloat(getComputedStyle(document.querySelector('#main .question')).fontSize)")
            assert page.evaluate("() => document.documentElement.dataset.widok") == 'tablica' and size >= 34, size
            assert not page.locator('.langswitch').is_visible() and not page.locator('#settings').is_visible()
            page.goto(base); page.wait_for_selector('#main .panel')
            assert page.evaluate("() => [level(), document.documentElement.dataset.widok || '']") == ['lo', '']
            return 'dzial=en_ay → trening typu en_ay (parametr zostaje w adresie, odświeżenie nie gubi działu); temat + zadania=3 → 3 zadania; poziom sp46/sp78 → sp, pro → adult; złe wartości pominięte; tablica: zadanie %dpx, bez przełączników i ustawień; bez parametrów: lo' % size
        t33()

        browser.close()


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    url = None
    if '--url' in sys.argv:
        url = sys.argv[sys.argv.index('--url') + 1]
    httpd = None
    if not url:
        httpd, url = serve()
    run_all(url, '--links' in sys.argv)
    if httpd:
        httpd.shutdown()
    for r in results:
        print('%s  %-6s %s — %s' % (r['wynik'], r['id'], r['test'], r['szczegoly']))
    failed = [r for r in results if r['wynik'] == 'FAIL']
    print('\n%d/%d zaliczonych' % (len(results) - len(failed), len(results)))
    if '--save' in sys.argv:
        os.makedirs(OUT, exist_ok=True)
        name = 'e2e_%s.json' % ('produkcja' if httpd is None else 'lokalnie')
        json.dump(results, open(os.path.join(OUT, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
