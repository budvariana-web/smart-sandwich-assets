import assert from 'node:assert/strict';
import { getBarStatus } from '../../assets/video-player/opening-hours.mjs';

const tz = 'Europe/Podgorica';
function at(iso) { return new Date(iso); }

let status = getBarStatus(at('2026-12-05T11:30:00Z'), tz); // Saturday, 12:30 local
assert.deepEqual(status, { kind:'opens', label:'До открытия осталось:', value:'00:30:00', nextOpen:'13:00' });

status = getBarStatus(at('2026-12-05T14:30:00Z'), tz); // Saturday, 15:30 local: continuous service
assert.deepEqual(status, { kind:'closes', label:'До закрытия осталось:', value:'05:30:00', nextOpen:'21:00' });

status = getBarStatus(at('2026-12-05T20:15:00Z'), tz); // Saturday, 21:15 local
assert.deepEqual(status, { kind:'opens', label:'До открытия осталось:', value:'15:45:00', nextOpen:'13:00' });

status = getBarStatus(at('2026-12-08T13:30:00Z'), tz); // Tuesday, 14:30 local: lunch period
assert.deepEqual(status, { kind:'break', label:'До перерыва осталось:', value:'00:30:00', nextOpen:'15:00' });

status = getBarStatus(at('2026-12-08T14:20:00Z'), tz); // Tuesday, 15:20 local lunch break
assert.deepEqual(status, { kind:'opens', label:'До открытия осталось:', value:'01:40:00', nextOpen:'17:00' });

status = getBarStatus(at('2026-12-07T12:00:00Z'), tz); // Monday, 13:00 local
assert.deepEqual(status, { kind:'opens', label:'До открытия осталось:', value:'22:00:00', nextOpen:'11:00' });
console.log('opening-hours tests: PASS');
