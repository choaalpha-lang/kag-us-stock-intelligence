# AlphaGraph

![AlphaGraph](brand/social.png)

**Connect the Dots. Challenge the Thesis. Discover Alpha.**

Explore US stocks and Thai banks through KAG-inspired case studies.

**[Launch AlphaGraph](https://choaalpha-lang.github.io/kag-us-stock-intelligence/)** · [Brand assets](brand/)

| Documentation | English | ภาษาไทย |
|---|---|---|
| Learn the app with NVDA and BBL | [User manual](docs/USER_MANUAL.md) | [คู่มือผู้ใช้](docs/USER_MANUAL.md#thai) |
| Understand the evidence, scoring and risk checks | [Design principles](docs/DESIGN_PRINCIPLES.md) | [หลักการออกแบบ](docs/DESIGN_PRINCIPLES.md#thai) |

 
[RAG vs KAG](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#rag-vs-kag) — compare worked examples for cash coverage, year-over-year change and decision rules. Both sides use the same snapshot. No live model calls or performance claims.
**[ดาวน์โหลดเดโม ZIP](https://github.com/choaalpha-lang/kag-us-stock-intelligence/archive/refs/heads/main.zip)** แล้วแตกไฟล์และเปิด `index.html` ในเบราว์เซอร์ ไม่ต้องติดตั้งโปรแกรมเพิ่ม

[เปิด Case-based Evaluation](https://choaalpha-lang.github.io/kag-us-stock-intelligence/) เลือกหุ้นและลองตอบว่าเงินสดจากธุรกิจเพียงพอสำหรับการลงทุนหรือไม่ จากนั้นตรวจงบ เชื่อมโยงตัวเลข เจาะข้อค้นพบ ท้าทายข้อสรุป และตรวจเกณฑ์ตัดสิน ผลทดลองโมเดลเดิมเก็บไว้ใน [experiment.js](experiment.js) และ [benchmark.py](benchmark.py) เพื่อการตรวจสอบย้อนหลัง

เปิด compare.html เพื่อทดลองจัดอันดับ MSFT, GOOGL, META, AMZN, AAPL และ NVDA จาก SEC 10-Q และ 10-K รายไตรมาส พร้อมลิงก์งบรายบริษัท ใช้ PaymentsToAcquirePropertyPlantAndEquipment ยกเว้น AMZN และ NVDA ใช้ PaymentsToAcquireProductiveAssets รายชื่อเลือกเพื่อการศึกษา ไม่มีการประเมินผ่านครบทุกเกณฑ์

เปิด screen.html ในเบราว์เซอร์เพื่อคัดกรองหุ้นสหรัฐทีละบริษัท ใช้งานออฟไลน์ได้ กรอกข้อมูลจาก SEC งบการเงิน และข้อมูลตลาดที่ตรวจสอบเอง พร้อม URL และวันที่เผยแพร่ ห้ามใส่ข้อมูลส่วนบุคคล ลิงก์ที่มี token หรือข้อมูลพอร์ต แอปไม่จัดเก็บหรือส่งข้อมูลที่กรอก เบราว์เซอร์อาจจำข้อมูลแบบฟอร์มได้

แบบประเมินเองใน screen.html รุ่น Pilot 0.1 ใช้คะแนนยืนยันอย่างน้อย 7/10 และความครอบคลุมตามน้ำหนักอย่างน้อย 90% แยกทุกด้าน ต้องผ่านทุกรายการติดดาวและตรวจความเสี่ยงครบห้าด้าน ช่วงคะแนนแสดงค่าที่ได้แล้วถึงค่าสูงสุดหากข้อมูลที่ขาดผ่านทั้งหมด Volume เป็นข้อมูลประกอบ ผู้ใช้ตรวจข้อเท็จจริงและข้อโต้แย้งเอง ระบบตรวจเพียงการกรอกและรูปแบบเบื้องต้น ไม่มีการดึงข้อมูลอัตโนมัติ ยังไม่ผ่าน backtesting และไม่ส่งคำสั่งซื้อขาย

## Definitions

- ROIC = NOPAT / average invested capital; document components and methodology, use five annual observations consistent with one definition. Omit if invalid/missing.
- fcf_positive_years_5y = number of last five fiscal years with CFO minus capital expenditure >0; require five complete years.
- net_debt_ebitda = (interest-bearing debt less cash/cash equivalents) / positive trailing EBITDA; disclose leases and cash restrictions.
- cfo_ni = TTM operating cash flow / positive TTM net income, aligned period and scope.
Growth:
- revenue_yoy_pct and diluted_eps_yoy_pct: most recent quarter versus same prior-year quarter, GAAP; EPS must have positive prior base and aligned split adjustment.
- revenue_cagr_3y_pct: annual GAAP revenue from three-year interval, positive base.
- pe_to_growth: price / positive trailing GAAP diluted EPS divided by positive trailing TTM EPS growth in percentage points. This is a historical PEG proxy, not forward consensus; omit if base or growth invalid.
Momentum:
- close_over_ma50, ma50_over_ma150, ma150_over_ma200, ma200_slope_positive, close_over_week30, week30_slope_positive, relative_strength_6m_positive: 1 if true, 0 if false. Use last completed trading day, consistent split-adjusted daily closes, 200+ valid observations plus 20-session comparison for slope; weekly means last completed week and 30 weekly closes, slope over 4 completed weeks. Relative strength = stock price return minus S&P 500 price return over 26 weeks (182 days, moving the start back to the most recent common trading session by at most seven days) (same session dates, consistent dividend treatment). Report exact dates. RSI is NOT RS; do not invent percentile.
- No VCP, stage label, pivot or breakout score without independently sourced actual data and transparent interpretation. The momentum rules are a trend proxy, not an official Minervini or Weinstein template.



## Data refresh
Install dependencies with `python3 -m pip install -r requirements.txt` and run `python3 refresh.py` with Python 3.11+ before serving the folder. Keep banks.js, language.js, evidence.js, market.js and usability.css beside the HTML files. SEC Company Facts supplies quarterly values, subtracting earlier cumulative amounts when required. Stock Analysis supplies USD closes. Same-day observations are excluded before 18:00 New York time. MA50 is the mean of 50 reported closes. Momentum is indicative pending independent split checks. The S&P 500 price index comes from FRED. If the same dates are unavailable M07 stays unknown. Check the displayed dates before use.

## ทดลองโมเดลในเครื่อง

รันด้วย llama-cpp-python 0.3.38 และ [Qwen2.5 0.5B Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF) ด้วยคำสั่ง `python benchmark.py /path/to/qwen2.5-0.5b-instruct-q4_k_m.gguf` จากโฟลเดอร์นี้ การรันจะเขียน experiment.js ใหม่ตาม market.js ณ เวลารัน ส่วนการอัปเดตราคารายวันไม่เปลี่ยนผลทดลองเก่า

ไฟล์โมเดล SHA256 `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`

แต่ละคำถามเลือกฟิลด์ตามรายการที่กำหนดไว้ ทั้งสองรอบใช้คำถามเดียวกัน อุณหภูมิ 0 และจำกัดคำตอบ YES/NO รอบสองเพิ่มสูตรและผลลัพธ์ ใช้ค่าคำนวณตรวจคำตอบ ตัวเลขใน experiment.js เรียงตามเฉลย คำตอบรอบแรก คำตอบรอบสอง ข้อมูลตั้งต้น และสูตร การทดลองเล็กนี้วัดผลของการเพิ่มบริบทให้โมเดลเดียว ไม่ได้ประเมินการค้นเอกสาร การสร้างกราฟ หรือผลตอบแทนการลงทุน

## V1.3 — Evaluation and data checks

A first impression and an evidence-based answer are recorded separately in memory. Open the reconciliation for three-decimal USD billions and links to each SEC input. Comparison rankings always use reported data. Simulation inputs are per company until reset or reload.

The refresh uses the XNYS session calendar as a US market schedule proxy. It excludes the current session before 18:00 New York time, including early closures. A missing expected close suppresses momentum checks. Weekly measures use completed exchange weeks. As a fallback when no refresh runs, the browser suppresses prices older than four calendar days. Financial rules are suspended more than 150 days after the fiscal period ends. These freshness limits are demo settings. Source dates identify observations or filings, not download timestamps. A cached report may omit a newer filing. Check the SEC source before making decisions.

Run `python3 tests/calendar_check.py` after installing the refresh dependencies. To test the UI, install Python Playwright and Chromium and run `python3 tests/release.py`. The browser test serves local assets from memory. It does not submit research inputs to external sites.

## V1.5 · Evidence coverage

[Decision view](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#decision) shows the weight of known results, including failures, divided by the total possible rule weight (30). A warning appears if any category has less than 90% coverage. All mandatory checks, category thresholds and the separate risk review remain binding. This number has no calibrated relationship to forecast accuracy or future returns.
## Thai banks

[Open the Thai bank case study](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#thai-banks). Select BBL, KBANK, KTB, SCB, TTB, KKP, TISCO or BAY. Stock Analysis quarterly income statements cover Q3 2025 and Q3 2026 in THB millions. The closing price on 18 December 2026 is shown for context. These historical examples are separate from the US refresh job.

Provision burden is provision for loan losses divided by the difference between revenues before loan losses and total non-interest expense. This illustrative ratio uses rounded inputs and does not measure NPL coverage. Each case links to its statement and price history. Listed groups can have different business mixes.

[Thai banks · RAG vs KAG](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#rag-vs-kag-th) covers earnings, provisioning and credit-quality decisions for all eight Thai cases.
