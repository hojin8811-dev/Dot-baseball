import asyncio, os, json
from playwright.async_api import async_playwright
ROOT='/workspace/work-kbb-v90'
STATE=ROOT+'/evidence/v90_state_390x844.json'
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        ctx=await b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, storage_state=STATE if os.path.exists(STATE) else None)
        p=await ctx.new_page()
        errs=[]; p.on('pageerror', lambda e: errs.append(str(e)))
        await p.goto('http://127.0.0.1:8790/?v=90', wait_until='load', timeout=60000)
        await p.wait_for_timeout(1300)
        try:
            if await p.locator('#tsContinue').is_visible():
                await await_ct(p)
        except Exception: pass
        await p.evaluate("() => { try { adminSet(true,true); } catch(e){} }")
        out=[]
        for i in range(5):
            await p.evaluate("() => { try { closeModal(); showHub('dash'); } catch(e){} }")
            await p.wait_for_timeout(300)
            if await p.locator('[data-act=\"homeplay\"]').count():
                await p.locator('[data-act=\"homeplay\"]').first.click(); await p.wait_for_timeout(700)
            if await p.locator('[data-mgo]').count():
                await p.locator('[data-mgo]').first.click(); await p.wait_for_timeout(1000)
            await p.wait_for_timeout(900)
            await p.evaluate("() => { try { adminSkipGame(); } catch(e){} }")
            await p.wait_for_timeout(800)
            d=await p.evaluate("""() => { const pb=(st.pbox&&st.pbox[st.my])||[]; const sp=pb[0]||{};
              return { sp: sp.name, win: !!sp.win, loss: !!sp.loss, sv: !!sp.sv, outs: sp.outs|0, er: sp.er|0,
                       score: st.score[st.my]+':'+st.score[st.my===st.home?st.away:st.home] }; }""")
            out.append(d)
            await p.evaluate("() => { try { closeModal(); } catch(e){} }")
        print(json.dumps(out, ensure_ascii=False))
        print('errs', errs[:3])
        json.dump(out, open(ROOT+'/evidence/check_v90_dec_390x844.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
        await ctx.close(); await b.close()
async def await_ct(p):
    await p.locator('#tsContinue').click(); await p.wait_for_timeout(900)
asyncio.run(main())
