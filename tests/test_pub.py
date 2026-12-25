import asyncio, json
from playwright.async_api import async_playwright
URL='http://localhost:8765/devimahatmya_test.html'; S='/home/claude/web/dm/shots/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1200,'height':1000}); pg=await ctx.new_page(); errs=[]; reqs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('request', lambda r: reqs.append(r.url.split('/')[-1]))
        pg.on('response', lambda r: errs.append(f'{r.status} {r.url}') if r.status>=400 and 'favicon' not in r.url else None)
        T=pg.evaluate
        async def go(h, sel='#rce .w'):
            await pg.goto('about:blank'); await pg.goto(URL+h); await pg.wait_for_function("document.querySelectorAll(%s).length>0"%json.dumps(sel), timeout=60000); await pg.wait_for_timeout(700)
        await go('', '#rce .home .kanda'); await pg.screenshot(path=S+'pub_home.png')
        await go('#1.1')
        print('chg markers', await T("document.querySelectorAll('#rce .chg').length"), 'edsel hidden', await T("document.querySelector('#rce .edsel').hidden"))
        await T("(()=>{const w=[...document.querySelectorAll('#rce-v1-1-3 .w')][2]; w.click()})()"); await pg.wait_for_timeout(1000)
        print('WORD', (await T("document.querySelector('#rce .pbody').innerText")).replace('\n',' | ')[:300])
        await T("document.querySelector('#rce .trT').click()"); await pg.wait_for_timeout(800)
        print('trboxes', await T("document.querySelectorAll('#rce .trbox').length"))
        await pg.screenshot(path=S+'pub_ch1.png')
        await go('#search=devī', '#rce .sline'); print('search lines', await T("document.querySelectorAll('#rce .sline').length"))
        await go('#about', '#rce .about h2'); t=await T("document.querySelector('#rce .about').innerText"); print('DOC', len(t), 'undefined' in t, 'NaN' in t); await pg.screenshot(path=S+'pub_about.png', full_page=True)
        await go('#13.18'); print('13.18', (await T("document.getElementById('rce-v1-13-18').innerText")).replace('\n',' | '))
        print('requests:', sorted(set(r.split('?')[0] for r in reqs if r.startswith('dm-'))))
        print('errors:', errs); await b.close()
asyncio.run(main())
