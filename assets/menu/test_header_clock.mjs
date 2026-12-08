import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const menu = readFileSync(new URL('./index.html', import.meta.url), 'utf8');
assert.match(
  menu,
  /new Intl\.DateTimeFormat\(TIME_LOCALE, \{\s*timeZone: 'Europe\/Podgorica', weekday: 'long', hour: '2-digit', minute: '2-digit', hour12: false\s*\}\)/,
  'The video/menu page header must render weekday and exact Europe/Podgorica time.'
);
console.log('menu header clock test: PASS');
