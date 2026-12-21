/**
 * Thiên Lộc Khang — order receiver (Google Apps Script, free)
 * ---------------------------------------------------------------
 * Receives orders from /shop/, appends them to the Google Sheet and emails you.
 *
 * SETUP (5 minutes, once):
 * 1. Open the sheet "Thiên Lộc Khang — Đơn hàng online" in Google Drive.
 * 2. Menu Extensions → Apps Script. Delete the sample code, paste this whole file, click Save.
 * 3. Click Deploy → New deployment → gear icon → "Web app".
 *      Execute as: Me      Who has access: Anyone
 *    Click Deploy, allow the permissions Google asks for, and copy the "Web app URL" (ends in /exec).
 * 4. Paste that URL into public/assets/js/config.js → shop.orderEndpoint (or send it to Claude).
 *
 * WHATSAPP NOTIFICATION (free, via CallMeBot — optional):
 * a. On the phone with WhatsApp number 0983 050 104, follow the steps on
 *    callmebot.com → "Free WhatsApp API" (add their number to contacts and send the activation message).
 *    CallMeBot replies with your personal apikey.
 * b. In Apps Script: Project Settings (gear) → Script properties → Add property
 *      Property: CALLMEBOT_APIKEY     Value: <the apikey you received>
 *    (The key is kept there, not in this code, so it never ends up on the website.)
 * c. Run the function testWhatsApp once from the editor to check that a message arrives.
 * If you edit this code later: Deploy → Manage deployments → Edit → Version: New version → Deploy.
 */

var SHEET_ID     = '1kt1VoGE3U1CIFqQwV0T0lbg56RG-eKd5W8vjGD_6XLs';
var SHEET_NAME   = 'Đơn hàng';
var NOTIFY_EMAIL = 'linhnhk514@gmail.com';   // who gets an email for every new order ('' = no email)
var WHATSAPP_TO  = '84983050104';            // WhatsApp number for order alerts (international format, digits only)

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var d = JSON.parse(e.postData.contents || '{}');

    // Basic validation + spam guard
    if (d.website) return json_({ ok: true });                         // honeypot filled = bot
    if (!d.code || !d.name || !d.phone || !d.address) return json_({ ok: false, error: 'missing fields' });
    if (!/^(\+?84|0)\d{9,10}$/.test(String(d.phone))) return json_({ ok: false, error: 'bad phone' });

    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(SHEET_NAME);

    // Ignore a resubmission of the same order code
    var last = sh.getLastRow();
    if (last > 1) {
      var codes = sh.getRange(2, 2, last - 1, 1).getValues().map(function (r) { return r[0]; });
      if (codes.indexOf(d.code) !== -1) return json_({ ok: true, duplicate: true });
    }

    var row = [
      new Date(), clean_(d.code), 'Mới', clean_(d.name), "'" + clean_(d.phone), clean_(d.address),
      Number(d.qty1) || 0, Number(d.qty5) || 0, d.subtotal ? Number(d.subtotal) : 'Xác nhận khi gọi',
      d.payment === 'bank' ? 'Chuyển khoản' : 'COD', clean_(d.note), clean_(d.source)
    ];
    sh.appendRow(row);

    if (NOTIFY_EMAIL) {
      MailApp.sendEmail({
        to: NOTIFY_EMAIL,
        subject: '🛒 Đơn mới ' + d.code + ' — ' + clean_(d.name) + ' (' + (Number(d.qty1) || 0) + '×1kg, ' + (Number(d.qty5) || 0) + '×5kg)',
        body: [
          'Mã đơn: ' + d.code,
          'Khách: ' + clean_(d.name) + ' — ' + clean_(d.phone),
          'Địa chỉ: ' + clean_(d.address),
          'Túi 1 kg: ' + (Number(d.qty1) || 0) + '   Túi 5 kg: ' + (Number(d.qty5) || 0),
          'Tạm tính: ' + (d.subtotal ? Number(d.subtotal).toLocaleString('vi-VN') + ' ₫' : 'xác nhận khi gọi'),
          'Thanh toán: ' + (d.payment === 'bank' ? 'Chuyển khoản' : 'COD'),
          'Ghi chú: ' + (clean_(d.note) || '-'),
          '',
          'Xem tất cả đơn: https://docs.google.com/spreadsheets/d/' + SHEET_ID
        ].join('\n')
      });
    }
    notifyWhatsApp_([
      'Đơn mới ' + d.code,
      clean_(d.name) + ' - ' + clean_(d.phone),
      clean_(d.address),
      'Túi 1 kg: ' + (Number(d.qty1) || 0) + ', túi 5 kg: ' + (Number(d.qty5) || 0),
      'Thanh toán: ' + (d.payment === 'bank' ? 'Chuyển khoản' : 'COD'),
      d.note ? 'Ghi chú: ' + clean_(d.note) : ''
    ].filter(String).join('\n'));
    return json_({ ok: true });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

// WhatsApp alert through CallMeBot. Never blocks the order: a failure is only logged.
function notifyWhatsApp_(text) {
  var key = PropertiesService.getScriptProperties().getProperty('CALLMEBOT_APIKEY');
  if (!key || !WHATSAPP_TO) return;
  try {
    UrlFetchApp.fetch('https://api.callmebot.com/whatsapp.php?phone=' + WHATSAPP_TO +
      '&text=' + encodeURIComponent(text) + '&apikey=' + encodeURIComponent(key), { muteHttpExceptions: true });
  } catch (err) { console.log('WhatsApp alert failed: ' + err); }
}
function testWhatsApp() { notifyWhatsApp_('Thử thông báo đơn hàng từ website Thiên Lộc Khang'); }

function doGet() { return json_({ ok: true, service: 'TLK orders' }); }

// Stop spreadsheet formula injection and trim long input
function clean_(v) {
  v = String(v == null ? '' : v).slice(0, 500);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
