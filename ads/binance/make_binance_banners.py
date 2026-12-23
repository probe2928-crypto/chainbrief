from playwright.sync_api import sync_playwright
import base64, os
def b64(f): return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
BN=b64('binance-640.png'); BRANDS={'chainbrief':(b64('cb-mark-240.png'),'CHAINBRIEF','"Bodoni Moda",Didot,Georgia,serif','.3em','Read the market on ChainBrief.<br>Trade it on Binance.','Join Binance','Partner · 2026','ChainBrief'),
 'perpline':(b64('pl-icon-240.png'),'PERPLINE','Jost,Futura,"Century Gothic",sans-serif','.42em','Trade futures on Binance —<br><span>open your account through Perpline.</span>','Open Binance account','Featured exchange','Perpline')}
SIZES=[(1200,400),(970,250),(728,90),(468,60),(320,100),(320,50),(300,250),(336,280),(300,600),(160,600),(1080,1080),(1080,1920)]
def html(brand,w,h):
    mk,wm,wf,ls,head,cta,eye,nm=BRANDS[brand]
    r=w/h; kind='strip' if h<=100 else ('wide' if r>2.2 else ('tall' if r<0.75 else 'box'))
    u=min(w,h*(3 if kind=='wide' else 1.2))/100  # scale unit
    if kind=='strip':
        small=h<=60
        body=f'''<div class="st"><div class="lk"><img class="mk" src="{mk}"><i>×</i><img class="bn" src="{BN}"></div>{'' if w<500 else f'<div class="tx"><b>{nm} × Binance</b>{"" if small else "<span>Spot and futures in one account</span>"}</div>'}<div class="cta">{cta if w>=468 else 'Join'} →</div></div>'''
    else:
        body=f'''<div class="{kind}"><div class="txt"><div class="eye"><i></i>{eye}</div><h1>{nm} <em>×</em> Binance</h1><p>{head}</p><div class="cta">{cta if w>=200 else 'Sign up'} →</div><small>Not available in all regions · Trading involves risk</small></div>
        <div class="card"><div class="top"><img class="mk" src="{mk}"><span class="wm">{wm}</span></div><em>×</em><img class="bn" src="{BN}"></div></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Bodoni+Moda:wght@500&family=Jost:wght@500&display=swap');
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{w}px;height:{h}px;overflow:hidden}}
body{{font-family:Inter,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#EAECEF;background:radial-gradient(120% 140% at 100% 0,#2c250d 0,rgba(11,14,17,0) 58%),linear-gradient(135deg,#0B0E11,#15181d);position:relative;-webkit-font-smoothing:antialiased}}
.frame{{position:absolute;inset:0;border:1px solid #2B3139}}
.cta{{display:inline-flex;align-items:center;justify-content:center;background:#F0B90B;color:#181A20;font-weight:800;border-radius:{max(4,u*1.2)}px;white-space:nowrap}}
.mk{{border-radius:18%}} em{{font-style:normal;color:#F0B90B;font-weight:300}}
.wm{{font-family:{wf};font-weight:500;letter-spacing:{ls};color:#fff}}
.eye{{display:flex;align-items:center;gap:.6em;color:#F0B90B;font-weight:600;letter-spacing:.18em;text-transform:uppercase}}.eye i{{width:.5em;height:.5em;border-radius:50%;background:#F0B90B;box-shadow:0 0 0 .35em rgba(240,185,11,.2)}}
h1{{font-weight:800;letter-spacing:-.025em;line-height:1.04;color:#fff}} p{{color:#B7BDC6;line-height:1.35}} p span{{color:#F0B90B}} small{{color:#848E9C;display:block}}
.st{{height:100%;display:flex;align-items:center;gap:{h*(.18 if w>=400 else .1)}px;padding:0 {h*.14}px}}.st .lk{{display:flex;align-items:center;gap:{h*.1}px;flex:none}}.st .mk{{height:{h*.52}px}}.st i{{font-style:normal;color:#848E9C;font-size:{h*.2}px}}.st .bn{{height:{h*(.22 if w>=400 else .17)}px}}
.st .tx{{flex:1;min-width:0}}.st b{{display:block;color:#fff;font-size:{h*(.3 if h<=60 else .2)}px;font-weight:800;white-space:nowrap}}.st span{{color:#848E9C;font-size:{h*.14}px}}.st .cta{{margin-left:auto;height:{h*.52}px;padding:0 {h*.2}px;font-size:{h*.18 if h>60 else h*.26}px}}
.wide{{height:100%;display:grid;grid-template-columns:1.3fr 1fr;align-items:center;gap:{h*.08}px;padding:0 {h*.12}px}}
.wide .eye{{font-size:{h*.042}px}}.wide h1{{font-size:{h*.165}px;margin:{h*.045}px 0 {h*.035}px}}.wide p{{font-size:{min(22,h*.068)}px;margin-bottom:{h*.07}px}}.wide .cta{{height:{h*.16}px;padding:0 {h*.09}px;font-size:{h*.062}px}}.wide small{{font-size:{max(10,h*.034)}px;margin-top:{h*.045}px}}
.card{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{min(w,h)*.04}px;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.09);border-radius:{min(w,h)*.04}px;padding:{min(w,h)*.06}px}}
.card .top{{display:flex;align-items:center;gap:.6em}}.wide .card .mk{{height:{h*.16}px}}.wide .card .wm{{font-size:{h*.045}px}}.wide .card em{{font-size:{h*.06}px}}.wide .card .bn{{width:{w*.24}px}}
.box,.tall{{height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:{min(w,h)*.065}px}}
.box .card,.tall .card{{order:-1;flex-direction:row;padding:{min(w,h)*.04}px;gap:{w*.03}px}} .box .card .top .wm,.tall .card .top .wm{{display:none}}
.box .mk{{height:{min(w,h)*.13}px}} .box .card em{{font-size:{min(w,h)*.06}px}} .box .bn{{width:{min(w,h)*.42}px}}
.box .eye{{font-size:{min(w,h)*.032}px}} .box h1{{font-size:{min(w,h)*.08}px;margin:{min(w,h)*.022}px 0}} .box p{{font-size:{min(w,h)*.043}px;margin-bottom:{min(w,h)*.04}px}}
.box .cta{{width:100%;height:{min(w,h)*.13}px;font-size:{min(w,h)*.05}px}} .box small{{font-size:{max(8.5,min(w,h)*.03)}px;margin-top:{min(w,h)*.025}px;text-align:center}}
.tall .card{{flex-direction:column;padding:{w*.1}px {w*.06}px;gap:{w*.05}px}} .tall .mk{{height:{w*.26}px}} .tall .card em{{font-size:{w*.08}px}} .tall .bn{{width:{w*.72}px}}
.tall .txt{{margin-top:auto}} .tall .eye{{font-size:{w*.035}px}} .tall h1{{font-size:{w*.12}px;margin:{w*.03}px 0}} .tall p{{font-size:{w*.058}px;margin-bottom:{w*.05}px}}
.tall .cta{{width:100%;height:{w*.15}px;font-size:{w*.055}px}} .tall small{{font-size:{max(8.5,w*.032)}px;margin-top:{w*.03}px;text-align:center}}
{"" if w>200 else ".tall .card{flex-direction:column}.tall .bn{width:"+str(w*.8)+"px}.tall .mk{height:"+str(w*.36)+"px}.tall h1{font-size:"+str(w*.15)+"px}.tall p{font-size:"+str(w*.085)+"px}.tall p br{display:none}.tall .cta{height:"+str(w*.26)+"px;font-size:"+str(w*.08)+"px}.tall small{font-size:"+str(w*.06)+"px}.tall .eye{font-size:"+str(w*.055)+"px}"}
{".box .bn{width:"+str(w*.5)+"px}" if w>=1000 else ""}
</style></head><body>{body}<div class="frame"></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for brand in BRANDS:
        for w,h in SIZES:
            pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content(html(brand,w,h),wait_until='load'); pg.wait_for_timeout(300)
            pg.screenshot(path=f'pack/{brand}-binance-{w}x{h}.png'); pg.close()
    b.close()
print(len(os.listdir('pack')))
