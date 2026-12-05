# Zgłoszenia nazwisk i tytułów

**Stan: wdrożone 05.12.2026** — arkusz „ONOMA LOGOS — zgłoszenia” na Dysku właściciela (konto szkolne), projekt Apps Script o tej samej nazwie, aplikacja internetowa (wykonuje: właściciel; dostęp: każdy). Adres w `index.html`. Zgłoszenie testowe 05.12: wiersz w arkuszu i e-mail — działa (pierwszy e-mail z tej usługi Gmail może trafić do spamu).

Formularz „Zaproponuj” (Reguły → Zaproponuj, oraz przycisk przy nazwisku spoza bazy w „Odmień”) wysyła zgłoszenie metodą POST pod adres z `window.ONOMA_SUBMIT_URL`. Bez tego adresu formularz jest ukryty.

Pola: `lang` (`fr`/`en`, według panelu), `kind` (`name` — osoba, `title` — tytuł), `first`, `last`, `work`, `workType`, `web` (pole-pułapka na automaty).

## Wdrożenie (Google Arkusz + Apps Script)

1. Utworzyć arkusz Google „ONOMA LOGOS — zgłoszenia”.
2. Rozszerzenia → Apps Script → wkleić `tools/zgloszenia_apps_script.gs` → zapisać.
3. Wdróż → Nowe wdrożenie → typ „Aplikacja internetowa”; wykonuj jako: ja; dostęp: każdy → Wdróż → zezwolić na dostęp do arkusza i poczty.
4. Skopiowany adres `…/exec` wpisać w `index.html` w `<head>`: `<script>window.ONOMA_SUBMIT_URL='…/exec'</script>`.

Każde zgłoszenie: nowy wiersz w arkuszu „Zgłoszenia” ze statusem „do zatwierdzenia” i e-mail do właściciela skryptu. Limit 200 zgłoszeń dziennie. Zatwierdzone pozycje trafiają do banku dopiero po weryfikacji źródłowej (CSV → `tools/build_data.py` → testy).
