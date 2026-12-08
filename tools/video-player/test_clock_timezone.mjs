import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const player = readFileSync(new URL('../../video-player.html', import.meta.url), 'utf8');
assert.match(
  player,
  /new Intl\.DateTimeFormat\('ru-RU', \{ timeZone:'Europe\/Podgorica', weekday:'long', hour:'2-digit', minute:'2-digit', hour12:false \}\)/,
  'The visible clock must explicitly use Europe/Podgorica rather than the browser device timezone.'
);
console.log('clock timezone test: PASS');
