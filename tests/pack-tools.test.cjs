// Language Gift — pack-tools tests (node tests/pack-tools.test.cjs)
'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const T = require('../locales/pack-tools.js');
const en = JSON.parse(fs.readFileSync(path.join(__dirname, '../locales/en.json'), 'utf8'));
const fa = JSON.parse(fs.readFileSync(path.join(__dirname, '../locales/fa.json'), 'utf8'));
let n = 0;
function ok(name, fn) { fn(); n++; console.log('ok -', name); }

ok('fa and en validate clean', () => {
  assert.strictEqual(T.validatePack(fa, en).ok, true);
  assert.strictEqual(T.validatePack(en, en).ok, true);
  assert.deepStrictEqual(T.validatePack(fa, en).missing, []);
});
ok('blank template validates with missing keys', () => {
  const t = T.blankTemplate(en);
  const res = T.validatePack(t, en);
  assert.strictEqual(res.ok, true);
  assert.ok(res.missing.length > 40);
  assert.strictEqual(t.meta.safetyReviewed, false);
  assert.strictEqual(t.quiz[0].correct, en.quiz[0].correct);
});
ok('partial pack falls back to English', () => {
  const p = T.blankTemplate(en);
  p.meta = { code: 'tr', name: 'Türkçe', dir: 'ltr', reviewed: false, safetyReviewed: false };
  p.ui.title = 'Dil Hediyesi';
  const merged = T.mergePack(p, en);
  assert.strictEqual(merged.ui.title, 'Dil Hediyesi');
  assert.strictEqual(merged.ui.intro, en.ui.intro);
  assert.strictEqual(merged.meta.dir, 'ltr');
});
ok('safety stays English until second-person review', () => {
  const p = T.blankTemplate(en);
  p.meta = { code: 'tr', name: 'Türkçe', dir: 'ltr', reviewed: false, safetyReviewed: false };
  p.safety.secrets = 'UNREVIEWED';
  assert.strictEqual(T.mergePack(p, en).safety.secrets, en.safety.secrets);
  p.meta.safetyReviewed = true;
  assert.strictEqual(T.mergePack(p, en).safety.secrets, 'UNREVIEWED');
});
ok('bad code and dir are rejected', () => {
  const p = T.blankTemplate(en);
  p.meta.code = 'not a code!';
  assert.strictEqual(T.validatePack(p, en).ok, false);
  const q = T.blankTemplate(en);
  q.meta.dir = 'sideways';
  assert.strictEqual(T.validatePack(q, en).ok, false);
});
ok('non-string values are rejected', () => {
  const p = T.blankTemplate(en);
  p.ui.title = 42;
  assert.strictEqual(T.validatePack(p, en).ok, false);
});
ok('escapeHtml neutralizes markup but keeps code/b', () => {
  assert.strictEqual(T.escapeHtml('<script>x</script>'), '&lt;script&gt;x&lt;/script&gt;');
  assert.strictEqual(T.escapeHtml('<b>ok</b>'), '<b>ok</b>');
});
console.log(n + ' pack-tools tests PASS');
