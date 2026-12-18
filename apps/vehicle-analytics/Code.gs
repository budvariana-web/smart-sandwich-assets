var CONFIG = Object.freeze({
  ALLOWED_VEHICLES: ['vw-e-up-2014', 'smart-eq-cabrio-2019', 'smart-fortwo-cabrio-2009'],
  SESSION_MINUTES: 30
});

function doGet(e) {
  var p = (e && e.parameter) || {};
  var action = p.action || '';
  if (action === 'event') return json_(recordEvent_(p));
  if (action === 'count') return json_({ok: true, visits: countVisits_(cleanVehicle_(p.vehicle))});
  if (action === 'summary') return json_(summary_());
  return json_({ok: false, error: 'unsupported_action'});
}

function initialize() {
  ensureSheets_();
  var data = summary_();
  writeDashboard_(data);
  return data;
}

function recordEvent_(p) {
  var vehicle = cleanVehicle_(p.vehicle);
  var eventName = p.event === 'attentive' ? 'attentive' : 'visit';
  var visitor = cleanId_(p.visitor);
  var session = cleanId_(p.session);
  if (!vehicle || !visitor || !session) return {ok: false, error: 'invalid_event'};
  var sheet = ensureSheets_().events;
  sheet.appendRow([new Date(), vehicle, eventName, session, visitor, String(p.path || '').slice(0, 160), String(p.detail || '').slice(0, 120)]);
  writeDashboard_(summary_());
  return {ok: true, visits: countVisits_(vehicle)};
}

function ensureSheets_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var events = ss.getSheetByName('Events') || ss.insertSheet('Events');
  if (events.getLastRow() === 0) events.appendRow(['Timestamp','Vehicle slug','Event','Session ID','Visitor ID','Path','Details']);
  var dashboard = ss.getSheetByName('Dashboard') || ss.insertSheet('Dashboard');
  return {events: events, dashboard: dashboard};
}

function cleanVehicle_(value) {
  var v = String(value || '');
  return CONFIG.ALLOWED_VEHICLES.indexOf(v) >= 0 ? v : '';
}
function cleanId_(value) {
  var v = String(value || '');
  return /^[A-Za-z0-9_-]{12,100}$/.test(v) ? v : '';
}
function countVisits_(vehicle) {
  if (!vehicle) return 0;
  var values = ensureSheets_().events.getDataRange().getValues();
  var count = 0;
  for (var i = 1; i < values.length; i++) if (values[i][1] === vehicle && values[i][2] === 'visit') count++;
  return count;
}
function summary_() {
  var rows = ensureSheets_().events.getDataRange().getValues().slice(1);
  var grouped = {};
  rows.forEach(function(r) {
    var vehicle = r[1]; if (!vehicle) return;
    if (!grouped[vehicle]) grouped[vehicle] = {visits: 0, attentiveViews: 0, visitors: {}, visitDays: {}};
    var g = grouped[vehicle], visitor = String(r[4]), eventName = r[2], day = Utilities.formatDate(new Date(r[0]), 'Europe/Podgorica', 'yyyy-MM-dd');
    if (eventName === 'visit') { g.visits++; g.visitors[visitor] = true; if (!g.visitDays[visitor]) g.visitDays[visitor] = {}; g.visitDays[visitor][day] = true; }
    if (eventName === 'attentive') g.attentiveViews++;
  });
  var result = {};
  Object.keys(grouped).forEach(function(vehicle) {
    var g = grouped[vehicle], repeat = 0;
    Object.keys(g.visitDays).forEach(function(visitor) { if (Object.keys(g.visitDays[visitor]).length > 1) repeat++; });
    result[vehicle] = {visits: g.visits, attentiveViews: g.attentiveViews, uniqueVisitors: Object.keys(g.visitors).length, repeatVisitors: repeat};
  });
  return {ok: true, generatedAt: new Date().toISOString(), vehicles: result};
}
function writeDashboard_(data) {
  var dashboard = ensureSheets_().dashboard;
  var rows = [['Vehicle sales analytics'], ['Updated', data.generatedAt], [], ['Vehicle','Visits','Attentive views','Unique visitors','Repeat visitors']];
  CONFIG.ALLOWED_VEHICLES.forEach(function(vehicle) {
    var v = data.vehicles[vehicle] || {visits: 0, attentiveViews: 0, uniqueVisitors: 0, repeatVisitors: 0};
    rows.push([vehicle, v.visits, v.attentiveViews, v.uniqueVisitors, v.repeatVisitors]);
  });
  dashboard.clearContents();
  dashboard.getRange(1, 1, rows.length, 5).setValues(rows);
  dashboard.setFrozenRows(4);
}
function json_(value) { return ContentService.createTextOutput(JSON.stringify(value)).setMimeType(ContentService.MimeType.JSON); }
