# AI_ASIC：2026-10-05 創意現金流與先進封裝合約補充

創意H1營業現金流52.23546億元，高於淨利32.01497億元，但合約負債增加58.75835億元及應付款增加19.93199億元提供資金；存貨與進貨預付款增加分別消耗43.91627億與18.20848億元。正現金流包含客戶付款與履約時點差，不能單獨等同最終獲利品質或2027訂單鎖定。

公司已簽2026年7月至2035年12月先進封裝產能長約，保證金總額3,750萬美元，截至6/30已付1,250萬美元；退還依年度產能利用率，未達門檻可能不退。這是供給保障及利用率風險，不代表同額客戶收入，公開附註未列具體利用率門檻或客戶別晶圓數。

來源：[創意H1官方合併財報](https://www.guc-asic.com/upload/2026_07_30/8_202607301505036267hcvmS1.pdf)，2026-07-30，第5、7、21、24、36頁。現金流與保證金條件已逐頁視覺核對；英文譯本與中文原件若有差異，以中文原件為準。

H1基本加權平均股數134,011千股，稀釋134,262千股，實際基本／稀釋EPS23.89／23.85元。未來共識模型的股數仍未知，不假設相同。取得PPE現金支出8.48752億元，無形資產3.01138億元另列，不視為晶圓廠擴產。

本次補上供應保障與負擔的雙面證據；AI_ASIC-gap-03及估值待辦維持部分完成，新增長約利用率／保證金監測，下一次隨10/29報告查核。不得把合約負債、預付款或供應端合約寫成全部可認列的2027收入。

---

# AI_ASIC：2026-10-05 當期收入與量產獲利驗證

創意10/5官方公布9月營收71.45236億元，年增97.8%、較8月增加22.35%；7–9月合計187.545億元，較4–6月138.96558億元增加34.96%。季度營收由月營收加總，尚非Q3獲利公告；不能直接歸因HBM4E，也不代表EPS同步增長。

來源：[創意公司月營收及行事曆](https://www.guc-asic.com/en/investor/financial)，10/5查核。Q3營收由7–9月加總；Q2比較分母也用4–6月加總。原7/17 EPS快照仍保留，未由營收推算新EPS。

世芯8/26官方原文已重新取得：Q2收入2.417億美元、毛利0.842億、淨利0.518億，營收年減18.7%但淨利年增20.7%；5月起北美3nm加速器交付，公司當時預期延續Q3。3nm／2nm占收入47%、北美地區占51%，都不是單一客戶或AI專案占比。

來源：[世芯8/26季度公告](https://www.alchip.com/public/index.php/tw/Newsroom/Alchip_2026_Q2_financial_results)，10/5直接取得正文；這是官方新聞稿，不稱合併財報PDF已取得。

## 對未來展望的意義
創意收入規模上升，但須等待10/29 17:30（台北時間，官方暫定行事曆）Q3毛利額、費用、EPS與現金流，驗證量產收入能否轉為獲利。9/22 HBM4E設計採用與當期整體收入不可互相代證；2027專案晶圓量仍缺足夠證據。聯發科既有指引與獨立公司分析保留，本次未重新查核其資料。

## 待辦與反證
AI_ASIC-gap-01與gap-03本次均部分完成、仍進行中；原HBM4E監測保持waiting_event。EPS因果節點改為Partial，避免把查到法人預估視為未來獲利已確認。下一驗證重點是收入與毛利額、EPS是否同向，以及專案延期／取消或組合惡化。下方為歷史研究，舊市場日期與曾受阻描述不得當目前狀態。

---

# AI_ASIC — Active Theme Research

- Theme ID: `AI_ASIC`
- As of: 2026-09-29
- Market status: Accelerating
- Thesis status: Thesis Strengthening
- Repository state: `state/active-themes.json` rank 3
- Source of truth: GitHub repository `bruce-913923/ai-sector-radar`

## Current thesis

CSP / hyperscaler 自研 AI ASIC 持續由設計、tape-out 走向量產，形成 NVIDIA GPU 之外的第二條算力成長曲線。對台灣設計服務公司而言，真正需要驗證的不是「ASIC 題材是否存在」，而是專案能否由 NRE / design win 穩定轉成 wafer volume、量產營收與 EPS；同時必須分辨量產 revenue mix 對毛利率的稀釋效果。

## Causal chain

| Stage | Status | Current evidence |
|---|---|---|
| CSP self-designed ASIC demand | Confirmed | Hyperscaler custom silicon demand remains strong; 世芯明確指出北美 AI design demand 強勁，創意新一代 HBM4E IP 已獲客戶 AI ASIC 採用。 |
| Tape-out / qualification | Confirmed | 世芯 3nm AI accelerator 已進入量產；2nm accelerator NRE / tape-out pipeline持續；創意 2nm N2P HBM4E PHY/Controller 已 design-ready 並完成 tape-out。 |
| Mass production / wafer volume | Confirmed | 世芯北美 3nm accelerator 自 2026-05 開始出貨，Q2 持續放量；2026-07、08 月營收大幅年增。 |
| NRE + production revenue | Confirmed | 世芯 Q2 revenue USD 241.7m，較 Q1 USD 132.4m 大增；3nm/2nm 占 Q2 revenue 47%。 |
| Margin / operating leverage | Partial | Q2 gross profit與 net income改善，但量產 revenue mix 使毛利率低於以 NRE 為主的 Q1；營收成長不應直接外推成毛利率同步上升。 |
| EPS | Confirmed | 世芯 2026 EPS FactSet 中位數由 138.85 上修至 139.83。 |
| Market expectations | Confirmed | `state/market-theme-map.json` 將 AI_ASIC 列為 Accelerating，RS 90.32、momentum 77.42，但 breadth 僅 50%。 |
| Valuation / expectation risk | Partial | 市場已高度認知 2027 ASIC 成長；需靠量產節奏、客戶新增與 EPS revision 繼續驗證。 |

## Company evidence

### 世芯-KY 3661 — Leader

- 2026Q2 revenue USD 241.7m，較 Q1 USD 132.4m 大幅增加。
- Q2 gross profit USD 84.2m，較 Q1 USD 66.4m 增加 26.8%；net income USD 51.8m，較 Q1 USD 45.1m 增加 14.9%。
- Q2 3nm/2nm revenue mix 已達 47%，5nm/7nm 另占 40%。
- 北美 3nm accelerator 自 2026-05 開始出貨，公司表示預計持續放量至 Q3。
- 2026-08 revenue NT$8.776bn，YoY +273.61%；7 月亦年增 181.78%，顯示量產收入已開始實際反映。
- 2026-09 公司公開展示 3nm designs in production、2nm designs in development，先進節點執行能力仍在擴張。

### 創意 3443 — High Beta

- 2026-09-22 正式宣布 2nm N2P、16Gbps HBM4E PHY + Controller IP 已完成設計定案，並已獲客戶 AI ASIC 採用。
- HBM4E PHY 已在 TSMC CoWoS-L 上 tape-out；相較既有 N3P 12Gbps HBM4 IP，代表下一代 AI ASIC 的記憶體介面與先進封裝技術路線持續升級。
- 此證據屬於 **design win / technology adoption confirmation**，尚不能直接等同量產 wafer volume 或 2027 revenue 已鎖定。
- 可取得的最近 FactSet 2026 EPS consensus pair 為 2026-07-17 的 47.59 -> 48.02；截至本次研究未找到同等可靠且更新日期更近的 consensus pair，因此不把舊數字當成最新 revision。

## Margin bridge: a key distinction

世芯 Q2 的數字顯示 ASIC 量產模式的核心特性：

- Q1 gross margin 約 50.2%（66.4 / 132.4），公司亦稱 Q1 gross margin >50%，主要受有利 NRE mix 支持。
- Q2 gross margin 約 34.8%（84.2 / 241.7）。
- 但 Q2 gross profit仍由 USD 66.4m 升至 USD 84.2m，net income亦增加。

因此正確因果鏈是：

**量產 wafer volume -> revenue 大幅放大 -> gross margin % 可能因 production mix 下滑 -> gross profit / operating profit / EPS 仍可能因規模放大而上升。**

後續研究不能只看毛利率百分比，而要同時追 gross profit、operating profit、NRE / production mix 與 EPS。

## EPS revision log

| Company | Year | Previous | Current | Change | Source/date | Verification |
|---|---:|---:|---:|---:|---|---|
| 世芯-KY | 2026 | 138.85 | 139.83 | +0.71% | FactSet via Cnyes, 2026-09-21 | Confirmed |
| 世芯-KY | 2027 | — | 186.69 | — | FactSet via Cnyes, 2026-09-21 | Current level confirmed; no previous comparable value in same release |
| 創意 | 2026 | 47.59 | 48.02 | +0.90% | FactSet via Cnyes, 2026-07-17 | Confirmed historical pair; not fresh enough to represent current Sep revision |
| 創意 | 2026 current | — | — | — | No newer reliable consensus pair found in this run | Unconfirmed |

### 世芯 revision continuity

可驗證的 FactSet 2026 EPS 中位數：
- 2026-03-20: 129.50
- 2026-04-08: 130.48
- 2026-08-17: 133.98
- 2026-08-22: 138.85
- 2026-09-21: 139.83

中期趨勢仍是上修，但最近一次上修幅度已較前段溫和。

## Conflicting evidence / disconfirming checks

1. **專案時程風險是真實的。** 世芯 2026Q1 就曾因 tape-out milestone 延後而使當季 revenue 低於預期；先進 ASIC 的單一時程變動可顯著影響季度營收。
2. **量產會稀釋毛利率百分比。** Q2 進入 3nm production ramp 後，gross margin 約由 Q1 50% 降至 35%，不能把 revenue growth 直接等同 margin expansion。
3. **客戶集中度高。** 世芯 Q2 北美占 revenue 51%；大型專案集中使個別客戶或平台時程對營收影響放大。
4. **創意的最新技術突破仍主要是 design win。** HBM4E customer adoption 確認了技術地位，但尚缺可靠公開數據把它直接連到 2027 wafer volume / production revenue。
5. **breadth 只有 50%。** Repo market map 顯示資金與基本面認證並非所有 tracked names 同步，族群內分化值得保留。
6. **市場已提前交易 2027 成長。** 若量產延後、客戶專案取消、NRE轉量產不如預期，EPS revision 可能先於營收反轉。

## What changed vs previous state

這是 AI_ASIC 的第一份 longitudinal baseline。相較 registry 原始 thesis，新增的核心驗證是：

- 世芯 3nm ASIC 已從「預期量產」進入實際出貨與月營收放量；
- 3nm/2nm 已占世芯 Q2 revenue 47%，先進節點不再只是 NRE pipeline；
- 創意 2nm HBM4E IP 已由技術準備進入 AI ASIC 客戶採用；
- 世芯 2026 EPS consensus 繼續上修；
- 同時確認「量產放量會降低毛利率百分比」這項重要反證，避免把營收與 margin 錯誤線性外推。

## Thesis assessment

**Thesis Strengthening**

AI ASIC 的需求 -> tape-out -> production revenue -> EPS 因果鏈正在變得更實體化，尤其世芯已有量產與營收證據、創意已有下一代 IP customer adoption。但目前最需要追蹤的是 **專案時程、wafer volume、客戶集中度，以及 production mix 對 margin / EPS 的真實影響**，而不是只追題材或設計案數量。

## Next checks

- 世芯 9–12 月 revenue 是否延續 3nm accelerator ramp
- 3nm / 2nm revenue mix 與 production wafer volume
- 世芯 NRE vs production revenue mix
- gross profit / operating profit / EPS，而非只看 gross margin %
- 世芯 2026 / 2027 EPS consensus revision
- 創意 HBM4E customer adoption 是否出現量產時程 / wafer volume / revenue evidence
- 創意最新 2026 / 2027 EPS consensus
- 新增 CSP 客戶與客戶集中度變化
- tape-out / qualification delay 或 platform cancellation

## Sources

- GUC 2nm 16Gbps HBM4E IP, 2026-09-22: https://www.guc-asic.com/en/news/all/PR_20260922
- Alchip 2026Q2 financial results, 2026-08-26: https://www.alchip.com/public/index.php/tw/Newsroom/Alchip_2026_Q2_financial_results
- Alchip 2026Q1 financial results, 2026-05-27: https://www.alchip.com/en/Newsroom/Alchip_2026_Q1_financial_results
- Alchip AI Infra Summit 2026 update, 2026-09-14: https://www.alchip.com/en/Newsroom/Alchip_AI_Infra_Summit_2026
- 世芯 2026 EPS FactSet consensus, 2026-09-21: https://news.cnyes.com/news/id/6611574
- 世芯 FactSet revision history: https://www.cnyes.com/twstock/foreignrating.aspx?code=3661
- 創意 FactSet revision history: https://www.cnyes.com/twstock/foreignrating.aspx?code=3443

## Change log

### 2026-09-29
- Created initial AI ASIC research baseline.
- Confirmed 世芯 3nm accelerator transition into real production revenue.
- Confirmed 創意 2nm HBM4E IP customer adoption.
- Recorded 世芯 2026 EPS revision 138.85 -> 139.83 (+0.71%).
- Added production-mix gross-margin dilution and project timing as explicit disconfirming evidence.

### 2026-10-12
- batch2：世芯估值改waiting_event（官方股本86.31百萬股已核，大摩8/13三情境未反映6/30 GDR不採用）；AI_ASIC-2454估值同步EDGE_AI結論改waiting_event；gap-02確認資料中心ASIC列在Smart Edge內、無實績金額，改waiting_event。詳文末「2026-10-12 batch2」段與history/theme-research/2026-10-12-ai-asic-batch2-ext-3661val-2454sync-dcsplit.json。
- 更正（2026-10-12T02:33）：世芯候選三情境由大摩8/13版改為取代它的8/24版（2,465／5,888／6,880元＝11／26／30倍×2027e EPS 225.82，82百萬股），仍未反映GDR、不採用，狀態不變；詳history/theme-research/2026-10-12-ai-asic-3661-ms0824-correction.json。


## Forward outlook update — 2026-10-04

3nm量產延續與2nm新設計進展形成下一段成長機會；收入mix、tape-out及客戶集中使季度波動仍大。

- Horizon: 2026Q4–2027Q3
- Direction: Improving (research assessment, not price forecast)

- 創意2nm HBM4E IP已design-ready並獲客戶採用，但公告沒有量產營收時程；2027增量需客戶投片及交付驗證。
  - Type: 新產品／客戶採用; timing: 2026Q4–2027；量產時間未揭露; source date: 2026-09-22; source: https://www.guc-asic.com/en/news/all/PR_20260922
- 世芯3nm加速器5月開始交付並預期延續Q3；此歷史指引是後續月營收基準，不能直接保證Q4或2027成長。
  - Type: 法說指引／出貨; timing: 2026Q4–2027，待後續指引; source date: 2026-08-26; source: https://www.alchip.com/public/index.php/tw/Newsroom/Alchip_2026_Q2_financial_results

### Change log
- Added source-dated forward outlook; existing causal-chain confidence and unresolved questions retained. This is not completion of all fundamental/EPS gaps.


## 2026-10-04 公司別證據與展望

三家分屬設計服務／量產供應與平台型客製晶片。創意Q2量產占比高、收入季增21%但毛利額季減4%，顯示設計案結構與量產成本決定獲利；世芯3nm專案延續仍要看時程；聯發科Q4首ASIC生產與2026資料中心逾20億美元為公司指引，2027市占目標不是保證收入。不能用三家名目EPS高低排名，也不能將設計採用當2027量產訂單。

### 世芯-KY 3661
9/21中位數預估2027 EPS186.69元較2026年139.83元成長約33.5%；3nm量產後續延續與2nm案時程仍需逐項驗收
- 既有官方底稿Q2收入2.417億美元、Q1為1.324億美元；金額為美元，不轉寫成台幣。原文全文本次取回失敗，未新增未核實EPS
- EPS預估（2026／2027／2028）：139.83／186.69／260.93；來源日2026-09-21。名目值不作公司優劣排名。
- 風險：量產帶動收入卻可能稀釋毛利率；客戶／專案集中及設計時程仍會造成季度波動
- 下一步：三年度EPS直接來源已補，Q2原件重取及最新毛利／專案驗證仍待完成
- 來源：2026-09-21 https://gfe-desktop.cnyes.com/news/id/6611574?exp=a

### 創意 3443
7/17預估2027 EPS92.64元為舊快照；先進製程設計及量產是成長路徑，但Q2產品組合已使收入增加而利潤率下降
- Q2收入138.96億元，其中NRE/IP23.10億、量產服務115.86億；毛利率21.5%低於Q1的27.2%，EPS11.61低於12.28
- EPS預估（2026／2027／2028）：48.02／92.64／145.31；來源日2026-07-17。名目值不作公司優劣排名。
- 風險：營收季增21%，毛利額卻季減4%、營益季減8%；不能把量產放大直接推成EPS上修。7月共識需刷新
- 下一步：兩種收入及財務轉換已補，最新年度預估與2027專案量仍需核對
- 來源：2026-07-30 https://www.guc-asic.com/upload/2026_07_30/8_20260730150614vk7g0sPpn4.pdf；2026-07-17 https://news.cnyes.com/news/print/6537924；10/4查閱，發布日未知 https://www.guc-asic.com/en/investor/financial

### 聯發科 2454
8/4中位數2027 EPS138.81元高於2026年68.57元，成長重點包括資料中心ASIC，不能把此全公司增幅歸於Genio或邊緣AI
- Q2 TIFRS EPS15.28、毛利率46.2%、營益228.68億元；營益年減22.2%、淨利年減12.3%。調整後EPS15.71另列，不混用
- EPS預估（2026／2027／2028）：68.57／138.81／270.42；來源日2026-08-04。名目值不作公司優劣排名。
- 風險：10/4官網產品供應狀態仍將Genio Pro5100列工程樣品；Genio360／420為商用。3月Q3量產目標、9月已推出宣傳不能單獨證實大量付費出貨；首ASIC Q4生產、第二ASIC2028量產仍需交付／封裝良率驗證；手機疲弱及研發費用抵銷部分新業務成長
- 下一步：官方指引／實績與三年度EPS已補，Genio商用、ASIC收入實現及合理估值仍需驗證
- 來源：2026-07-31 https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q2/Press%20Release.pdf；2026-07-31 https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q2/Transcript.pdf；10/4查閱，發布日未知 https://www.mediatek.com/iot-longevity；2026-08-04 https://m.cnyes.com/news/id/6557957





## 2026-10-05 估值參照補充（非合理價）

行情固定為2026-10-02，取自既有GitHub Actions結果：https://github.com/bruce-913923/ai-sector-radar/blob/ed9a5f8ca5eb3d00d2733b7363580b7c237fe80c/state/priority-candidates.json

| 公司 | 收盤（元） | 2027 EPS（元） | 預估日期 | 參考本益比 | 預估來源 |
| --- | ---: | ---: | --- | ---: | --- |
| 世芯-KY 3661 | 3810 | 186.69 | 2026-09-21 | 20.41 | https://gfe-desktop.cnyes.com/news/id/6611574?exp=a |
| 創意 3443 | 7900 | 92.64 | 2026-07-17 | 85.28 | https://news.cnyes.com/news/print/6537924 |
| 聯發科 2454 | 4950 | 138.81 | 2026-08-04 | 35.66 | https://m.cnyes.com/news/id/6557957 |

以上為收盤÷來源EPS的條件式計算，並非可直接使用的合理倍數或目標價。估計日期不同，不拿名目EPS或倍數直接排名；預估股本、經常性獲利、歷史／同業倍數與完整情境仍須補。沒有調整正式推薦門檻、行情或大盤分類。


## 2026-10-05 公司分工與資金投入查核

- 3661：北美客戶3nm加速器5月開始交付，是直接ASIC商業連結；3nm／2nm製程占比與北美地區占比都不是單一AI客戶收入。 [來源](https://www.alchip.com/public/index.php/tw/Newsroom/Alchip_2026_Q2_financial_results)（2026-08-26）
- 3443：HBM4E PHY／控制器IP已設計就緒並獲AI ASIC客戶採用，N2P PHY完成CoWoS-L投片；不等於該產品已大量認列營收。 [來源](https://www.guc-asic.com/en/news/all/PR_20260922)（2026-09-22）
- 2454：公司明示與大型美國CSP合作開發AI加速器ASIC；首款Q4生產及2026資料中心收入超過20億美元仍是當時指引，不能與手機／智慧裝置收入混用。 [來源](https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q2/Transcript.pdf)（2026-07-31）

聯發科7/31法說另揭露50億美元彈性融資預算，用於供應鏈產能與AI ASIC至系統／平台擴張；這是核准融資框架，並非已舉債、已支出或客戶收入。Q2營運現金流242.51億元轉正，但存貨天數102天高於Q1的87天，仍須追投入回收。 [法說逐字稿](https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q2/Transcript.pdf)；[季度財務新聞稿](https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q2/Press%20Release.pdf)

世芯8/26全文已成功讀取，原擷取阻礙解除；不代表未來營收或估值問題解決。下一期需驗證投片、認列、資本承諾及收款，事件日期未知。


## 2026-10-07 創意預估更新與族群分化查核

創意10/6三年度EPS中位數更新為52.79／119.09／192.36元；2026同頁前值50.99，修正+3.53%。其餘年度沒有同頁前值，不計跨版本修正。

10/6 FactSet中位數2026／2027／2028 EPS52.79／119.09／192.36元，2027相對2026約增125.6%，但2027高低值332.14／87.19差距大。量產收入與產品組合必須支撐此增長，不能將營收創高直接等同毛利率改善。

10/6共識2027 EPS最低87.19、最高332.14元，中位數119.09、平均136.48，顯示分歧；各年度樣本不同／股數未核。來源歷史獲利表將百萬級數字列成EPS，未採用該歷史區塊，也未自行修正其數字。

既有10/6行情顯示近5日相對大盤：世芯+8.83、創意+1.08、聯發科-4.40個百分點；月線乖離分別11.70%、16.27%、1.83%。三家2027 EPS來源日期不同，這只能證明價格分化，不能直接判定專案變差、擁擠或資金輪動是原因。

參照表（股價來自既有10/6 GitHub Actions結果，未重跑行情）：
- 世芯-KY：收盤4180元，2027 EPS186.69元（2026-09-21），條件式本益比22.39倍
- 創意：收盤8375元，2027 EPS119.09元（2026-10-06），條件式本益比70.32倍
- 聯發科：收盤4920元，2027 EPS138.81元（2026-08-04），條件式本益比35.44倍

7/17創意舊EPS48.02／92.64／145.31保存在既有底稿與本次snapshot。新頁目標價6494元未採作自有合理價；不同日期EPS不能直接比較高低或說明股價因果。

來源：
- 2026-10-06 https://gfemobile.cnyes.com/news/id/6623178
- 2026-10-06 https://github.com/bruce-913923/ai-sector-radar/blob/e878561ff23a9721a9a1e5e7ef60f6c11cd3064b/state/priority-candidates.json

AI_ASIC-gap-04及創意估值待辦仍部分完成；下一步為同版本預估股數、專案基本面變動及價格反應的證據對齊。


## 2026-10-07 聯發科融資與潛在股本

聯發科不應停留在7/31的50億美元融資框架：8/31發行文件已列39億美元零息可轉債，初始轉換價4,513.75元、固定匯率31.643，轉換期自12/9開始。依初始條件全數轉換約增加2,734.04萬股，屬條件式潛在股數，不能算成10月已發行新股或直接扣減EPS。

NVIDIA 8/31官方公告確認35億美元可轉債投資，合作涵蓋NVLink Fusion、邊緣運算及車用；資金與合作不等客戶新增訂單或ASIC收入。發行文件用途為外幣購料，後續需查交割、實際支用及年度稀釋EPS。

- SGX發行文件：https://links.sgx.com/FileOpen/MediaTek%20Inc.%20-%20Final%20Offering%20Circular%20dated%2031%20August%202026.ashx?App=Prospectus&FileID=70978
- NVIDIA官方公告：https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-MediaTek-Deepen-Long-Standing-Partnership-to-Build-AI-Edge-to-Cloud-Computing-Platforms/default.aspx

保留7/31指引作歷史基準；後續8/31條件已具體化，不再只停在融資預算。尚未取得交割收據與季度稀釋分母，不冒稱全數已轉股。

### 三家公司估值口徑

三家ASIC估值不可只比名目EPS：聯發科MS候選採剩餘收益法、股權成本9.2%；世芯麥格里採2028 EPS×26倍並因客戶集中度調低倍數；創意大和仍用未來四季×63倍、等待季報再更新。估值年度、分母與模型版本各異，不把外部目標拼成同一合理價區間。

- https://www.oilgoldalpha.com/report-file?path=reports%2Fforeign%2F2454_MS_20260930.pdf；原始發布日待核，索引 2026-09-30
- https://www.oilgoldalpha.com/report-file?path=reports%2Fforeign%2F3661_Macquarie_20260919.pdf；原始發布日待核，索引 2026-09-19
- https://www.oilgoldalpha.com/report-file?path=reports%2Fforeign%2F3443_Daiwa_20261005.pdf；原始發布日待核，索引 2026-10-05

世芯外部6784≈2028 EPS260.9×26；創意5125採未來四季63倍，與當頁股價8600矛盾的買進標籤不作上漲空間依據。聯發科殘餘收益模型欠完整橋接，不自行乘倍數湊目標。


## 2026-10-07 原稿首頁日期核對與現行限制

- 3661：原稿印刷日期／時間「18 September 2026」，原印日期2026-09-18；未列發布時間，不補造時點。索引日期2026-09-19另列。來源：https://www.oilgoldalpha.com/report-file?path=reports%2Fforeign%2F3661_Macquarie_20260919.pdf
- 3443：原稿印刷日期／時間「5 October 2026」，原印日期2026-10-05；未列發布時間，不補造時點。來源：https://www.oilgoldalpha.com/report-file?path=reports%2Fforeign%2F3443_Daiwa_20261005.pdf

本段取代先前「上述原稿發布日期未核」的當前限制；歷史查核紀錄保留。只完成來源首頁日期及文件範圍辨識，沒有把股數、估值、商業歸因或未來實績待辦直接結案。價格基準日、索引日、原稿發布日分開；基準預測版本不改。


## 2026-10-12 batch2：世芯估值股本、聯發科估值同步與資料中心ASIC拆分

範圍：AI_ASIC-3661-valuation-evidence、AI_ASIC-2454-valuation-evidence（與EDGE_AI-2454同步，EDGE_AI副本未修改）、AI_ASIC-gap-02。未使用9月月營收或未公布Q3財報；券商PDF均取自第三方轉載站oilgoldalpha（非券商官方入口）。三項都未結案，狀態改為waiting_event。標「推算」者為本站算術，不是公司或券商揭露。

### 世芯-KY 3661：官方股本已核，大摩三情境未反映GDR而不採用

| 項目 | 數值 | 出處 |
| --- | --- | --- |
| 已發行普通股（2026-06-30） | 86,205仟股（2025-12-31為81,284仟股） | 115Q2財報p.35 |
| H1股本增加來源 | GDR 4,000仟股（6/30掛牌，US$127.51／單位，募US$510.04m）、私募557仟股（5/15，每股4,239元）、認股權執行363,771股 | p.13–14、p.35–39 |
| Q2／H1基本加權 | 81,892／81,617仟股 | p.48 |
| Q2／H1稀釋加權 | 87,512／87,476仟股（認股權效果5,586仟股大於流通1,496,045股，口徑未說明） | p.39–40、p.48 |
| 基本EPS | Q2 20.01元、H1 37.57元 | p.10、p.48 |
| 最新已發行 | 86,305,114股（8/14、9/11、10/10一致） | MOPS 8/18、9/17重訊；TWSE OpenAPI 10/10 |
| 未用授權 | 私募上限2,000仟股（5/26起一年）、新認股權200,000股 | p.37；MOPS 5/8 |

大摩2026-08-24（Charlie Chan等，產業報告「AI Supply Chain: Google ASIC」；原印August 24, 2026 02:35 PM GMT；轉載站歸檔於3443代號）Risk Reward p.26，三情境都套同一2027e EPS 225.82元。**更正（2026-10-12T02:33）**：本段原列大摩8/13版（2,130／5,088／5,950元＝12／28／33倍×2027e EPS 181.22，剩餘收益表421,230百萬元÷83百萬股＝5,075元，模型81百萬股；8/14維持）為唯一三情境，實已被8/24版取代，舊版保留於任務證據作歷史版本。

| 情境 | 價值（元） | 方法 | 原文假設摘要 | 相對10/8收盤4,345元（推算） |
| --- | ---: | --- | --- | ---: |
| 保守 | 2,465 | 11倍2027e | 專案缺終端需求、投片與量產遞延，客戶轉向台積電，GPU壓縮ASIC份額 | -43.27% |
| 基準 | 5,888 | 剩餘收益法（股權成本10.4%、中期成長12.5%、永續4%），隱含26倍 | 需求強勁下投片與量產穩定成長，中國客戶放緩由非中國需求抵銷 | +35.51% |
| 樂觀 | 6,880 | 30倍2027e | 3nm／2nm高知名度專案、產能確保、設計服務市占提升 | +58.34% |

- 重現：剩餘收益表487,532百萬元÷83百萬股＝5,874元（推算，原印5,888，差0.24%）；6,880／5,888／2,465÷225.82＝30.5／26.1／10.9倍（推算）。Evidence Agent報稱大摩8/27、9/11、10/8比較表仍列目標5,888元，未重印上下檔。
- 不採用理由：①模型2026–28e加權股數82百萬、股本813百萬元、發行新股0（2027e以短期借款50,000百萬元支應營運資金），未反映6/30 GDR與私募後86.31百萬股（約−5.0%）；②剩餘收益法用83百萬股且未計入約US$510m GDR現金；③大摩p.30揭露12個月內曾主辦或協辦世芯證券發行；④8/24後未重印上下檔。
- 本站股數敏感度（推算，不採用）：2027e淨利18,697百萬元÷86.31百萬股≈216.64元（−4.1%）；套11／26／30倍約2,383／5,633／6,499元。
- 其他券商只有單一目標：麥格理9/18 Outperform 6,784元（26倍2028E EPS 260.93，原30倍；隱含84.35百萬股，推算）、JPM 8/17 OW 6,750元（Jun-27，25倍未來12月）、UBS 8/14 Buy 6,600元（30倍2027E EPS 221.11）。不平均。
- 4,345元÷FactSet 2027中位數186.69元（9/21）＝23.27倍，僅條件式參照；行情來源 https://github.com/bruce-913923/ai-sector-radar/blob/a87323148146abf2a9e806f588c6c07085e7fb8e/state/priority-candidates.json（market_as_of 2026-10-08）。

### 聯發科 2454：估值與EDGE_AI同步

- 同步自EDGE_AI-2454-valuation-evidence（history/theme-research/2026-10-12-edge-ai-batch2-ext-2454-2395val-edgeai-revenue.json，commit d627435）：官方H1基本／稀釋加權1,592,690,268／1,596,059,674股，8月RSA後已發行1,604,952,613股；大摩9/28三情境3,150／6,188／8,500元（21倍／剩餘收益法隱含42倍／58倍×2027e EPS 146.97）可重現，但稀釋股數未含8/31 US$3.9bn CB約27.34百萬潛在股（推算，1.675%），資產負債表與現金流量表負債口徑不一致，且大摩為該CB唯一Initial Purchaser，不採用。UBS／GS／JPM／麥格理僅單一目標價。
- 10/12再查10/1–10/12轉載站與媒體，未見納入CB的新版具名三情境。AI_ASIC原有7筆證據與3筆歷史保留，狀態、結論與下次檢查（2026-10-19）與EDGE_AI一致。

### 聯發科資料中心ASIC拆分（gap-02）

| 項目 | 內容 | 出處 |
| --- | --- | --- |
| 報告群組 | 新興資料中心ASIC業務「目前列在Smart Edge Platforms內」 | SGX發行文件印刷頁1、54 |
| 營運部門 | 單一營運部門；收入細分只有商品／勞務、時點／隨時間 | 115Q2財報中文p.42、p.81 |
| Q2平台占比 | Mobile 41%、Smart Edge 53%、Power IC 6%（Q1為49／46／5） | Q2簡報slide 19 |
| Q2／H1資料中心或ASIC實績 | 未揭露（null） | 簡報、逐字稿、財報、發行文件 |
| 2026指引 | 資料中心營收逾20億美元（data center revenue，非ASIC-only；Power IC亦含資料中心產品） | 7/31逐字稿p.2、p.4、p.10 |
| 2027指引 | SAM 800億美元（僅加速器、不含HBM）、市占目標15–20%；無數字營收指引（800億×15–20%＝120–160億美元僅推算） | 逐字稿p.2、p.10–11 |
| 量產時程 | 首顆ASIC 2026Q4量產；第二顆2028（early 2028） | 逐字稿p.2–3、p.9 |
| 客戶 | 「a major US CSP customer」未具名；與數家客戶洽談；8/1–10/12官方未揭露新客戶 | 逐字稿p.2–3、p.11 |

- Q2 Smart Edge約807億元、Mobile約624億元（推算＝占比×152,183百萬元）；Smart Edge含連網、PC、車用、IoT、TV與客製服務，不能當ASIC收入。
- 財報勞務合約未履行履約義務13,804.5百萬元（上年同期2,148.2百萬元）未說明與ASIC關係，不當NRE或ASIC收入。
- 結論：可拆的只有指引層級；實績、2027數字指引與新客戶缺資料，不結案。

### 下一次檢查

- 2026-10-19：聯發科Q3法說日期與納入CB的券商三情境（2454估值、gap-02）。
- 2026-10-26：世芯具名券商新版三情境是否反映約86.31百萬股及GDR現金；世芯Q3財報日期公告後核9/30股數與認股權稀釋口徑。


## 2026-12-08 補更：證據截止 2026-12-07（非當日核查）

實際研究時間：2026-12-08T11:04:34+08:00。原底稿與預估版本保留；本批不是全因果鏈研究完成。

### Current thesis / Industry synthesis
雲端客製晶片已出現量產收入證據：創意10月Turnkey占82%，聯發科10/30確認9月開始小量出貨；2027約160億美元目標及2028Q1第二專案是管理層展望。不同CSP專案、NRE及量產收入的毛利槓桿不能混同；世芯、創意當年EPS預估亦有下修。

### Fundamental confirmation / All-company coverage
- 3661 世芯-KY：2026-10營收102.60億元、月增+2.82%、年增+515.80%；日期佐證2026-11-10。[官方金額](https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_115_10_1.html)；[發布日期佐證](https://news.cnyes.com/news/print/6657202)。季度稽核：dated_corroboration_partial；[日期來源](https://moneydj.com/KMDJ/News/NewsViewer.aspx?a=aa649e8f-9a54-4b47-b077-45bc5f908503)（2026-11-11）。公司數字不等於題材收入。
  - 2026-11-23 FactSet中位數：2026／2027／2028 EPS 122.91／219.12／339.55元；[原表](https://news.cnyes.com/news/print/6670093)。前次日期、樣本與股數未知，change_pct=null，不把預估水準當同口徑上修。
- 3443 創意：2026-11營收86.01億元、月增+1.99%、年增+118.52%；日期佐證2026-12-07。[官方金額](https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_115_11_0.html)；[發布日期佐證](https://money.udn.com/money/story/5710/9925687?from=edn_subcatelist_cate)。季度稽核：dated_corroboration_partial；[日期來源](https://news.cnyes.com/news/print/6622784)（2026-10-06）。公司數字不等於題材收入。
  - 2026-12-04 FactSet中位數：2026／2027／2028 EPS 62.05／165.55／281.97元；[原表](https://news.cnyes.com/news/print/6679998)。前次日期、樣本與股數未知，change_pct=null，不把預估水準當同口徑上修。
- 2454 聯發科：2026-10營收550.26億元、月增-0.67%、年增+5.76%；日期佐證2026-11-10。[官方金額](https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_115_10_0.html)；[發布日期佐證](https://news.cnyes.com/news/print/6657018)。季度稽核：dated_corroboration_partial；[日期來源](https://news.cnyes.com/news/print/6642290)（2026-10-30）。公司數字不等於題材收入。
  - 新官方財務原件：{"period": "2026Q3", "revenue_million_twd": 168100, "gross_margin_pct": 46.3, "operating_profit_million_twd": 27100, "basic_eps_twd": 17.5, "source": "https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/%E5%85%AC%E5%8F%B8%E8%AC%9B%E7%A8%BF.pdf", "as_of": "2026-10-30", "scope": "官方講稿四捨五入金額；公司合併，手機37%、Smart Edge58%、Power IC5%；不是ASIC純收入"}
  - 2026-12-01 FactSet中位數：2026／2027／2028 EPS 73.43／152.44／290.62元；[原表](https://news.cnyes.com/news/print/6676443)。前次日期、樣本與股數未知，change_pct=null，不把預估水準當同口徑上修。

### Causal chain / Outlook / Contradictory evidence
營收節點只確認公司申報；訂單、有效產能、ASP、產品毛利、現金與未來EPS的傳導仍Partial／Unverified，保留各舊節點原日期。既有2–4季展望為原版本，未因日期前進宣告實現。

比較與反證來源：
- [2026-11-10](https://news.cnyes.com/news/print/6657202)
- [2026-12-07](https://money.udn.com/money/story/5710/9925687?from=edn_subcatelist_cate)
- [2026-11-10](https://news.cnyes.com/news/print/6657018)
- [2026-11-11](https://moneydj.com/KMDJ/News/NewsViewer.aspx?a=aa649e8f-9a54-4b47-b077-45bc5f908503)
- [2026-10-06](https://news.cnyes.com/news/print/6622784)
- [2026-10-30](https://news.cnyes.com/news/print/6642290)
- [2026-10-30](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/%E5%85%AC%E5%8F%B8%E8%AC%9B%E7%A8%BF.pdf)
- [2026-11-05](https://www.guc-asic.com/download/eyJpdiI6IjFrdC9kUGhiZWlIdjRxUStMUDJXcUE9PSIsInZhbHVlIjoiSGdVYWc3eGJaWCtrWlFXbWpzMzQ0QT09IiwibWFjIjoiNDNmNDcwOTExOWMwODc4NTFjOTY2Yjg3MzU3NzdkNTIyMWY5ODAwOTgwZmJhYWQzMDdkZDJkYTcyOWM0NGQxNyIsInRhZyI6IiJ9?open=1)
- [2026-10-30](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/%E5%85%AC%E5%8F%B8%E8%AC%9B%E7%A8%BF.pdf)

### Open questions / Change log
逐家尚缺：產品歸因、最新原始Q3附註／現金流、未來加權及稀釋股數、同年度估值情境。全量核查結果及排除來源見 `research/backfills/2026-12-07/company-evidence.json`。所有未完成舊task保留，本批履行範圍見research-queue的backfill_review。


### 12/8 追加季度原件與到期待辦驗收

實查 2026-12-08T11:04:35+08:00，截止仍為12/7。

世芯11/6官方Q3收入US$819.314m、毛利額147.468m、營益113.975m；量產放大使毛利率約18.00%但絕對營益增加，不能以毛利率下降判定獲利衰退。創意10月Turnkey82%與聯發科9月小量出貨有證據；三家公司獲利、現金與股數口徑不同。2027仍按各案投片、出貨及公司目標驗收。

- {"period": "2026Q3", "as_of": "2026-11-06", "source": "https://www.alchip.com/upload/2026_11_06/3_20261106141752m3nf79bP60.pdf", "revenue_million_usd": 819.314, "gross_profit_million_usd": 147.468, "operating_profit_million_usd": 113.975, "net_income_million_usd": 102.009, "presentation_eps_twd": 37.7, "gross_margin_pct": 18.0, "operating_margin_pct": 13.91, "eps_basis": "原簡報註明concurrent shares outstanding and FX；不稱同口徑TIFRS基本或稀釋EPS", "note": "第1頁明列11/6；第5頁損益表原PDF目視核對。N3 accelerator放量為公司歸因；2027主要收入與N2即將tapeout屬當時展望。", "pdf_pages": [1, 5, 9], "sha256": "c14bf116f9c4655249689f465fac9c29e12c40fbfad9f47ec085e52d0fb8f680", "checked_at": "2026-12-08T11:04:35+08:00"}

台積電Q3實績對7/16固定指引已回答，ADVANCED_NODE-gap-01於實查日結案；2027模型、N2／海外廠毛利橋接及其餘產品訂單待辦仍依各自驗收條件處理。


## 2026-12-08 增量研究：證據截止 2026-12-07

實查時間：2026-12-08T12:10:30+08:00。本次不重跑正式行情、不回填正式推薦；原底稿及預估版本保留。

### 原季度實績、現金與成長反證
- 3661 世芯-KY：原合併財報Q3基本／稀釋EPS37.68／37.18元、前三季75.94／72.12元；Q3基本／稀釋加權股數86.283／87.446百萬股。前三季營業現金流淨流出165.29億元；9M不是Q3單季，原簡報EPS37.7也不是統一重算的稀釋EPS。未來加權／稀釋股數仍Unknown。 [原來源](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&seamon=&mtype=A&co_id=3661&year=115)；發布／上傳日2026-11-11。
- 3443 創意：Q3原合併財報EPS16.95、前三季40.84元；前三季營業現金流42.51億元。先進封裝保證金總額3,750萬美元，9/30已付2,000萬美元，高於H1的1,250萬美元；退還仍取決於未公開門檻的利用率。12/4下午FactSet年度EPS61.72／164.10／281.97是較早同日版本之後的新水準，樣本由15變16，revision維持null。 [原來源](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&seamon=&mtype=A&co_id=3443&year=115)；發布／上傳日2026-10-29。
- 2454 聯發科：Q3基本EPS17.50、前三季47.94元；前三季營業現金流23.38億元，低於上年同期982.73億元。須逐項橋接存貨、應收、稅款與客戶預付款，不能由合併現金流直接量化ASIC專案現金貢獻。 [原來源](https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&seamon=&mtype=A&co_id=2454&year=115)；發布／上傳日2026-11-13。
- 新增預估版本 3443：{"ticker": "3443", "published_on": "2026-12-04", "published_at": "2026-12-04T16:11:07+08:00", "source": "https://news.cnyes.com/news/id/6680441", "mirror_source": "https://fr.tradingview.com/news/cnyes:b3a8f6e25acdf:0/", "forecaster": "FactSet via Cnyes/TradingView", "statistic": "median", "headline_sample_size": 16, "sample_size_scope": "2026 headline; 2027/28 sample sizes unknown", "estimates": [{"year": 2026, "value": 61.72}, {"year": 2027, "value": 164.1}, {"year": 2028, "value": 281.97}], "change_pct": null, "future_share_basis": null, "note": "12/4下午晚於既有同日早版62.05／165.55；樣本由15變16，不當同口徑修訂。12/8之62.41排除。"}

### 尚未解決及後續觸發
公司層級季度與現金資料不能代替產品別訂單／毛利、合格產能、客戶驗收、未來股數或原券商合理倍數。逐項實際查詢、採用／排除與觸發條件見 `research/backfills/2026-12-07-incremental/task-disposition.json`；未達原驗收條件不結案。

- AI_ASIC-outlook-monitor-01：創意原Q3 EPS16.95、9M40.84及9M CFO4,251.192百萬元已核；Turnkey合併成長無法單獨驗證2nm HBM4E IP的2027出貨／royalty。保留產品級客戶交付缺口，不因原財報取得而結案。（原件及日期見本批逐項處置；實查2026-12-08T12:10:31+08:00）。


### 本輪逐項處置索引（232項增量批次之本題材部分）

實查2026-12-08T12:14:28+08:00；證據截止12/7。完整查詢字串、來源日期／採用排除、原件欄位與剩餘條件保存在 `research/backfills/2026-12-07-incremental/task-disposition.json`，與queue逐項一致。

- `AI_ASIC-3661-valuation-evidence`：已取得問題範圍內公司原Q3財報／選定欄位，可更新公司基準；原問題要求的產品、模型及未來觀察期仍未全驗收。 未結案；下一步依原驗收條件取得產品／現金／股數或事件實績。
- `AI_ASIC-3443-valuation-evidence`：已取得問題範圍內公司原Q3財報／選定欄位，可更新公司基準；原問題要求的產品、模型及未來觀察期仍未全驗收。 未結案；下一步依原驗收條件取得產品／現金／股數或事件實績。
- `AI_ASIC-2454-valuation-evidence`：已取得問題範圍內公司原Q3財報／選定欄位，可更新公司基準；原問題要求的產品、模型及未來觀察期仍未全驗收。 未結案；下一步依原驗收條件取得產品／現金／股數或事件實績。
- `AI_ASIC-3443-capacity-deposit-monitor`：Q3原合併財報EPS16.95、前三季40.84元；前三季營業現金流42.51億元。先進封裝保證金總額3,750萬美元，9/30已付2,000萬美元，高於H1的1,250萬美元；退還仍取決於未公開門檻的利用率。12/4下午FactSet年度EPS61.72／164.10／281.97是較早同日版本之後的新水準，樣本由15變16，revision維持null。 目前未取得年度利用率、退還或損失金額；觀察期未結束。 未結案；下一步依原驗收條件取得產品／現金／股數或事件實績。


### 2026-12-10 原件增量查核
- Broadcom FY26 Q4 合併營收 354.42 億美元，AI 半導體 223 億美元（較前次指引 217 億高約 2.8%）；FY27 Q1 公司指引合併 387 億、AI 半導體 260 億美元。ASIC 與網通引用的是同一家公司、同一組證據；不拆個別台廠客戶、訂單、網通速率或 EPS。 [原件 1](https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-11012026x8kxex99.htm)

### 2026-12-11 例行增量：公司原件與反證
- Nscale SEC 申報列 Monarch 四批 Rubin 服務最高約 446 億美元，取決於設備交付和驗收，申報時融資尚非確定。這是有條件的服務總額，不是已購 GPU 或台廠訂單；需另驗建置與融資里程碑，不依傳聞認定取消。 [原件](https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm)


### 2026-12-15 例行原件查核（增量）

- [2026-12-08 來源](https://www.alchip.com/tw/Newsroom/Alchip_2026_Q3_financial_results)：世芯第三季營收 8.193 億美元、每股盈餘 37.70 元；公司稱先進 AI 加速器出貨推動，北美營收約 84%。毛利額雖增，推算毛利率約 18.0%，低於 Q2 約 34.8%；產品組合、客戶集中與可比估值須分開處理。
- [2026-12-14 來源](https://openapi.twse.com.tw/v1/opendata/t187ap05_L)：世芯 11 月合併營收約 105.45 億元，月增 2.77%、年增 520.89%；公告歸因量產產品增加，非具名客戶收入。


### 2026-12-22 增量查核

- [2026-12-22 原件](https://clerk.house.gov/evs/2026/roll382.xml)：美國眾院 12/21（台灣 12/22）以 331–0 通過 S.6088；截至本批未確認成法。現有文本區分符合條件的實體晶片轉移許可與後續雲端遠端存取規則。這是政策進度，並非台廠訂單、出貨或估值變化。


## 2026-12-23 限定範圍增量查核
- 經濟部11月電子產品外銷訂單578.4億美元（月增7.3%、年增104.9%）；AI/HPC相關IC與記憶體需求為產業背景，不能直接拆成ASIC台廠獲利。S.6088 12/22 GovInfo enrolled 文本已取得，未確認生效；適用期限從成法起算。 [原件](https://www.moea.gov.tw/Mns/DOS/Publish/wHandPublish_File.ashx?pub_id=3407#page=2)。

## 2026-12-24 限定範圍增量查核
- GovInfo S.6088正式action E20000確認美國12/21送交總統，最新資料仍未確認成法或否決；12/22文本enrolled日期不是送交日。依憲法第1條第7節排除週日，1/1美國日期為條件式十日檢查點，須核是否能退回國會。草案區分成法即時執照、特定核准提前15天通知、60天遠端/雲端規則指示及設備軌；尚無具名台灣出貨變更證據。
- 下一驗證：復查最新總統／國會行動及BIS實施規則；不從法案推訂單。
- 來源：[2026-12-21](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml)；[2026-12-22](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)；[2026-01-09](https://constitution.congress.gov/static/files/Literal_Print_of_Constitution_MCT_1.9.26.pdf#page=4)

## 2026-12-29 限定範圍增量查核

- 創意3443原Q3附註25：Q3基本/稀釋加權134,011／134,172千股、EPS16.95／16.93；9M 134,011／134,216千股、EPS40.84／40.78。12/15鉅亨FactSet轉載2026/27/28 EPS中位62.41／167.00／281.97元（2026樣本16位）；同頁2026前值62.05，但12/10樣本17位，不計同樣本修訂，後兩年樣本及年度稀釋分母未知。保留既有2026/12/4預估61.72／164.10／281.97比較、不當同口徑；年度模型及合理倍數未全驗收。
- 未結案：Q3實際及較新有日期共識；未取得同口徑年度預估分母與估值情境。
- 原始與日期來源：
  - https://www.guc-asic.com/upload/2026_10_29/8_202610291536128v7jgiLQk5.pdf#page=24（2026-10-29）
  - https://m.cnyes.com/news/id/6694125（2026-12-15）
