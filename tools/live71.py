import asyncio, json, os
from playwright.async_api import async_playwright
URL = 'https://hojin8811-dev.github.io/Dot-baseball/?v=71'
OUT = '/workspace/work-kbb-v72/shots/live'
os.makedirs(OUT, exist_ok=True)

async def make_club(page):
    await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch(e){} }")
    await page.wait_for_timeout(500)
    await page.evaluate("() => { try { openCreate(); } catch(e) { window.__e = e.message; } }")
    await page.wait_for_timeout(700)
    await page.click('[data-school="4"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(350)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(2200)
    if await page.evaluate("() => !!(typeof MTUT !== 'undefined' && MTUT.open)"):
        await page.evaluate("() => closeMgrTut(true)"); await page.wait_for_timeout(500)

async def run(w, h, tag):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        errs, bad = [], []
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        page.on('response', lambda r: bad.append(f'{r.status} {r.url}') if r.status >= 400 else None)
        await page.goto(URL, wait_until='load'); await page.wait_for_timeout(1800)
        await make_club(page); await page.wait_for_timeout(900)
        await page.screenshot(path=f'{OUT}/{tag}_01_home.png')
        out = {}
        out['ver'] = await page.evaluate("() => ({title: document.title, brand: (document.querySelector('.brand i')||{}).textContent})")
        out['brief'] = await page.evaluate("""() => { const c=document.querySelector('.vhBrief')||document.querySelector('.vhMgrHello');
            if(!c) return null; const i=c.querySelector('img');
            return {cls:c.className, src:i.getAttribute('src'), nat:i.naturalWidth}; }""")
        await page.evaluate("() => { const b=document.querySelector('.vhBrief .go2')||document.querySelector('.vhMgrHello'); b && b.click(); }")
        await page.wait_for_timeout(800)
        out['stage'] = await page.evaluate("""() => { const s=document.getElementById('mgrStage'); const a=document.getElementById('msArt');
            const r=a.getBoundingClientRect();
            return {open:!s.classList.contains('hidden'), src:a.getAttribute('src'), nat:a.naturalWidth,
              w:Math.round(r.width), h:Math.round(r.height), line:document.getElementById('msBubT').textContent,
              acts:[...document.querySelectorAll('#msActs button')].map(b=>b.textContent)}; }""")
        await page.screenshot(path=f'{OUT}/{tag}_02_stage.png')
        await page.click('[data-msact="next"]'); await page.wait_for_timeout(350)
        await page.screenshot(path=f'{OUT}/{tag}_03_stage2.png')
        await page.click('#msX'); await page.wait_for_timeout(400)
        # office + modal
        await page.click('[data-tab="office"]'); await page.wait_for_timeout(700)
        await page.evaluate("() => { const e=document.querySelector('.vhMgr'); e && e.scrollIntoView({block:'center'}); }")
        await page.wait_for_timeout(300)
        await page.screenshot(path=f'{OUT}/{tag}_04_office.png')
        await page.click('.vhMgr'); await page.wait_for_timeout(700)
        await page.click('[data-msact="office"]'); await page.wait_for_timeout(700)
        await page.screenshot(path=f'{OUT}/{tag}_05_modal.png')
        out['modal'] = await page.evaluate("""() => { const m=document.getElementById('modal');
            return {show:m.classList.contains('show'), big:(document.querySelector('.mgrBig img')||{}).getAttribute ? document.querySelector('.mgrBig img').getAttribute('src') : null,
              sps:[...document.querySelectorAll('.mgrSp img')].map(i=>i.naturalWidth)}; }""")
        await page.evaluate("() => { const s=document.querySelectorAll('.mgrSp')[3]; s.scrollIntoView({block:'center'}); }")
        await page.wait_for_timeout(300)
        await page.screenshot(path=f'{OUT}/{tag}_06_sp_list.png')
        await page.evaluate("() => document.querySelectorAll('.mgrSp')[3].click()")
        await page.wait_for_timeout(700)
        await page.screenshot(path=f'{OUT}/{tag}_07_sp_stage.png')
        out['spStage'] = await page.evaluate("() => ({src:document.getElementById('msArt').getAttribute('src'), nat:document.getElementById('msArt').naturalWidth, state:document.getElementById('msState').textContent})")
        await page.click('#msX'); await page.wait_for_timeout(300)
        # 12 arts over the live origin
        out['arts'] = await page.evaluate("""async () => { const ids=['seoyeon','chaerin'].concat([...Array(10)].map((_,i)=>'sp'+(i+1)));
            const r={}; for (const id of ids){ const u=mgrFullUrl(mgrDef(id));
              r[id]=await new Promise(res=>{ const im=new Image(); im.onload=()=>res([im.naturalWidth,im.naturalHeight]);
                im.onerror=()=>res([0,0]); im.src=u; }); } return r; }""")
        out['errs'] = errs[:6]; out['bad'] = bad[:8]
        await b.close()
    return out

async def main():
    print(json.dumps(await run(390, 844, '390'), ensure_ascii=False, indent=1))
    print(json.dumps(await run(360, 800, '360'), ensure_ascii=False, indent=1))

asyncio.run(main())
