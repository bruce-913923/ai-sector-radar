const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const app = fs.readFileSync('market/app.js', 'utf8');
const box = {innerHTML: ''};
const ctx = {esc: v => String(v), store: {}, $: () => box};
vm.createContext(ctx);
vm.runInContext(app.slice(app.indexOf('/* ---------- regime ---------- */'), app.indexOf('/* ---------- radar ---------- */')), ctx);
const s = JSON.parse(fs.readFileSync('state/s-series.json','utf8'));
const fixture = Object.assign({},s,{as_of:'2026-12-17',active_stage:'S3',mode:'crash'});
const exact = ctx.sSeriesHtml(fixture,['2026-12-17']);
assert.match(exact,/策略空頭（崩跌模式）/);
assert.match(exact,/S1 未作用｜S2 未作用｜S3 作用中/);
assert.match(exact,/2026-12-17 收盤/);
assert.match(ctx.sSeriesHtml({...fixture,active_stage:null,mode:null}),/策略非空頭.*\n.*S1 未作用｜S2 未作用｜S3 未作用/);
assert.match(ctx.sSeriesHtml({...fixture,active_stage:'S1',mode:'normal'}),/S1 作用中｜S2 未作用｜S3 未作用/);
assert.match(ctx.sSeriesHtml({...fixture,active_stage:'S2',mode:'normal'}),/S1 未作用｜S2 作用中｜S3 未作用/);
assert.match(ctx.sSeriesHtml(fixture,['2026-12-18']),/本期待驗證.*\n.*上次驗證/);
for (const bad of [null,{...fixture,active_stage:['S2','S3']},{...fixture,mode:'partial'},{...fixture,active_stage:'S2'},{...fixture,as_of:'<script>'}]) {
  const html = ctx.sSeriesHtml(bad);
  assert.match(html,/狀態待驗證/);
  assert.doesNotMatch(html,/策略非空頭|<script>/);
}
const legacy = {regime:'Bear',risk_budget_cap:0.2,as_of:'2026-12-21',
  signals:{close:39520.69,ma10:37952.67,ma20:39105.44,ma60:43145.05},
  bear_phase:{confirmed_gate:true,current_setups:['S2','S3']}};
ctx.store.regime=legacy;
function banner(series, expected, warn) {
  ctx.store.sSeries = series;
  ctx.renderRegime();
  assert.match(box.innerHTML, expected);
  assert.equal(box.className, warn ? 'regime-bar warn' : 'regime-bar');
  assert.equal((box.innerHTML.match(/大盤環境/g) || []).length, 1);
  assert.doesNotMatch(box.innerHTML, /20%|建議最大持股|轉強機率要打折|槓桿/);
}
const flat = {...fixture,as_of:'2026-12-21',active_stage:null,mode:null};
banner(flat,/策略非空頭/,false);
assert.match(box.innerHTML,/S1 未作用｜S2 未作用｜S3 未作用/);
assert.match(box.innerHTML,/39,521.*站上 10 \/ 20 日均線/);
banner(null,/狀態待驗證/,false);
assert.doesNotMatch(box.innerHTML,/策略空頭|策略非空頭|S3 作用中/);
banner(fixture,/本期待驗證.*\n.*上次驗證：策略空頭（崩跌模式）/,false);
for (const stage of ['S1','S2','S3']) {
  ctx.store.regime = {...legacy,regime:'Strong Bull'};
  banner({...flat,active_stage:stage,mode:'normal'},new RegExp(stage+' 作用中'),true);
}
banner({...flat,active_stage:'S3',mode:'crash'},/策略空頭（崩跌模式）/,true);
banner({...flat,strategy_version:'unrecognized'},/狀態待驗證/,false);
ctx.store.regime = undefined;
ctx.store.cycle = {dates:['2026-12-21'],updated_at:'2026-12-22'};
banner(flat,/策略非空頭/,false);
ctx.store.cycle.dates.push('2026-12-22');
banner(flat,/本期待驗證/,false);
assert.ok(app.includes("sSeries: '../state/s-series.json'"));
console.log('S series UI: canonical-only, crash, normal, flat, stale, invalid and no fallback verified.');
