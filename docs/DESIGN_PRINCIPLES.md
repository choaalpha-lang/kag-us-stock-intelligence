# AlphaGraph design principles

[ภาษาไทย](#thai) · [User manual](USER_MANUAL.md) · [Project home](../README.md)

**Every conclusion should be traceable to a source, a calculation and a condition that could change it.** AlphaGraph teaches readers to question an investment thesis. A useful outcome may be to wait.

## 1. Give both explanations the same evidence

The RAG (retrieval-augmented generation) and KAG (knowledge-augmented generation) panels are scripted teaching examples. They read the same snapshot. The site makes no live model calls and runs no graph database. The KAG-inspired behavior comes from explicit relationships, arithmetic and decision rules.

| Question | RAG panel summarizes | KAG panel adds |
|---|---|---|
| Can operating cash fund investment? | CFO and CapEx for one period | Subtract CapEx and check the sign of the balance |
| Is the trend sufficient? | Closing price and MA50 | Evaluate M01 and expose other failed or unresolved requirements |
| Did credit quality improve? | Earnings and provisions | Recompute the provision burden and identify missing credit evidence |

This comparison isolates the reasoning steps. RAG implementations can also use calculators and rules. The demo provides no benchmark of relative model accuracy, investment returns or predictive power.

## 2. Preserve the evidence trail

- **US cases** — [refresh.py](../refresh.py) reads SEC Company Facts, Stock Analysis prices and the FRED S&P 500 price index. It writes a public [snapshot](../market.js). The [workflow](../.github/workflows/refresh.yml) is scheduled for 00:25 UTC Tuesday through Saturday. A run may retain older observations. Use the source dates in the app.
- **Period alignment** — Compare the same fiscal quarter across years. When a filing reports cumulative cash flows, subtract the preceding cumulative period with the same start date. Retain both filing links and amounts. The [evidence view](../evidence.js) exposes the reconciliation.
- **Freshness** — A quarter end older than 150 days or a close older than four days makes the corresponding rules unknown. Provider flags, missing dates and future dates can also invalidate data. Weekly checks require a completed week. Relative strength needs matching stock and index dates.
- **Thai banks** — [banks.js](../banks.js) contains fixed Q3 2025 and Q3 2026 examples in THB millions. The US refresh does not update them. Estimate pre-provision profit as revenue before loan losses less non-interest expense. Divide loan-loss provision expense by this base. A falling denominator can raise the burden even when provisions fall. This ratio alone cannot establish loan quality.

## 3. Keep failure and uncertainty separate

The [US case engine](../index.html) assigns each rule pass, fail or unknown. A pass earns its weight. A failure is known and earns zero. An unknown adds only to the possible upper bound. **★ means mandatory.** Each category has 10 available points.

| Category | Rule and threshold | Weight |
|---|---|---:|
| Quality | ★ Q01 Five-year average ROIC ≥ 15% | 3 |
| | ★ Q02 Positive FCF in each of five years | 3 |
| | ★ Q03 Net debt / EBITDA ≤ 2 | 2 |
| | Q04 Trailing four-quarter CFO / positive net income ≥ 0.9 | 2 |
| Growth | ★ G01 Quarterly revenue growth ≥ 10% YoY | 3 |
| | G02 Quarterly diluted EPS growth ≥ 10% YoY | 3 |
| | ★ G03 Three-year revenue CAGR ≥ 10% | 2 |
| | ★ G04 Historical PEG ≤ 2 | 2 |
| Momentum | ★ M01 Close > 50-session average | 2 |
| | M02 MA50 > MA150 | 1 |
| | M03 MA150 > MA200 | 1 |
| | M04 MA200 > its value 20 sessions earlier | 1 |
| | ★ M05 Completed weekly close > 30-week average | 2 |
| | M06 30-week average > its value four weeks earlier | 1 |
| | ★ M07 26-week price return > S&P 500 price return | 2 |

See [metric definitions](../README.md#definitions) for valid denominators and comparison windows. Volume is contextual in the manual screen.

**Coverage** = 100 × (passed weight + failed weight) / available weight. A category with 6 passed, 2 failed and 2 unknown has 80% coverage and a 6–8 score range. An overall 28/30 gives 93% after rounding, yet that category still misses 90%. Coverage measures evidence availability. It has no calibrated interpretation as confidence in future returns.

## 4. Enforce independent gates

Every category needs at least 7 confirmed points and 90% coverage. Every starred rule must pass. Accounting, cash conversion, liquidity, dilution and governance each require a separate review. A material risk or missing review prevents clearance.

- **US teaching cases** deliberately leave Q01, Q03, G04 and the risk review unresolved. A confirmed mandatory failure or a category ceiling below 7 produces “Does not qualify now.” Otherwise the result remains on the watchlist. The automated examples cannot issue a full pass.
- **Manual screening** in [screen.html](../screen.html) can return a research candidate or reaffirm a reviewed thesis when the required checks and form validations pass. A flagged risk prompts review. A user-marked broken thesis takes precedence. The user verifies source accuracy.
- **Thai bank cases** ask sector-specific questions. They do not inherit the US operating-company scorecard.

## 5. Test decisions with cases

Before changing a rule, state the expected outcome and the evidence that would reverse it.

| Boundary case | Expected result |
|---|---|
| Close equals MA50 | M01 fails because the comparison is strict |
| Index close missing for the stock date | M07 stays unknown |
| All other checks pass and one mandatory check fails | No clearance |
| User changes a hypothetical scenario | Reported values and ranking stay unchanged |

Run `python tests/calendar_check.py` with the project dependencies and `python tests/release.py` with Python Playwright and Chromium installed, from the repository root. Check boundary cases separately when changing formulas. Test both languages and touch navigation. These checks cover application behavior. Investment performance remains unbacktested.

## 6. Keep the public demo safe to share

Use public evidence and ticker symbols. Keep holdings, account details, private links, credentials and personalized allocation decisions out of examples, URLs and commits. The static app has no order execution. Browser history and form autofill can persist locally.

<a id="thai"></a>

## หลักการออกแบบภาษาไทย

- **ตรวจย้อนกลับได้** ทุกข้อสรุปต้องอธิบายได้ว่าใช้ข้อมูลจากไหน คำนวณอย่างไร และหลักฐานอะไรจะเปลี่ยนคำตอบ
- **เปรียบเทียบอย่างเป็นธรรม** RAG สรุปข้อมูล ส่วน KAG เชื่อมข้อมูลชุดเดียวกันเข้ากับสูตรและกฎ ทั้งสองฝั่งเป็นตัวอย่างที่เขียนไว้ล่วงหน้า จึงใช้เรียนรู้วิธีคิดได้ แต่ยังสรุปไม่ได้ว่าโมเดลใดแม่นกว่า
- **แยกข้อมูลขาดออกจากผลตก** ข้อที่ตกนับว่าตรวจแล้วและได้ศูนย์ ข้อที่ยังไม่รู้เพิ่มได้เฉพาะคะแนนสูงสุดที่เป็นไปได้ เช่น ผ่าน 6 ตก 2 ขาด 2 หมายถึง 6–8 คะแนน ครอบคลุม 80% ตัวเลขนี้วัดความครบถ้วนของหลักฐาน
- **ห้ามคะแนนชดเชยความเสี่ยง** ทุกหมวดต้องได้อย่างน้อย 7/10 ครอบคลุมอย่างน้อย 90% ผ่านข้อดาวทั้งหมด และตรวจบัญชี การเปลี่ยนกำไรเป็นเงินสด สภาพคล่อง การเพิ่มหุ้น และธรรมาภิบาลครบถ้วน
- **บอกข้อจำกัด** ตัวอย่างหุ้นสหรัฐยังรอตรวจ Q01, Q03, G04 และความเสี่ยงห้าด้าน จึงยังไม่ให้ผลผ่านเต็มรูปแบบ ส่วนธนาคารไทยใช้กรณีศึกษาย้อนหลังและสูตรเฉพาะกลุ่ม
- **ทดสอบด้วยกรณีขอบเขต** เช่น ราคาปิดเท่ากับ MA50 ต้องตก M01 หากวันที่ดัชนีไม่ตรงต้องรอ M07 การทดสอบนี้ตรวจพฤติกรรมของระบบ ยังไม่ได้ทดสอบผลตอบแทนย้อนหลัง
- **รักษาความเป็นส่วนตัว** ใช้ข้อมูลสาธารณะเท่านั้น ห้ามใส่ข้อมูลพอร์ต บัญชี หรือรหัสเข้าถึงในตัวอย่างและลิงก์
