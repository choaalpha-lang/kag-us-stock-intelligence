// Shared by the case and comparison views. Dollar terms are kept in whole USD.
const bilingual=(en,th)=>'<span class="dual"><span lang="en">'+en+'</span><span lang="th">'+th+'</span></span>'
function freshness(j){
 const [,filed,,,quote,,,extra,meta]=data[j]
 const day=new Date().toLocaleDateString('sv-SE',{timeZone:'America/New_York'})
 const tooOld=(d,n)=>!d || !Number.isFinite(Date.parse(d)) || d>day || Date.parse(day)-Date.parse(d)>86400000*n
 const stale=(key,d,n)=>meta?.[key]?.status==='stale'||tooOld(d,n)
 const sec=stale('sec',data[j][3][1][0],150)
 const price=stale('price',quote?.[0],4)
 const index=price||!extra?.[7]||meta?.index?.status==='stale'
 const week=price||!extra?.[3]||Boolean(meta?.expectedWeek&&meta.expectedWeek!==extra[3])
 return {sec,price,index,week}
}
function statusPanel(j){
 const flags=freshness(j),meta=data[j][8],tr=bilingual
 const items=[['sec','SEC'],['price','Stock Analysis'],['index','FRED']]
 const status=items.map(([k,name])=>{
  const cached=meta?.[k]?.status==='cached'
  const state=flags[k]?tr('Missing or stale','ขาดหรือล้าสมัย'):cached?tr('Cached','ใช้ข้อมูลเดิม'):tr('Available','มีข้อมูล')
  return '<li>'+name+' · '+state+' · '+(meta?.[k]?.lastGood||'—')+'</li>'
 }).join('')
 const warning=Object.values(flags).some(Boolean)||items.some(([k])=>meta?.[k]?.status==='cached')
 return (warning?'<div class="example warn">'+tr('Some sources are cached, incomplete or stale. Check the dates. Unverified periods are excluded from scoring.','บางแหล่งใช้ข้อมูลเดิม ไม่ครบ หรือล้าสมัย โปรดตรวจวันที่ ระบบจะไม่คิดคะแนนงวดที่ยืนยันไม่ได้')+'</div>':'')+
 '<details><summary>'+tr('Data status · latest source dates','สถานะข้อมูล · วันที่ข้อมูลล่าสุด')+'</summary><ul>'+status+'</ul>'+
 tr('Last expected trading session','วันซื้อขายที่คาดว่าปิดแล้ว')+' '+(meta?.expectedClose||'—')+'<br>'+
 tr('Last completed week','สัปดาห์ล่าสุดที่จบแล้ว')+' '+(meta?.expectedWeek||'—')+'<br>'+
 tr('Weekly evidence','ข้อมูลรายสัปดาห์')+' · '+(flags.week?'—':data[j][7][3])+'</details>'
}
function evidencePanel(j){
 const [t,,,rows,,,,,meta]=data[j],tr=bilingual
 const fmt=x=>Number.isFinite(x)?x.toFixed(3):'—'
 const term=x=>'<a href="'+x.url+'" target="_blank" rel="noreferrer">SEC '+x.filed+' ↗</a> · '+x.start+' → '+x.end+' · '+fmt(x.usd/1e9)
 const source=(label,item)=>'<p><b>'+label+'</b> · '+(!item?tr('Source details pending','รอรายละเอียดแหล่งข้อมูล'):
 (item.method==='direct'?tr('Reported quarter','รายไตรมาสโดยตรง'):tr('Cumulative less prior period','ยอดสะสมหักงวดก่อน'))+'<br>'+item.terms.map(term).join('<br>− '))+'</p>'
 return statusPanel(j)+'<details class="reconcile"><summary>'+tr('Reconcile cash flow · SEC filings','วิธีคำนวณเงินสดและงบ SEC')+'</summary>'+
 tr('USD billions. Gross purchases before asset sales.','พันล้าน USD ใช้ยอดซื้อก่อนหักเงินขายสินทรัพย์')+
 rows.map(([end,sales,ni,cfo,capex])=>{
 const record=meta?.provenance?.find(x=>x.end===end)
 return '<h3>'+t+' · '+end+'</h3>'+tr('Revenue','รายได้')+' '+fmt(sales)+' · '+tr('Net income','กำไรสุทธิ')+' '+fmt(ni)+
 source('CFO',record?.cfo)+source('CapEx',record?.capex)+'<b>FCF = '+fmt(cfo)+' − '+fmt(capex)+' = '+fmt([cfo,capex].every(Number.isFinite)?cfo-capex:null)+'</b>'
 }).join('<hr>')+'<p>'+tr('All filings used','งบทั้งหมดที่ใช้')+'</p>'+data[j][5].map(([form,d,url])=>'<a href="'+url+'" target="_blank" rel="noreferrer">'+form+' · '+d+' ↗</a>').join('<br>')+'</details>'
}
