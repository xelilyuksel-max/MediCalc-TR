from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as api:
    browser=api.chromium.launch()
    p=browser.new_page(viewport={'width':375,'height':812})
    p.goto(Path('index.html').resolve().as_uri())
    cases=[
        (0,[50,0,.9],142*.9938**50),(0,[50,1,.7],142*.9938**50*1.012),
        (1,[68,1,1,80],68),(2,[140,70,2,100],1),(3,[40,600,2,100],30),
        (4,[8,3],8.8),(5,[130,300],133.2),(6,[140,90,14],290),(7,[140,105,24],11),
        (8,[400,60],[400,400]),(9,[75,1,1,1,1,1,1],9),(9,[65,0,0,0,0,0,0],1),
        (10,[1]*9,9),(11,[22,100,1],3),(11,[21,101,0],0),
        (12,[400,0,150,1,70,0,0,0,15,1,500],0),
        (12,[99,1,19,13,60,16,0,0,5,6,100],24),
        (12,[199,0,100,2,70,5,0,0,13,1,499],11)]
    for k,values,want in cases:
        got=p.evaluate('([k,v])=>list[k][3](...v)',[k,values])
        assert got==want or abs(got-want)<1e-8,(k,got,want)
        p.select_option('#pick',index=k)
        p.evaluate('(v)=>draw(v)',[str(x) for x in values])
        assert p.locator('output strong').count()
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    p.select_option('#pick',index=4)
    p.locator('input').first.fill('8,2')
    p.locator('input').last.fill('3')
    assert '9 mg' in p.inner_text('output')
    p.click('#lang')
    assert '9 mg' in p.inner_text('output')
    p.locator('input').first.fill('-1')
    assert not p.locator('output strong').count()
    p.click('#reset')
    assert p.locator('input').last.input_value()==''
    p.set_viewport_size({'width':1200,'height':900})
    p.locator('nav button').first.click()
    assert 'CKD' in p.inner_text('h1')
    print('Passed',len(cases),'cases and UI checks')
    browser.close()
