/**
 * ONOMA LOGOS — przyjmowanie zgłoszeń (Google Apps Script, skrypt powiązany z arkuszem).
 *
 * Każde zgłoszenie z formularza „Zaproponuj” dopisuje wiersz do arkusza „Zgłoszenia”
 * ze statusem „do zatwierdzenia” i wysyła e-mail do właściciela skryptu.
 * Wdrożenie: docs/ZGLOSZENIA.md w repozytorium KAALogos/onoma-logos.
 */
const SHEET_NAME = 'Zgłoszenia';
const HEADER = ['Data', 'Język', 'Zgłoszenie', 'Imię', 'Nazwisko', 'Tytuł', 'Rodzaj dzieła', 'Status', 'Uwagi'];
const DAILY_LIMIT = 200;

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (d.web) return ok_();                       // pole-pułapka wypełnione: automat
    const clean = v => String(v || '').replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, 200);
    const row = [new Date(), d.lang === 'en' ? 'angielski' : 'francuski', d.kind === 'title' ? 'tytuł' : 'osoba',
                 clean(d.first), clean(d.last), clean(d.work), clean(d.workType), 'do zatwierdzenia', ''];
    if (!row[4] && !row[5]) return ok_();          // ani nazwiska, ani tytułu
    const props = PropertiesService.getScriptProperties();
    const today = Utilities.formatDate(new Date(), 'Europe/Warsaw', 'yyyy-MM-dd');
    const count = props.getProperty('day') === today ? Number(props.getProperty('count') || 0) : 0;
    if (count >= DAILY_LIMIT) return ok_();
    props.setProperties({ day: today, count: String(count + 1) });

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sh.getLastRow() === 0) sh.appendRow(HEADER);
    sh.appendRow(row);

    const what = row[2] === 'tytuł' ? (row[5] + (row[3] || row[4] ? ' — ' + [row[3], row[4]].join(' ').trim() : ''))
                                    : ([row[3], row[4]].join(' ').trim() + (row[5] ? ' (' + row[5] + ')' : ''));
    MailApp.sendEmail(Session.getEffectiveUser().getEmail(),
      'ONOMA LOGOS: nowe zgłoszenie (' + row[1] + ')',
      'Zgłoszenie: ' + row[2] + '\n' + what + '\nRodzaj dzieła: ' + row[6] +
      '\n\nLista do zatwierdzenia: ' + ss.getUrl());
    return ok_();
  } finally {
    lock.releaseLock();
  }
}

/** Uruchom raz z edytora, aby nadać uprawnienia (arkusz, poczta). */
function przygotuj() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
  if (sh.getLastRow() === 0) sh.appendRow(HEADER);
  MailApp.getRemainingDailyQuota();
}

function ok_() {
  return ContentService.createTextOutput('ok').setMimeType(ContentService.MimeType.TEXT);
}
