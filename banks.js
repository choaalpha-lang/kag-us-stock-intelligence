// Historical cases. Rows: Q3 2025, Q3 2026. THB million: NII, loan-loss provision, net income, revenue before loan losses, non-interest expense.
const thaiBanks=[
  [
    "BBL",
    "Bangkok Bank",
    [
      [
        31369.0,
        9742.0,
        13789.0,
        47662.0,
        20697.0
      ],
      [
        29914.0,
        8008.0,
        9489.0,
        40675.0,
        20518.0
      ]
    ],
    "Dec 18, 2026",
    "177.50"
  ],
  [
    "KBANK",
    "Kasikornbank",
    [
      [
        34925.0,
        10179.0,
        13007.0,
        49246.0,
        20965.0
      ],
      [
        32344.0,
        10329.0,
        12720.0,
        47641.0,
        19892.0
      ]
    ],
    "Dec 18, 2026",
    "243.00"
  ],
  [
    "KTB",
    "Krung Thai Bank",
    [
      [
        26323.0,
        7202.0,
        14620.0,
        42527.0,
        16031.0
      ],
      [
        23878.0,
        5919.0,
        12582.0,
        37129.0,
        14275.0
      ]
    ],
    "Dec 18, 2026",
    "42.50"
  ],
  [
    "SCB",
    "SCB X",
    [
      [
        29497.0,
        10823.0,
        12056.0,
        43564.0,
        17458.0
      ],
      [
        27495.0,
        8254.0,
        10677.0,
        38526.0,
        16363.0
      ]
    ],
    "Dec 18, 2026",
    "151.00"
  ],
  [
    "TTB",
    "TMBThanachart Bank",
    [
      [
        12405.0,
        3980.0,
        5299.0,
        16313.0,
        7403.0
      ],
      [
        12763.0,
        4078.0,
        5457.0,
        16786.0,
        7644.0
      ]
    ],
    "Dec 18, 2026",
    "2.54"
  ],
  [
    "KKP",
    "Kiatnakin Phatra Bank",
    [
      [
        4284.0,
        908.63,
        1670.0,
        6729.0,
        3742.0
      ],
      [
        4655.0,
        927.51,
        2388.0,
        7710.0,
        3734.0
      ]
    ],
    "Dec 18, 2026",
    "105.00"
  ],
  [
    "TISCO",
    "TISCO Financial Group",
    [
      [
        3469.0,
        830.48,
        1730.0,
        5273.0,
        2286.0
      ],
      [
        3687.0,
        496.19,
        1805.0,
        5151.0,
        2408.0
      ]
    ],
    "Dec 18, 2026",
    "124.00"
  ],
  [
    "BAY",
    "Bank of Ayudhya",
    [
      [
        28032.0,
        8779.0,
        8783.0,
        40635.0,
        21229.0
      ],
      [
        29300.0,
        7998.0,
        8660.0,
        39111.0,
        19148.0
      ]
    ],
    "Dec 18, 2026",
    "38.50"
  ]
]
let bankIndex=0,bankStep=0,bankAnswers=[]
const bankView=()=>location.hash==='#thai-banks'
function openBank(j){
 if(j===bankIndex)return
 bankIndex=j
 bankAnswers=[]
 bankMove(0)
}
function bankMove(step,answer){
 if(answer!==undefined)bankAnswers[bankStep]=answer
 bankStep=step
 render()
 window.scrollTo(0,0)
}
let bankTopic=1
const thaiComparison=()=>location.hash==='#rag-vs-kag-th'
function renderBank(){
 const tr=bilingual
 const [symbol,name,[a,b],date,price]=thaiBanks[bankIndex]
 const ppop=r=>r[3]-r[4]
 const share=r=>100*r[1]/ppop(r)
 const delta=share(b)-share(a)
 const fmt=n=>n.toLocaleString('en-US')
 const ratio=r=>share(r).toFixed(2)+'%'
 const yoy=k=>pct(rate(b[k],a[k]))
 const metric=(label,value)=>'<div class="line">'+label+'<strong>'+value+'</strong></div>'
 const labels=[tr('First impression','มุมมองแรก'),tr('Connect the evidence','เชื่อมโยงหลักฐาน'),tr('Insight','ข้อค้นพบ'),tr('Challenge','ท้าทายข้อสรุป'),tr('Decision','ผลประเมิน')]
 const choices=[tr('Higher','เพิ่มขึ้น'),tr('Lower','ลดลง'),tr('Show the evidence','ขอดูข้อมูลเพิ่ม')]
 const buttons=n=>'<div class="outcome">'+choices.slice(0,n).map((v,k)=>'<button onclick="bankMove('+(bankStep+1)+','+k+')">'+v+' →</button>').join('')+'</div>'
 const next=(label)=>'<button class="go" onclick="bankMove('+(bankStep+1)+')">'+label+' →</button>'
 const base='https://stockanalysis.com/quote/bkk/'+symbol+'/'
 const sources='<details><summary>'+tr('Data and calculation','แหล่งข้อมูลและวิธีคิด')+'</summary><p>Stock Analysis · '+symbol+' · '+tr('Quarterly figures in THB millions, rounded at source.','งบรายไตรมาส หน่วยล้านบาท ตัวเลขปัดเศษตามแหล่งข้อมูล')+'</p><a target="_blank" rel="noreferrer" href="'+base+'financials/income-statement/?p=quarterly">'+tr('Income statement','งบกำไรขาดทุน')+' ↗</a> · <a target="_blank" rel="noreferrer" href="'+base+'history/">'+tr('Historical closes','ราคาปิดย้อนหลัง')+' ↗</a><p>'+tr('This proxy uses Revenues Before Loan Losses less Total Non-Interest Expense. Provision for Loan Losses is a quarterly expense, not the balance of reserves.','กำไรก่อนสำรองโดยประมาณใช้รายได้ก่อนหักผลขาดทุนสินเชื่อ ลบค่าใช้จ่ายที่ไม่ใช่ดอกเบี้ย รายการตั้งสำรองเป็นค่าใช้จ่ายในไตรมาส ต่างจากยอดเงินสำรองสะสม')+'</p></details>'
 const question=tr('Did provisions take a larger or smaller share of pre-provision profit?','ค่าใช้จ่ายสำรองกินสัดส่วนกำไรก่อนสำรองมากขึ้นหรือน้อยลง?')
 const formula=(r,year)=>'<div class="example"><small>Q3 '+year+'</small><p>'+fmt(r[3])+' − '+fmt(r[4])+' = <b>'+fmt(ppop(r))+'</b></p>'+fmt(r[1])+' ÷ '+fmt(ppop(r))+' × 100 = <b>'+ratio(r)+'</b></div>'
 intro.innerHTML=tr('Thai banking stocks · Historical case studies','หุ้นกลุ่มธนาคารไทย · กรณีศึกษาย้อนหลัง')
 stocks.style.display='flex'
 stocks.innerHTML=thaiBanks.map(([t],j)=>'<button aria-pressed="'+(bankIndex===j)+'" onclick="openBank('+j+')">'+t+'</button>').join('')
 if(thaiComparison()){
  const labels=[tr('Earnings','กำไร'),tr('Provisions','สำรอง'),tr('Decision','ตัดสินใจ')]
  const topics=labels.map((label,k)=>'<button aria-pressed="'+(bankTopic===k)+'" onclick="bankTopic='+k+';render();document.querySelectorAll(\'.topics button\')['+k+'].focus({preventScroll:true})">'+label+'</button>').join('')
  const prompts=[
   tr('Did net profit and net interest income move together?','กำไรสุทธิและรายได้ดอกเบี้ยสุทธิเปลี่ยนไปในทิศทางเดียวกันไหม?'),
   tr('Did provisions take a larger share of earnings?','ค่าใช้จ่ายสำรองกินสัดส่วนกำไรก่อนสำรองมากขึ้นไหม?'),
   tr('Is loan quality improving?','คุณภาพสินเชื่อดีขึ้นหรือยัง?')]
  const pChange=pct(rate(ppop(b),ppop(a)))
  const same=Math.sign(b[2]-a[2])===Math.sign(b[0]-a[0])
  const shift=(delta>0?'+':'')+delta.toFixed(2)+' '+tr('percentage points','จุดเปอร์เซ็นต์')
  const amount=(label,k)=>'<p>'+label+'<br><b>'+fmt(a[k])+' → '+fmt(b[k])+'</b> ('+yoy(k)+')</p>'
  const expense=amount(tr('Provision expense','ค่าใช้จ่ายสำรอง'),1)
  const profit=amount(tr('Net profit','กำไรสุทธิ'),2)
  const implied=tr('Estimated profit before provisions','กำไรก่อนสำรองโดยประมาณ')+'<br>'+fmt(ppop(a))+' → '+fmt(ppop(b))+' ('+pChange+')'
  const change=tr('Provision burden','สัดส่วนค่าใช้จ่ายสำรอง')+'<br>'+ratio(a)+' → '+ratio(b)+'<br>'+shift
  const rag=[
   profit+amount(tr('Net interest income','รายได้ดอกเบี้ยสุทธิ'),0),
   expense+amount(tr('Revenue before loan losses','รายได้ก่อนหักผลขาดทุนสินเชื่อ'),3)+amount(tr('Non-interest expense','ค่าใช้จ่ายที่ไม่ใช่ดอกเบี้ย'),4),
   profit+expense][bankTopic]
  const result=[
   same?tr('Same direction','เปลี่ยนไปในทิศทางเดียวกัน'):tr('Earnings diverged','กำไรกับรายได้ดอกเบี้ยไปคนละทาง'),
   delta>0?tr('Higher burden','ภาระสำรองเพิ่มขึ้น'):tr('Lower burden','ภาระสำรองลดลง'),
   tr('Wait for credit evidence','รอข้อมูลคุณภาพสินเชื่อ')][bankTopic]
  const trace=[tr('Net profit','กำไรสุทธิ')+' '+yoy(2)+'<br>'+tr('Net interest income','รายได้ดอกเบี้ยสุทธิ')+' '+yoy(0)+'<br>'+tr('Provision expense','ค่าใช้จ่ายสำรอง')+' '+yoy(1),implied+'<hr>'+change,change][bankTopic]
  const follow=[
   tr('Check how much fees, operating costs and provisions contributed before attributing the profit change to interest income.','ตรวจค่าธรรมเนียม ต้นทุนดำเนินงาน และการตั้งสำรองก่อนสรุปว่ากำไรเปลี่ยนเพราะรายได้ดอกเบี้ย'),
   tr('Divide the provision expense by estimated profit before provisions. The ratio changes when either amount changes.','หารค่าใช้จ่ายสำรองด้วยกำไรก่อนสำรองโดยประมาณ เมื่อฐานกำไรเปลี่ยน สัดส่วนอาจไปคนละทางกับยอดตั้งสำรอง'),
   tr('This ratio alone cannot confirm credit quality. Check new NPLs, write-offs and reserve coverage. A smaller charge could also reflect less provisioning.','สัดส่วนนี้ยังยืนยันคุณภาพสินเชื่อไม่ได้ ต้องตรวจหนี้เสียเกิดใหม่ การตัดหนี้สูญ และสำรองต่อหนี้เสีย เพราะค่าใช้จ่ายที่ลดลงอาจมาจากการตั้งสำรองน้อยลง')][bankTopic]
  card.innerHTML='<section class="versus"><small>'+symbol+' · '+name+'</small><h2>RAG vs KAG</h2><p class="note">Q3 2025 → Q3 2026 · '+tr('THB millions','ล้านบาท')+'</p><div class="chips topics">'+topics+'</div><h3>'+prompts[bankTopic]+'</h3><div class="twocol"><article><small>RAG</small><h3>'+tr('Reported figures','สรุปตัวเลขจากงบ')+'</h3>'+rag+'</article><article><small>KAG</small><h3>'+result+'</h3><div class="formula">'+trace+'</div><p>'+follow+'</p></article></div><details><summary>'+tr('Trace the calculation','ตรวจสูตรและตัวเลข')+'</summary>'+tr('Revenue before loan losses − non-interest expense → estimated pre-provision profit. Divide provisions by this amount.','รายได้ก่อนหักผลขาดทุนสินเชื่อ ลบค่าใช้จ่ายที่ไม่ใช่ดอกเบี้ย ได้กำไรก่อนสำรองโดยประมาณ แล้วนำค่าใช้จ่ายสำรองหารด้วยกำไรนี้')+formula(a,2025)+formula(b,2026)+'</details>'+sources+'<p class="note">'+tr('Both examples use the same historical figures and fixed templates. RAG can also use calculation tools. No live AI benchmark or trading advice.','ตัวอย่างทั้งสองใช้ข้อมูลงบย้อนหลังชุดเดียวกันและข้อความตามสูตร RAG ก็ใช้เครื่องมือคำนวณได้ ไม่ใช่ผลแข่งโมเดลจริงหรือคำแนะนำซื้อขาย')+'</p><a href="#thai-banks">'+tr('Open this bank case','เปิดกรณีศึกษาหุ้นนี้')+' →</a></section>'
  return
 }
 let body='<small>0'+(bankStep+1)+' / 05　'+labels[bankStep]+'</small><div class="steps">'+labels.map((_,j)=>'<i class="'+(j<=bankStep?'done':'')+'"></i>').join('')+'</div><b>'+symbol+' · '+name+'</b><p class="note">Q3 2026 vs Q3 2025 · '+tr('THB millions','ล้านบาท')+'</p>'
 if(bankStep===0){
  body+='<h2>'+question+'</h2>'+metric(tr('Net profit','กำไรสุทธิ'),fmt(b[2])+' ('+yoy(2)+')')+metric(tr('Net interest income','รายได้ดอกเบี้ยสุทธิ'),fmt(b[0])+' ('+yoy(0)+')')+
  '<p>'+tr('Closing price','ราคาปิด')+' ฿'+price+' · '+date+'</p><p>'+tr('Make a first call or ask for the missing numbers.','ลองตอบก่อน หรือเลือกดูตัวเลขที่ขาด')+'</p>'+buttons(3)
 }else if(bankStep===1){
  body+='<h2>'+tr('What did the bank earn before provisions?','ก่อนหักสำรอง ธนาคารทำกำไรได้เท่าไร?')+'</h2><p>'+tr('Profit and interest income alone cannot answer this. Estimate operating profit before provisions by subtracting non-interest expenses from revenue before loan losses. Then divide provisions by that profit.','กำไรสุทธิและดอกเบี้ยอย่างเดียวยังตอบไม่ได้ ให้ใช้รายได้ก่อนหักผลขาดทุนสินเชื่อ ลบค่าใช้จ่ายที่ไม่ใช่ดอกเบี้ย แล้วนำค่าใช้จ่ายสำรองมาหารกำไรก่อนสำรองที่คำนวณได้')+'</p>'+formula(a,2025)+formula(b,2026)+'<h3>'+question+'</h3>'+buttons(2)
 }else if(bankStep===2){
  const right=delta>0?0:1
  body+='<h2>'+ratio(a)+' → '+ratio(b)+'</h2><div class="example accent">'+tr('Provision burden','สัดส่วนค่าใช้จ่ายสำรอง')+' <b>'+(delta>0?'+':'')+delta.toFixed(2)+' '+tr('percentage points','จุดเปอร์เซ็นต์')+'</b><p>'+tr('First call','คำตอบแรก')+' · '+choices[bankAnswers[0]]+'<br>'+tr('After checking','หลังดูงบ')+' · '+choices[bankAnswers[1]]+'</p>'+tr(bankAnswers[1]===right?'Correct. Compare both the numerator and denominator.':'Review the two ratios. The base also changed.',bankAnswers[1]===right?'ถูกต้อง ต้องดูทั้งค่าใช้จ่ายและฐานกำไร':'ลองเทียบสัดส่วนอีกครั้ง ฐานกำไรก็เปลี่ยนด้วย')+'</div>'+
  metric(tr('Provision expense','ค่าใช้จ่ายสำรอง'),yoy(1))+metric(tr('Pre-provision profit proxy','กำไรก่อนสำรองโดยประมาณ'),pct(rate(ppop(b),ppop(a))))+
  '<p>'+tr('For every ฿100 of estimated pre-provision profit, the bank set aside ฿'+share(b).toFixed(2)+' this quarter.','ทุกกำไรก่อนสำรองโดยประมาณ 100 บาท ธนาคารตั้งสำรอง '+share(b).toFixed(2)+' บาทในไตรมาสนี้')+'</p>'+next(tr('Check the interpretation','ทดสอบข้อสรุป'))
 }else if(bankStep===3){
  body+='<h2>'+tr('Does this prove loan quality improved?','ตัวเลขนี้ยืนยันได้ไหมว่าสินเชื่อมีคุณภาพดีขึ้น?')+'</h2><p><b>Bull</b> · '+tr('Could higher recurring fees or lower costs improve earnings?','รายได้ค่าธรรมเนียมประจำหรือการลดต้นทุนช่วยให้กำไรดีขึ้นได้ไหม?')+'</p><p><b>Bear</b> · '+tr('If borrowers fall behind, how much could additional provisions absorb?','หากลูกหนี้เริ่มค้างชำระ ต้องตั้งสำรองเพิ่มแค่ไหน?')+'</p><p><b>Auditor</b> · '+tr('Did one-off investment gains change the denominator?','กำไรจากการลงทุนครั้งเดียวเปลี่ยนฐานกำไรหรือไม่?')+'</p><p><b>Risk</b> · '+tr('Check new non-performing loans, write-offs and reserve coverage.','ตรวจหนี้เสียเกิดใหม่ การตัดหนี้สูญ และอัตราสำรองต่อหนี้เสีย')+'</p>'+next(tr('See the conclusion','ดูผลประเมิน'))
 }else{
  body+='<h2>'+tr('Wait for credit-quality evidence','รอหลักฐานคุณภาพสินเชื่อ')+'</h2><div class="example accent">'+tr('What we know','สิ่งที่ยืนยันได้')+' · '+choices[delta>0?0:1]+'<br>'+tr('Provision expense as a share of pre-provision profit','ค่าใช้จ่ายสำรองต่อกำไรก่อนสำรอง')+' '+ratio(a)+' → '+ratio(b)+'</div><p>'+tr('A lower ratio can reflect stronger earnings or reduced provisioning. A higher one can reflect weaker earnings or greater caution. Neither establishes credit quality.','สัดส่วนลดได้ทั้งจากกำไรที่เพิ่มและการตั้งสำรองที่ลดลง ส่วนสัดส่วนที่สูงขึ้นอาจเกิดจากกำไรลดหรือการตั้งสำรองอย่างระมัดระวัง จึงยังสรุปคุณภาพสินเชื่อไม่ได้')+'</p><p>'+tr('Before reassessing, compare NPL formation, coverage, net interest margin and CET1 capital with prior periods. The US industrial-company rules do not apply.','ก่อนประเมินใหม่ ให้เทียบหนี้เสียเกิดใหม่ อัตราสำรองต่อหนี้เสีย ส่วนต่างดอกเบี้ยสุทธิ และเงินกองทุน CET1 กับงวดก่อน เคสนี้แยกจากเกณฑ์บริษัททั่วไปในสหรัฐ')+'</p><button class="go" onclick="openBank((bankIndex+1)%thaiBanks.length)">'+tr('Next case','กรณีถัดไป')+' · '+thaiBanks[(bankIndex+1)%thaiBanks.length][0]+' →</button>'
 }
 card.innerHTML=body+sources+(bankStep?'<button onclick="bankMove(bankStep-1)">← '+tr('Back','ย้อนกลับ')+'</button>':'')+'<p class="note">'+tr('Fixed historical snapshot. No live quotes or trading advice.','ข้อมูลย้อนหลังตามงวดที่ระบุ ไม่ใช่ราคาสดหรือคำแนะนำซื้อขาย')+'</p>'
}
