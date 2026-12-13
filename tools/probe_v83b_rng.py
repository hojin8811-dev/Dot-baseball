# -*- coding: utf-8 -*-
"""시드 난수 분포 진단 — makeRng(hashStr(...)) 첫 값이 이웃 키에서 몰리는지 확인"""
import asyncio, json
from playwright.async_api import async_playwright

URL = 'http://127.0.0.1:8784/?v=83b'


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(900)
        out = await page.evaluate("""() => {
          const fam = {
            admitPool: [],      /* 실제 게임 경로: admit4|1|r{admitN}_{gp} */
            applicant: []       /* 교내 입부: adm70|4|1|{idx} */
          };
          for (let n = 0; n < 6; n++) for (let gp = 0; gp < 50; gp++) fam.admitPool.push('admit4|1|r' + n + '_' + gp);
          for (let i = 0; i < 3; i++) fam.applicant.push('adm70|4|1|' + i);

          const first = (key, warm) => { const r = makeRng((hashStr(key) >>> 0)); for (let i = 0; i < (warm || 0); i++) r(); return r(); };
          const mix = key => {
            let s = hashStr(key);
            s = (s ^ (s >>> 16)) >>> 0; s = Math.imul(s, 2246822507) >>> 0;
            s = (s ^ (s >>> 13)) >>> 0; s = Math.imul(s, 3266489909) >>> 0;
            s = (s ^ (s >>> 16)) >>> 0;
            return s;
          };
          const firstMix = (key, warm) => { const r = makeRng(mix(key)); for (let i = 0; i < (warm || 0); i++) r(); return r(); };

          const stat = vals => {
            const n = vals.length, m = vals.reduce((a, b) => a + b, 0) / n;
            const sd = Math.sqrt(vals.reduce((a, b) => a + (b - m) * (b - m), 0) / n);
            const under = k => vals.filter(v => v < k).length / n;
            return { n: n, mean: +m.toFixed(3), sd: +sd.toFixed(3), min: +Math.min.apply(null, vals).toFixed(3),
              max: +Math.max.apply(null, vals).toFixed(3), lt30: under(.3), lt45: under(.45), lt48: under(.48) };
          };
          const R = {};
          ['admitPool', 'applicant'].forEach(k => {
            const keys = fam[k];
            R[k] = {
              now: stat(keys.map(x => first(x, 0))),
              warm1: stat(keys.map(x => first(x, 1))),
              warm3: stat(keys.map(x => first(x, 3))),
              mix: stat(keys.map(x => firstMix(x, 0))),
              mixWarm: stat(keys.map(x => firstMix(x, 3))),
              firstFew: keys.slice(0, 8).map(x => ({ k: x, h: hashStr(x), v: +first(x, 0).toFixed(4) }))
            };
          });
          return R;
        }""")
        print(json.dumps(out, ensure_ascii=False, indent=1))
        await br.close()

asyncio.run(main())
