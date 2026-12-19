"""Run with Playwright and Chromium. Serve files locally in memory."""
import json,os,re,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
stocks=json.loads((root/'market.js').read_text().split('=',1)[1])
for stock in stocks:
    for row,source in zip(stock[3],stock[8]['provenance'],strict=True):
        assert row[0]==source['end']
        for k,metric in enumerate(['cfo','capex'],3):
            terms=source[metric]['terms']
            assert len(terms) in (1,2) and all(t['url'].startswith('https://www.sec.gov/') for t in terms)
            assert terms[0]['usd']-sum(t['usd'] for t in terms[1:])==round(row[k]*1e9)
print('Verified CFO and CapEx from all quarterly records')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium'))
    errors=[]
    for width,lang in [(320,'en'),(390,'th'),(1280,'en')]:
        t=b.new_page(viewport={'width':width,'height':800})
        t.set_default_timeout(2000)
        t.on('pageerror',lambda e:errors.append(str(e)))
        t.route('https://test.local/**',lambda route:route.fulfill(path=root/route.request.url.split('test.local/')[1].split('?')[0]))
        def go(page):
            t.goto('https://test.local/'+page+'.html')
            assert t.get_attribute('html','lang')==lang
        def layout():
            assert t.title().startswith("AlphaGraph") and t.locator(".ag-logo").evaluate("el=>el.naturalWidth>0")
            assert t.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,t.url)
            assert not errors,errors
        t.goto('https://test.local/index.html')
        assert t.get_attribute('html','lang')=='en'
        t.click('#languages [lang='+lang+']')
        for i in range(len(stocks)):
            t.locator('#stocks button').nth(i).click()
            layout()
            t.locator('.outcome button').nth(i%3).press('Enter')
            assert t.evaluate('document.activeElement.tagName')=='H2'
            t.locator('.reconcile summary').click()
            assert t.locator('.reconcile a').count()>=4
            layout()
            t.locator('.outcome button').nth(i%2).press('Enter')
            assert t.evaluate('document.activeElement.tagName')=='H1'
            t.click('.go')
            assert t.inner_text('main details p').endswith('?') if t.locator('main details p').count()==1 else all(x.endswith('?') for x in t.locator('main details p').all_inner_texts())
            t.click('.go')
            t.locator('#stocks button').nth(i).click()
            assert t.evaluate('[stage,guess,review]')==[4,i%3,i%2]
            assert 'Q01' in t.inner_text('main')
            t.evaluate("document.querySelectorAll('details').forEach(x=>x.open=true)")
            layout()
            if lang=='en':assert not re.search('[ก-๛]',t.inner_text('main'))
            t.click('main .go')
        t.click('.views:not(#markets) a[href="#rag-vs-kag"]')
        for i in range(len(stocks)):
            t.locator('#stocks button').nth(i).click()
            for k in range(3):
                t.locator('.topics button').nth(k).click()
                layout()
                assert t.locator('.twocol article').count()==2
                if k==0:
                    row=stocks[i][3][1]
                    assert f'{abs(row[3]-row[4]):.3f}' in t.inner_text('.formula')
                if k==2:
                    assert 'M01' in t.inner_text('.formula')
                    print(i,t.inner_text('.covbox strong'),t.inner_text('.twocol article:last-child h3'))
                    assert t.locator('.covrow').count()==3
                    assert t.locator('.covbox [role=status]').count()==1
                if lang=='en':assert not re.search('[ก-๛]',t.inner_text('main'))
        t.click('a[href="#case"]')
        t.wait_for_selector('.outcome')
        assert t.evaluate("""()=>{
           const x=data[2];x[3][0][1]=0;x[7][0]=null
           const r=scan(2)
           return [4,9,10].every(k=>r.rules[k][2]===null)&&!r.html.includes('Infinity')
        }""")
        assert t.evaluate("""()=>{data[2][8].price.status='stale'; return scan(2).rules.slice(8).every(r=>r[2]===null)}""")
        t.click('a[href="#thai-banks"]')
        t.wait_for_selector('.thaiBanks')
        for i,ticker in enumerate(['BBL','KBANK','KTB','SCB','TTB','KKP','TISCO','BAY']):
            t.locator('#stocks button').nth(i).click()
            assert ticker in t.inner_text('main')
            for step in range(5):
                assert t.evaluate('bankStep')==step
                layout()
                assert len(t.locator('main a').all())==2
                if lang=='en':assert not re.search('[ก-๛]',t.inner_text('main').replace('฿',''))
                if step<2:t.locator('.outcome button').nth(i%(3-step)).click()
                else:t.click('main .go')
        t.locator('#stocks button').nth(5).click()
        t.click('.views:not(#markets) a:last-child')
        t.wait_for_selector('#markets:not([hidden])')
        assert 'KKP' in t.inner_text('.versus')
        assert '30.42%' in t.inner_text('.formula') and '23.33%' in t.inner_text('.formula')
        for idx in range(8):
            t.locator('#stocks button').nth(idx).click()
            for topic in range(3):
                t.locator('.topics button').nth(topic).click()
                assert t.locator('.twocol article').count()==2
                assert t.locator('#stocks button').nth(idx).inner_text() in t.inner_text('.versus')
                layout()
        t.click('#markets a:first-child')
        t.wait_for_selector('body:not(.thaiBanks) .versus')
        t.click('#markets a:last-child')
        t.wait_for_selector('body.thaiBanks .versus')
        assert 'BAY' in t.inner_text('.versus')
        t.click('#reset')
        t.click('a[href="#case"]')
        t.wait_for_selector('body:not(.thaiBanks) #stocks button')
        assert t.locator('#stocks button').first.inner_text()=='MSFT'
        go('compare')
        t.locator('#range').evaluate("e=>{e.value=-30;e.dispatchEvent(new Event('input'))}")
        t.click('#cash')
        assert t.input_value('#range')=='-30'
        t.click('#resetScenario')
        assert t.input_value('#range')=='0'
        layout()
        go('screen')
        t.evaluate("""()=>{scope.checked=verified.checked=true; notes.querySelectorAll('input').forEach(x=>x.value='sample');for(const a of Object.values(groups).flat()){a.fields[0].value=a.threshold??1;a.fields[1].value='https://example.org/sample'}}""")
        for m in (0,1):
            for ticker,d,ok in [(' ','2025-05-01',False),('TEST','2099-01-01',False),('TEST','2025-05-01',True)]:
                t.fill('input[placeholder=Ticker]',ticker)
                t.evaluate("([m,d])=>{mode.selectedIndex=m;cut.value=d;for(const a of Object.values(groups).flat())a.fields[2].value=d;update()}",[m,d])
                assert bool(re.search('Eligible|still supported|ผ่านเกณฑ์|ยังมีเหตุผล',t.inner_text('#decision')))==ok,t.inner_text('#decision')
        layout()
        print('PASS',width,lang)

    # Simulate an older cached bank bundle and mobile touch navigation.
    mobile=b.new_page(is_mobile=True,has_touch=True,viewport={'width':360,'height':800})
    def serve(route):
        url=route.request.url.split('test.local/')[1]
        if url=='banks.js':
            route.fulfill(content_type='text/javascript',body='const bankView=()=>true')
        else:
            route.fulfill(path=root/url.split('?')[0])
    mobile.route('https://test.local/**',serve)
    mobile.on('pageerror',lambda error:errors.append(str(error)))
    mobile.set_default_timeout(3000)
    for start,n in [('thai-banks',8),('case',len(stocks))]:
        mobile.goto('https://test.local/index.html#'+start)
        mobile.wait_for_function('n=>document.querySelectorAll("#stocks button").length===n && !document.querySelector(".versus")',arg=n)
        mobile.locator('.views:not(#markets) a:last-child').tap()
        mobile.wait_for_selector('.versus .twocol')
        assert mobile.locator('#stocks button').count()==n
        assert not errors,errors
    mobile.goto('https://test.local/index.html?stock=NVDA#case')
    mobile.wait_for_selector('#stocks button[aria-pressed=true]:has-text("NVDA")')
    mobile.locator('.views:not(#markets) a:last-child').tap()
    mobile.wait_for_selector('.versus .twocol')
    assert 'NVDA' in mobile.inner_text('.versus')
    assert not errors,errors
    print('PASS touch with stale banks.js cache')
