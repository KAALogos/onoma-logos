# Zgłoszenia nazwisk i tytułów

Formularz „Zaproponuj” (Reguły → Zaproponuj, oraz przycisk przy nazwisku spoza bazy w „Odmień”) wysyła zgłoszenie metodą POST pod adres z `window.ONOMA_SUBMIT_URL`. Bez tego adresu formularz jest ukryty.

Pola: `lang` (`fr`/`en`, według panelu), `kind` (`name` — osoba, `title` — tytuł), `first`, `last`, `work`, `workType`, `web` (pole-pułapka na automaty).

## Wdrożenie (Google Arkusz + Apps Script)

1. Utworzyć arkusz Google „ONOMA LOGOS — zgłoszenia”.
2. Rozszerzenia → Apps Script → wkleić `tools/zgloszenia_apps_script.gs` → zapisać.
3. Wdróż → Nowe wdrożenie → typ „Aplikacja internetowa”; wykonuj jako: ja; dostęp: każdy → Wdróż → zezwolić na dostęp do arkusza i poczty.
4. Skopiowany adres `…/exec` wpisać w `index.html` w `<head>`: `<script>window.ONOMA_SUBMIT_URL='…/exec'</script>`.

Każde zgłoszenie: nowy wiersz w arkuszu „Zgłoszenia” ze statusem „do zatwierdzenia” i e-mail do właściciela skryptu. Limit 200 zgłoszeń dziennie. Zatwierdzone pozycje trafiają do banku dopiero po weryfikacji źródłowej (CSV → `tools/build_data.py` → testy).
