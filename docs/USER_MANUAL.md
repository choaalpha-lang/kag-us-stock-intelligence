# AlphaGraph user manual

[ภาษาไทย](#thai) · [Design principles](DESIGN_PRINCIPLES.md) · [Project home](../README.md)

Start with one question. **Did the company generate enough cash to pay for its investments?** You can answer it before deciding whether the evidence supports a broader investment thesis.

## Try a US case in three minutes

1. Open [NVIDIA](https://choaalpha-lang.github.io/kag-us-stock-intelligence/?stock=NVDA#case). English is the default. Use **TH** or **EN** to switch languages. Select another ticker to change the case.
2. **Evidence** — Make a first guess. Check the quarter end, filing date and units. Open the calculation and follow the filing links to verify the inputs.
3. **Connections** — Subtract capital expenditure (CapEx) from operating cash flow (CFO). Compare with the same quarter a year earlier.
4. **Insight** — Identify which changed more, CFO or CapEx. Higher earnings alone cannot answer the cash question.
5. **Challenge** — Write one reason the improvement could persist (Bull), one way it could reverse (Bear), one figure to reconcile (Auditor) and one exposure to check (Risk).
6. **Decision** — Expand Quality, Growth and Momentum. Find a starred rule and check its evidence. Record what would change the result.

**Worked example · NVDA · quarter ended 25 October 2026 · USD billions**

| Measure | Prior-year quarter | Current quarter |
|---|---:|---:|
| Operating cash flow | 23.751 | 48.254 |
| Capital expenditure | 1.636 | 4.422 |
| Free cash flow | 22.115 | 43.832 |

CFO rose by $24.503B while CapEx rose by $2.786B. That leaves **$21.717B more free cash flow**. Cash covered investment in both quarters. Whether data center demand can sustain this growth remains an open question. This [dated example](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/0001045810-26-000101-index.html) stays fixed as the app refreshes.

## Compare the two explanations

Open [RAG vs KAG for NVDA](https://choaalpha-lang.github.io/kag-us-stock-intelligence/?stock=NVDA#rag-vs-kag). Select each topic in turn. Read the RAG summary first, then follow the KAG calculation and check its limits. In **Decision**, try explaining why a close above the 50-day moving average would clear only M01.

| What you see | What to do |
|---|---|
| Does not qualify now | Find the failed mandatory rule or category whose best possible score falls below 7. Identify the metric that needs to change. |
| Watchlist · more evidence needed | Open the pending rules and find the missing source, reporting period or market date. |
| 70% coverage | The app could evaluate 21 of 30 weighted points. Both passes and failures count. This tells you nothing about the probability of a gain. |
| Score range of 5–8 | Five points passed and three remain unknown. Even the upper bound cannot override a failed mandatory check. |

## Try a Thai bank

Open [Thai banks](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#thai-banks) and select BBL, KBANK, KTB, SCB, TTB, KKP, TISCO or BAY. Predict whether provisions consumed a larger share of earnings before provisions. Expand **Data and calculation** to verify the periods and amounts in THB millions.

For **BBL**, provisions fell from 9,742 to 8,008 between Q3 2025 and Q3 2026. The earnings base fell faster. The burden rose from **36.13% to 39.73%**. Open [Thai RAG vs KAG](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#rag-vs-kag-th) and choose **Provisions**, then **Decision**. Check non-performing loans, reserve coverage and credit costs before drawing a conclusion about loan quality.

## Explore further

- [Compare US stocks](https://choaalpha-lang.github.io/kag-us-stock-intelligence/compare.html) — Sort by revenue growth, then free cash flow. Select a company and move the scenario slider. The ranking still uses reported results.
- [Manual assessment](https://choaalpha-lang.github.io/kag-us-stock-intelligence/screen.html) — Use only for nonfinancial operating companies. Set the ticker, New York assessment date and screening or thesis-review mode. Enter verified values, public source URLs and publication dates. Complete the risk checks and challenge notes. Review failed (×) and unknown (?) items. Reloading clears the assessment.
- **Troubleshooting** — If the comparison does not open, reload the direct link above. For offline use, extract the entire [ZIP](https://github.com/choaalpha-lang/kag-us-stock-intelligence/archive/refs/heads/main.zip) before opening index.html. External evidence links need internet access. Check snapshot dates before relying on any result.

Keep personal information, account balances, holdings and private URLs out of the tool. Case results are educational. No trades are placed.

<a id="thai"></a>

## คู่มือภาษาไทย

1. เปิด [กรณีศึกษา NVIDIA](https://choaalpha-lang.github.io/kag-us-stock-intelligence/?stock=NVDA#case) แล้วกด **TH** เลือกหุ้นและลองตอบก่อนว่าเงินสดจากธุรกิจพอจ่ายเงินลงทุนไหม
2. ดู **หลักฐาน** ตรวจวันสิ้นงวด วันที่ยื่นงบ และหน่วยเงิน กางรายละเอียดเพื่อเทียบกับเอกสาร SEC แล้วไปที่ **เชื่อมโยง** คำนวณ FCF โดยนำเงินสดจากการดำเนินงานลบรายจ่ายลงทุน
3. ที่ **ข้อค้นพบ** ลองอธิบายว่าตัวเลขใดทำให้ FCF เปลี่ยนไป ตัวอย่างงวดสิ้นสุด 25 ต.ค. 2026 ของ NVDA มี FCF เท่ากับ 48.254 − 4.422 = **43.832 พันล้านดอลลาร์** เพิ่มขึ้น 21.717 พันล้านดอลลาร์จากไตรมาสเดียวกันปีก่อน ตัวเลขในเว็บอาจเปลี่ยนเมื่องบใหม่ออก
4. ใน **ท้าทายข้อสรุป** ถามว่าอะไรหนุนการเติบโต อะไรทำให้กลับทิศ ตัวเลขใดต้องตรวจซ้ำ และความเสี่ยงใดอาจเปลี่ยนมุมมอง
5. เปิด **ผลประเมิน** แล้วกางแต่ละหมวด ดูข้อบังคับที่มีดาว หาก **ยังไม่ผ่านเกณฑ์** ให้ดูว่าข้อใดตกหรือหมวดใดได้คะแนนสูงสุดไม่ถึง 7 หาก **ติดตามต่อ • รอหลักฐาน** ให้ดูว่าต้องหาข้อมูลอะไรเพิ่ม ความครอบคลุม 70% หมายถึงตรวจได้ 21 จาก 30 คะแนนตามน้ำหนัก ไม่ใช่โอกาสทำกำไร
6. เปิด [RAG vs KAG](https://choaalpha-lang.github.io/kag-us-stock-intelligence/?stock=NVDA#rag-vs-kag) ลองทั้งสามหัวข้อ เทียบข้อเท็จจริงกับสูตรและข้อจำกัด ราคาสูงกว่า MA50 ผ่านเพียงข้อ M01
7. เลือก [ธนาคารไทย](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#thai-banks) แล้วลอง BBL แม้ค่าใช้จ่ายสำรองลดลง แต่ฐานกำไรก่อนสำรองลดเร็วกว่า สัดส่วนจึงเพิ่มจาก 36.13% เป็น 39.73% เปิด [RAG vs KAG หุ้นไทย](https://choaalpha-lang.github.io/kag-us-stock-intelligence/#rag-vs-kag-th) ดูหัวข้อสำรองและตัดสินใจ ควรตรวจหนี้เสียและสำรองต่อหนี้เสียเพิ่ม
8. ใช้ [หน้าเปรียบเทียบ](https://choaalpha-lang.github.io/kag-us-stock-intelligence/compare.html) เพื่อเรียงหุ้นและลองปรับสมมติฐานโดยอันดับยังอิงผลจริง หรือ [ประเมินเอง](https://choaalpha-lang.github.io/kag-us-stock-intelligence/screen.html) สำหรับบริษัททั่วไปนอกภาคการเงิน กรอกชื่อย่อ วันที่ โหมด ตัวเลข ลิงก์สาธารณะและวันเผยแพร่ ตรวจความเสี่ยงและบันทึกข้อโต้แย้งให้ครบก่อนอ่านผล

ถ้าปุ่มไม่ตอบสนอง ให้เปิดลิงก์ตรงแล้วโหลดหน้าใหม่ หากใช้ออฟไลน์ให้แตก ZIP ทั้งโฟลเดอร์ก่อนเปิด index.html หลีกเลี่ยงข้อมูลส่วนตัว ข้อมูลพอร์ต และลิงก์ส่วนตัว ผลใช้เพื่อการศึกษาเท่านั้น
