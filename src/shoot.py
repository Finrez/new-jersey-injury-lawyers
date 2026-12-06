import asyncio,base64,sys,json
from playwright.async_api import async_playwright
R='/root/w/njil/'
F=R+'fonts/'
def ff(name,file,style='normal',w='100 900'):
  return "@font-face{font-family:'%s';src:url(data:font/ttf;base64,%s);font-style:%s;font-weight:%s}"%(name,base64.b64encode(open(F+file,'rb').read()).decode(),style,w)
CSS=ff('Newsreader','Newsreader%5Bopsz,wght%5D.ttf')+ff('Newsreader','Newsreader-Italic%5Bopsz,wght%5D.ttf','italic')+ff('Public Sans','PublicSans%5Bwght%5D.ttf')+ff('Barlow Condensed','BarlowCondensed-SemiBold.ttf','normal','600')+ff('Barlow Condensed','BarlowCondensed-Bold.ttf','normal','700')
async def page(b,w,h=900,rm=False,path='index.html'):
  ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce' if rm else 'no-preference',device_scale_factor=1)
  p=await ctx.new_page();errs=[]
  p.on('pageerror',lambda e:errs.append(str(e)))
  await p.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=''))
  await p.route('**/fonts.gstatic.com/**',lambda r:r.abort())
  await p.goto('file://'+R+path)
  await p.add_style_tag(content=CSS)
  await p.evaluate("document.fonts.ready")
  await p.wait_for_timeout(2600)
  return ctx,p,errs
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch()
    for w in (1440,390,360):
      ctx,p,errs=await page(b,w)
      await p.screenshot(path=f'/tmp/claude-0/s/504036265521/scratchpad/hero-{w}.png')
      sw=await p.evaluate("document.documentElement.scrollWidth")
      over=await p.evaluate("""[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&r.width>0&&getComputedStyle(e).position!=='fixed'}).slice(0,8).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))""")
      fonts=await p.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family).join(',')")
      await p.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
      for k in range(0,40):
        await p.evaluate(f"document.documentElement.style.scrollBehavior='auto';scrollTo(0,{k}*700)");await p.wait_for_timeout(60)
      await p.wait_for_timeout(1500);await p.evaluate("scrollTo(0,0)")
      await p.wait_for_timeout(800)
      await p.screenshot(path=f'/tmp/claude-0/s/504036265521/scratchpad/full-{w}.png',full_page=True)
      h=await p.evaluate("document.documentElement.scrollHeight")
      print(w,'sw',sw,'h',h,'errs',errs,'over',over,'fonts',fonts[:80])
      await ctx.close()
    await b.close()
if __name__=="__main__": asyncio.run(main())
