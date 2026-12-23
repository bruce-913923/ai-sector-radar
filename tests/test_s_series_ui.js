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

const scenarioState = {status:'non_bear',active:null,mode:null,asOf:'2026-12-23'};
const simulated = (date,reference) => ({date,reference,value_twd:800000000000,close:[[34000,38000,'無作用'],[38000.01,41000,'S3 待確認']]});
const scenario = {schema_version:1,benchmark:'TWII',strategy_version:'s-lock-v2',
  as_of:'2026-12-23',active_stage:null,mode:null,scenario_only:true,
  d1:simulated('2026-12-24',37500),
  paths:[36000,37500,39000].map(d1_close => ({d1_close,d1_result:'無作用',d2:simulated('2026-12-28',d1_close)})),
  confirm_after_d2:'2026-12-29'};
const scenarioHtml = ctx.sScenarioHtml(scenario,scenarioState,'2026-12-24');
assert.match(scenarioHtml,/D1｜2026-12-24/);
assert.match(scenarioHtml,/D2｜2026-12-28/);
assert.match(scenarioHtml,/S3 待確認/);
assert.match(scenarioHtml,/≥ 38,000.01/);
assert.doesNotMatch(scenarioHtml,/距參考/);
assert.match(scenarioHtml,/2026-12-29/);
assert.match(scenarioHtml,/條件試算，不是實際訊號/);
assert.match(ctx.sScenarioHtml(scenario,{...scenarioState,status:'stale'},'2026-12-24'),/情境待更新/);
assert.match(ctx.sScenarioHtml(scenario,scenarioState,'2026-12-24',true),/情境待更新/);
assert.match(ctx.sScenarioHtml(scenario,scenarioState,'2026-12-26'),/情境待更新/);
assert.match(ctx.sScenarioHtml({...scenario,as_of:'2026-12-22'},scenarioState,'2026-12-24'),/情境待更新/);
assert.match(ctx.sScenarioHtml({...scenario,d1:{...scenario.d1,close:[[0,1,'假資料']]}},scenarioState,'2026-12-24'),/情境待更新/);
assert.doesNotMatch(scenarioHtml,/策略空頭/);
console.log('Two-session scenario UI: conditional ranges, D2 paths, date, consistency and stale guards verified.');

const provisional = {...scenario,as_of:'2026-12-22',preview:{date:'2026-12-23',reference:37500,
  value_twd:800000000000,source:'twse-official-ohlc',result:'無作用'}};
const priorState = {...scenarioState,asOf:'2026-12-22',status:'stale',newest:'2026-12-23'};
const provisionalHtml = ctx.sScenarioHtml(provisional,priorState,'2026-12-23',true);
assert.match(provisionalHtml,/暫估｜正式成交額待公布/);
assert.match(provisionalHtml,/正式 S 狀態仍以 2026-12-22 為準/);
assert.match(provisionalHtml,/D1｜2026-12-24/);
assert.match(ctx.sScenarioHtml(provisional,scenarioState,'2026-12-23'),/情境待更新/);
assert.match(ctx.sScenarioHtml(provisional,{...priorState,newest:'2026-12-24'},'2026-12-24'),/情境待更新/);
assert.match(ctx.sScenarioHtml(provisional,priorState,'2026-12-24',true),/情境待更新/);
console.log('Preliminary scenario UI: visible while verified basis is older, never overwrites formal state.');

const allNo = (reference) => ({date:'2026-12-28',reference,value_twd:800000000000,close:[[33000,42500,'無作用']]});
const filteredCases = {...scenario,paths:[
  {d1_close:36000,d1_result:'無作用',d2:allNo(36000)},
  {d1_close:37500,d1_result:'S3 待確認',d2:{...allNo(37500),open_gate:37850,pending:'S3',close:[[33750,41250,'S3 確認作用']]}},
  {d1_close:39000,d1_result:'無作用',d2:{...allNo(39000),close:[[35100,37795.62,'S3 待確認'],[37795.63,42900,'無作用']]}}
]};
const focused = ctx.sScenarioHtml(filteredCases,scenarioState,'2026-12-24').split('D2｜')[1];
assert.doesNotMatch(focused,/36,000.00|:無作用|：無作用|41,250.00/);
assert.match(focused,/開盤須 ≤ 37,850.00/);
assert.match(focused,/≤ 37,795.62</);
assert.doesNotMatch(ctx.sScenarioHtml({...scenario,paths:[36000,37500,39000].map(d1_close=>({d1_close,d1_result:'無作用',d2:allNo(d1_close)}))},scenarioState,'2026-12-24'),/D2｜/);
const activeScenario = {...filteredCases,active_stage:'S3',mode:'crash',d1:{...scenario.d1,
  close:[[33000,38999.99,'S3 持續 崩跌模式'],[39000,41250,'S3 解除（收盤站上月線）']],
  high:[[37500,39999.99,'S3 持續 崩跌模式'],[40000,41250,'S3 解除（固定停損）']]},
  paths:filteredCases.paths.map((p,i) => i!==2?p:{...p,d2:{...p.d2,close:[[35100,40000,'S3 持續 崩跌模式'],[40000.01,42900,'S3 解除（收盤站上月線）']]}})};
const activeText = ctx.sScenarioHtml(activeScenario,{...scenarioState,status:'bear',active:'S3',mode:'crash'},'2026-12-24');
assert.match(activeText,/收盤 <b>≥ 39,000.00<\/b>：S3 解除/);
assert.match(activeText,/高點 <b>≥ 40,000.00<\/b>：S3 解除/);
assert.match(activeText,/≥ 40,000.01/);
assert.doesNotMatch(activeText,/無作用|持續 崩跌|試算至/);
console.log('D2 focus: non-trigger paths and ranges hidden, next-open gate preserved, active view unchanged.');

assert.doesNotMatch(focused,/距參考|37,850.00（/);
assert.doesNotMatch(ctx.sScenarioHtml(filteredCases,scenarioState,'2026-12-24').split('D2｜')[0],/距參考/);
console.log('D1 and D2 threshold suffixes are hidden while opening gates remain.');

const actionable = ctx.sScenarioHtml({...scenario,d1:{...scenario.d1,
  close:[[33000,36418.07,'S3 待確認'],[36418.08,40998.24,'無作用']]}},scenarioState,'2026-12-24');
assert.match(actionable,/收盤 <b>≤ 36,418.07<\/b>：S3 待確認/);
assert.doesNotMatch(actionable,/36,418.08|40,998.24|試算至|：無作用/);
const bounded = ctx.sScenarioHtml({...scenario,d1:{...scenario.d1,
  close:[[33000,34999.99,'無作用'],[35000,36418.07,'S3 待確認'],[36418.08,40998.24,'無作用']]}},scenarioState,'2026-12-24');
assert.match(bounded,/35,000.00～36,418.07/);
console.log('Only state changes are rendered; artificial bounds are hidden, true bounded triggers are retained.');
