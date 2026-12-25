import asyncio
from playwright.async_api import async_playwright
URL = 'http://localhost:8765/devimahatmya_test.html'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 900})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL + '#4.6'); await pg.wait_for_selector('#rce-v1-4-6 .w', timeout=20000)
        await pg.click('#rce [data-sc="iast"]'); await pg.wait_for_timeout(500)
        print('spT visible:', await pg.is_visible('#rce .spT'))
        for mode in ('div', 'print'):
            await pg.click(f'#rce [data-sp="{mode}"]'); await pg.wait_for_selector('#rce-v1-4-6 .w')
            for v in ('4-1', '4-6', '4-12', '4-15'):
                t = await pg.inner_text(f'#rce-v1-{v}'); print(mode, v, '|', ' '.join(t.split())[:140])
        await pg.click('#rce [data-sp="div"]'); await pg.wait_for_selector('#rce-v1-4-6 .w')
        # seam word panel, corrected word panel
        await pg.click('#rce-v1-4-6 .w >> nth=0'); await pg.wait_for_timeout(400)
        # click the 'na' (first word of 4.6b) and 'doṣair'
        ws = await pg.query_selector_all('#rce-v1-4-6 .w')
        texts = [await w.inner_text() for w in ws]; print('4.6 units:', texts)
        for w in ws:
            t = await w.inner_text()
            if t in ('doṣair', 'na', 'jñāyase'):
                await w.click(); await pg.wait_for_timeout(400)
                print('PANEL', t, '|', ' '.join((await pg.inner_text('#rce .pbody')).split())[:260])
        await pg.goto(URL + '#13.9'); await pg.wait_for_selector('#rce-v1-13-9 .w')
        for w in await pg.query_selector_all('#rce-v1-13-9 .w'):
            if 'tanmanaskau' in (await w.inner_text()):
                await w.click(); await pg.wait_for_timeout(400)
                print('PANEL tanmanaskau |', ' '.join((await pg.inner_text('#rce .pbody')).split())[:400])
        # split sandhi
        await pg.click('#rce .splitT'); await pg.wait_for_selector('#rce .pp')
        pps = await pg.query_selector_all('#rce .pp'); print('split lines:', len(pps), '|', [' '.join((await x.inner_text()).split()) for x in pps[:4]])
        await pg.click('#rce .splitT')
        # Devanagari back, seam lines in Devanagari
        await pg.click('#rce [data-sc="dev"]'); await pg.wait_for_timeout(300)
        print('spT hidden in dev:', not await pg.is_visible('#rce .spT'))
        await pg.goto(URL + '#4.20'); await pg.wait_for_selector('#rce-v1-4-20 .w')
        for v in ('4-14', '4-15', '4-20', '4-24'):
            t = await pg.inner_text(f'#rce-v1-{v}'); print('dev', v, '|', ' '.join(t.split())[:140])
        await pg.goto(URL + '#about'); await pg.wait_for_selector('#rce .about h1')
        a = await pg.inner_text('#rce .about'); print('DOC', len(a), 'undefined' in a, 'NaN' in a)
        i = a.find('How the analysis'); print(a[i:i+520])
        await pg.screenshot(path='shots/v5_doc.png', full_page=False)
        await pg.goto(URL + '#5.36'); await pg.wait_for_selector('#rce-v1-5-36 .w'); await pg.click('#rce [data-sc="iast"]')
        await pg.click('#rce [data-sp="print"]'); await pg.wait_for_timeout(300); await pg.screenshot(path='shots/v5_print.png')
        await pg.click('#rce [data-sp="div"]'); await pg.wait_for_timeout(300); await pg.screenshot(path='shots/v5_div.png')
        await pg.click('#rce [data-sc="dev"]')
        print('errors:', errs); await b.close()
asyncio.run(main())
