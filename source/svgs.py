from kit import *
import random
def bg(w,h,c=MAROON): return f'<rect width="{w}" height="{h}" fill="{c}"/>'
# ---------- languages folding into the small space
def languages():
    W,H=1200,660; cx,cy=600,330; b=bg(W,H); lines='';nodes='';css='@keyframes tw{50%{opacity:.35}}.n{animation:tw 4s ease-in-out infinite}'
    inner=[(BEN,'ককবরক','Kokborok'),(CHA,'𑄌𑄋𑄴𑄟𑄳𑄦','Chakma'),(BEN,'বিষ্ণুপ্রিয়া','Bishnupriya'),(LAT,'Mog',''),(LAT,'Mizo',''),(LAT,'Garo','')]
    mid=['Halam','Reang','Jamatia','Noatia','Darlong','Kuki','Orang','Uchai']; out=['Khas Bangla','Sylheti','Noakhali','Chittagonian','Cumilla','Mymensingh','Dhakaiya']
    def ring(n,rx,ry,off): return [(cx+rx*math.cos(math.radians(off+360*i/n)),cy+ry*math.sin(math.radians(off+360*i/n))) for i in range(n)]
    for rx,ry in ((255,150),(400,225),(520,285)): b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD}" stroke-opacity=".16" stroke-width="1.5"/>'
    i=0
    def node(x,y,col,r,texts):
        nonlocal i,lines,nodes
        d=f'M{x:.0f} {y:.0f}Q{(x+cx)/2+(y-cy)*.18:.0f} {(y+cy)/2-(x-cx)*.12:.0f} {cx} {cy}'
        lines+=f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity=".22" stroke-width="1.5"/><circle class="mv" r="3.6" fill="{col}"><animateMotion dur="{4.2+i%5*.5}s" begin="-{i*.73%5:.2f}s" repeatCount="indefinite" path="{d}" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".5 0 .9 .6"/></circle>'
        nodes+=f'<circle class="n" style="animation-delay:-{i*.61:.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}"/>'
        for f,s,z,dy,c in texts: nodes+=T(f,s,x,y+dy,z,c,anchor='middle',extra=f'stroke="{MAROON}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')
        i+=1
    for (x,y),(f,s,l) in zip(ring(6,255,150,-90),inner): node(x,y,GOLD,7,[(f,s,30,-18,CREAM)]+([(LAT,l,20,30,GOLD)] if l else []))
    for (x,y),s in zip(ring(8,400,225,-67),mid): node(x,y,GOLD,6,[(LAT,s,24,-15,GOLD)])
    for (x,y),s in zip(ring(7,520,285,-90+180/7),out): node(x,y,ROSE,6,[(LAT,s,24,-15,'#F0A3A6')])
    q=BoundsPen(DEV.gs); DEV.gs[DEV.shape('द')[0][0]].draw(q); k=118/DEV.u; bx=[v*k for v in q.bounds]
    c=f'<circle cx="{cx}" cy="{cy}" r="66" fill="{DEEP}" stroke="{GOLD}" stroke-width="4"/><path fill="{CREAM}" transform="translate({cx-(bx[0]+bx[2])/2:.1f} {cy+(bx[1]+bx[3])/2:.1f})" d="{DEV.path("द",0,0,118)}"/>'
    leg=''
    for (y,col,s) in ((590,GOLD,'Languages of Tripura'),(622,ROSE,'Bengali varieties of the region')): leg+=f'<circle cx="38" cy="{y}" r="6" fill="{col}"/>'+T(LAT,s,54,y+7,21,CREAM)
    svg('languages',W,H,b+lines+nodes+c+leg,css,'Fourteen languages of Tripura and seven regional varieties of Bengali, each sending a point of light into the Dahara seal at the centre')
from fontTools.pens.boundsPen import BoundsPen
# ---------- bytes per letter
def bytesg():
    W,H=1200,540; b=bg(W,H); css='@keyframes lit{0%,8%{opacity:.16}18%,86%{opacity:1}96%,100%{opacity:.16}}.b{animation:lit 7s ease-out infinite both}'
    rows=[(LAT,'Kokborok','Latin letters',GOLD),(BEN,'ককবরক','Bengali letters',ROSE),(CHA,'𑄌𑄋𑄴𑄟𑄳𑄦','Chakma letters',CREAM)]
    b+=T(LAT,'Some letters cost a model more than others',50,66,38)
    for r,(f,s,l,col) in enumerate(rows):
        y=150+r*112; by=len(s.encode()); b+=T(f,s,50,y+22,46 if f is LAT else 48,CREAM); b+=T(LAT,l,50,y+(62 if f is CHA else 54),20,GOLD); per=by//len(s); x=330
        for n in range(by):
            g=n//per; X=x+n*25+g*9; b+=f'<rect class="b" style="animation-delay:{n*.045+r*.25:.2f}s" x="{X}" y="{y-14}" width="20" height="44" fill="{col}"/>'
        b+=T(LAT,f'{by} bytes',X+38,y+18,27,CREAM)
    b+=T(LAT,'Many models read text as bytes. Each group of bars is one written character: one byte in Latin script,',50,482,21.5,CREAM)+T(LAT,'three in Bengali, four in Chakma. A tokenizer that knows these scripts can win that back.',50,511,21.5,CREAM)
    svg('bytes',W,H,b,css,'Bytes needed to write one name: Kokborok in Latin letters takes 8 bytes, the same name in Bengali letters takes 15, and Chakma in its own script takes 24')
# ---------- scale, area true
def scale():
    W,H=1200,560; b=bg(W,H); R=232; r40=R*math.sqrt(40/120); r21=R*math.sqrt(.021/120); cx,cy=300,284
    css='@keyframes br{50%{transform:scale(1.02)}}@keyframes ping{0%{transform:scale(1);opacity:.9}100%{transform:scale(9);opacity:0}}@keyframes da{to{stroke-dashoffset:-48}}.o{transform-origin:300px 284px;animation:br 7s ease-in-out infinite}.p{transform-origin:300px 440px;animation:ping 2.8s ease-out infinite}.d{stroke-dasharray:8 8;animation:da 4s linear infinite}'
    y21=440
    b+=f'<circle class="o" cx="{cx}" cy="{cy}" r="{R}" fill="{DEEP}" stroke="{ROSE}" stroke-width="2.5"/><circle class="d" cx="{cx}" cy="{cy-60}" r="{r40:.1f}" fill="{MAROON}" stroke="{GOLD}" stroke-width="3"/><circle class="p" cx="{cx}" cy="{y21}" r="{r21+1:.1f}" fill="none" stroke="#FFF6DC" stroke-width="1"/><circle cx="{cx}" cy="{y21}" r="{r21:.2f}" fill="#FFF6DC"/>'
    def it(y,x0,y0,col,n,t,s1,s2): return f'<path d="M{x0:.0f} {y0:.0f}L600 {y-10}H626" fill="none" stroke="{col}" stroke-width="1.6"/>'+T(LAT,n,640,y,40,col)+T(LAT,t,640+LAT.width(n,40)+16,y,26,CREAM)+T(LAT,s1,640,y+33,21,CREAM)+(T(LAT,s2,640,y+60,21,CREAM) if s2 else '')
    b+=it(100,cx+R*math.cos(-.85),cy+R*math.sin(-.85),ROSE,'120 billion','parameters','The shared ERA V5 model Sourav contributes to,','led by The School of AI.')
    b+=it(262,cx+r40,cy-60,GOLD,'40 billion','parameters','The India-first model we are writing a data','recipe for, in bharat-data-atlas.')
    b+=it(424,cx+5,y21,'#FFF6DC','21 million','parameters','The model we have trained and taken apart ourselves,','in moe-lab. Yes, it is the dot.')
    svg('scale',W,H,b,css,'Three model sizes drawn to scale by area: a 120 billion parameter shared model, a 40 billion parameter model being planned, and the 21 million parameter model trained in moe-lab, which is a tiny dot')
# ---------- the path
def path():
    W,H=1200,400; b=bg(W,H); st=[('Listen','Collect and check','real sentences','shoonya-tp'),('Measure','Decide what a','model should read','bharat-data-atlas'),('Build','Learn what is','worth scaling','moe-lab, attention'),('Adapt','Teach it new','knowledge cheaply','MEMo'),('Serve','Answer fast, on','small machines','nanoserve')]
    xs=[130+i*235 for i in range(5)]; y=122
    d=f'M{xs[0]} {y}'+''.join(f'C{xs[i]+80} {y+(-46 if i%2 else 46)} {xs[i+1]-80} {y+(-46 if i%2 else 46)} {xs[i+1]} {y}' for i in range(4))
    css='@keyframes hop{0%,100%{fill:#43101A}8%,20%{fill:#7C2430}32%{fill:#43101A}}.s{animation:hop 8s linear infinite}'
    b+=f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-opacity=".45" stroke-width="2.5"/>'
    for j in range(14): b+=f'<circle class="mv" r="{5 if j%7==0 else 3}" fill="{[GOLD,CREAM,ROSE][j%3]}"><animateMotion dur="8s" begin="-{j*8/14:.2f}s" repeatCount="indefinite" path="{d}"/></circle>'
    ic=['<path d="M-17 4v-8M-8.5 12v-24M0 19v-38M8.500 12v-24M17 4v-8" stroke-width="4" stroke-linecap="round"/>','<path d="M-18-12H18M-18 0H8M-18 12H-3" stroke-width="5" stroke-linecap="round"/>','<path d="M-15 15V-1H-1V15ZM1 15V-1H15V15ZM-7-3V-18H7V-3Z" stroke-width="3" stroke-linejoin="round"/>','<path d="M-17 0H-5M5 0H17M0-17V-5M0 5V17" stroke-width="4" stroke-linecap="round"/><circle r="5.500" stroke-width="3"/>','<path d="M-16-9L0 0L-16 9M3-9L19 0L3 9" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>']
    for i,(x,(t,a,c,p)) in enumerate(zip(xs,st)):
        b+=f'<circle class="s" style="animation-delay:{i*2-.6:.1f}s" cx="{x}" cy="{y}" r="44" fill="{DEEP}" stroke="{GOLD}" stroke-width="3"/><g transform="translate({x} {y})" fill="none" stroke="{CREAM}">{ic[i]}</g>'
        b+=T(LAT,t,x,220,34,CREAM,anchor='middle')+T(LAT,a,x,258,21,CREAM,anchor='middle')+T(LAT,c,x,284,21,CREAM,anchor='middle')+T(LAT,p,x,330,20,GOLD,anchor='middle')
    svg('path',W,H,b,css,'Five steps: listen, measure, build, adapt and serve, with the project that covers each')
# ---------- cards
def card(name,title,l1,l2,status,art,css=''):
    W,H=520,340; b=bg(W,H)+f'<g>{art}</g>'+f'<rect y="158" width="{W}" height="182" fill="{DEEP}"/>'+T(LAT,title,30,206,32,CREAM)+T(LAT,l1,30,243,21,CREAM)+(T(LAT,l2,30,270,21,CREAM) if l2 else '')+f'<circle cx="36" cy="307" r="5" fill="{GOLD}"/>'+T(LAT,status,50,313.5,19.5,GOLD)
    svg('card-'+name,W,H,b,css,f'{title}: {l1} {l2}. {status}')
def cards():
    rnd=random.Random(3)
    a=''.join(f'<rect x="{30+x*24}" y="{22+y*24}" width="20" height="20" fill="{[GOLD,ROSE,CREAM][(x*7+y*5)%3]}" class="f" style="animation-delay:{(x*.13+rnd.random()*1.6):.2f}s"/>' for x in range(19) for y in range(5))
    card('shoonya','Shoonya TP','Where people check and label sentences','in the languages of Tripura','In development',a,'@keyframes f{0%{opacity:.08}25%,80%{opacity:.95}100%{opacity:.08}}.f{animation:f 7s ease-in-out infinite both}')
    a='';x=30
    for i,(w,c) in enumerate(((150,GOLD),(96,ROSE),(74,CREAM),(60,'#B4552D'),(80,'#8E2F3B'))): a+=f'<g transform="translate({x} 0)"><rect class="s" style="animation-delay:-{i*1.3}s" y="36" width="{w-5}" height="88" fill="{c}"/></g>'; x+=w
    card('atlas','bharat-data-atlas','What should an India-first 40B model','read, and in what proportion?','Research and planning',a,'@keyframes s{0%,100%{transform:scaleY(.62)}50%{transform:scaleY(1)}}.s{transform-origin:0 124px;animation:s 6.5s ease-in-out infinite}')
    pts=[(40+i%22*21,30+i//22*21) for i in range(22*5)]
    a=''.join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{CREAM}" opacity=".14"/>' for x,y in pts)+''.join(f'<circle class="e" style="animation-delay:-{rnd.random()*4:.2f}s" cx="{x}" cy="{y}" r="6" fill="{GOLD if n%3 else ROSE}"/>' for n,(x,y) in enumerate(rnd.sample(pts,44)))
    card('era','era-v5-lab','Our fork of a shared 120B expert-mixture','model, led by The School of AI','In progress, shared effort',a,'@keyframes e{0%,55%,100%{opacity:0}15%,35%{opacity:1}}.e{animation:e 4s steps(8) infinite}')
    a='';ex=[(440,22+i*17) for i in range(8)]
    for i,(x,y) in enumerate(ex): a+=f'<path d="M190 82C300 82 320 {y} 430 {y}" fill="none" stroke="{GOLD}" stroke-opacity=".22" stroke-width="1.5"/><rect class="x" style="animation-delay:{[0,3,5,1,6,2,7,4][i]*.6:.1f}s" x="{x-8}" y="{y-6}" width="50" height="12" fill="{GOLD}"/>'
    for i in range(8): y=ex[[0,3,5,1,6,2,7,4].index(i)][1]; a+=f'<circle class="mv" r="5" fill="#FFF6DC" opacity="0"><animateMotion dur="4.8s" begin="{i*.6-.5:.1f}s" repeatCount="indefinite" path="M40 82H190C300 82 320 {y} 430 {y}" keyPoints="0;1;1" keyTimes="0;.12;1" calcMode="linear"/><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.12;.13;1" dur="4.8s" begin="{i*.6-.5:.1f}s" repeatCount="indefinite"/></circle>'
    a+=f'<path d="M172 82L190 64L208 82L190 100Z" fill="{ROSE}"/>'
    card('moe','moe-lab','A small model split into experts, then','balanced, grown and taken apart','Results published',a,'@keyframes x{0%,2%{opacity:1}30%,100%{opacity:.18}}.x{animation:x 4.8s linear infinite}')
    a=''.join(f'<rect class="r" style="animation-delay:{i*.28:.2f}s" x="{178+j*13.5:.1f}" y="{16+i*10.6:.1f}" width="11.5" height="8.6" fill="{GOLD if (i-j<3 or j<1 or (i-j)%4==0) else NIGHT}"/>' for i in range(12) for j in range(i+1))
    card('attention','attention-variants-lab','The major attention mechanisms since','2017, written from scratch','Code ready, GPU comparisons next',a,'@keyframes r{0%,6%{opacity:1}30%,100%{opacity:.45}}.r{animation:r 4s linear infinite}')
    a=''.join(f'<rect class="m" style="animation-delay:{i*.32:.2f}s" x="34" y="{22+i*17}" width="{[190,160,205,140,182,120,170][i]}" height="8" fill="{CREAM}"/>' for i in range(7))+f'<rect x="392" y="42" width="80" height="80" fill="{NIGHT}" stroke="{GOLD}" stroke-width="3"/>'+f'<rect class="k" x="400" y="50" width="64" height="64" fill="{GOLD}"/>'
    card('memo','MEMo','Put the knowledge in a small second','model, and leave the big one alone','First results',a,'@keyframes m{0%,20%{transform:none;opacity:.9}55%{transform:translate(355px,var(--d,0)) scaleX(.12);opacity:0}56%{transform:none;opacity:0}75%,100%{transform:none;opacity:.9}}.m{animation:m 5.5s ease-in infinite}@keyframes k{0%,25%{opacity:.15}65%,85%{opacity:1}100%{opacity:.15}}.k{animation:k 5.5s infinite}')
    a=''.join(f'<rect x="30" y="{24+i*30}" width="460" height="18" fill="{NIGHT}"/><rect class="p p{i}" x="30" y="{24+i*30}" width="460" height="18" fill="{GOLD if i==1 else ROSE}"/>' for i in range(4))
    card('system','system-one-from-scratch','A fast decision model that also says','how sure it is, in a single pass','First findings',a,'.p{transform-origin:30px 0}'+''.join(f'@keyframes p{i}{{0%,10%{{transform:scaleX(.25)}}35%,85%{{transform:scaleX({v})}}100%{{transform:scaleX(.25)}}}}.p{i}{{animation:p{i} 6s cubic-bezier(.3,1.3,.5,1) infinite}}' for i,v in enumerate((.12,.71,.11,.06))))
    a=f'<clipPath id="c"><rect x="30" y="14" width="460" height="132"/></clipPath><g clip-path="url(#c)"><g class="t">'
    for row in range(5):
        seq=[rnd.choice([70,110,150,90,130]) for _ in range(3)]; seq.append(460-sum(seq)); 
        for rep in range(2):
            x=30+rep*460
            for n,w in enumerate(seq): a+=f'<rect x="{x}" y="{18+row*26}" width="{w-6}" height="19" fill="{[GOLD,ROSE,CREAM,"#B4552D"][(n+row)%4]}"/>'; x+=w
    a+='</g></g>'
    card('nanoserve','nanoserve','A small serving engine: a new request','joins the moment another finishes','Engine works, GPU benchmarks next',a,'@keyframes t{to{transform:translateX(-460px)}}.t{animation:t 14s linear infinite}')
    a=''
    for i in range(6):
        ok=i<4; x=58+i*74; a+=(f'<path d="M{x+13} 82H{x+61}" stroke="{GOLD}" stroke-opacity=".4" stroke-width="2"/>' if i<5 else '')+f'<circle cx="{x}" cy="82" r="15" fill="{NIGHT}" stroke="{GOLD if ok else ROSE}" stroke-width="2"/><g class="q q{0 if ok else 1}" style="animation-delay:{i*.16:.2f}s">'+(f'<circle cx="{x}" cy="82" r="10" fill="{GOLD}"/>' if ok else f'<path d="M{x-7} 75l14 14m0-14l-14 14" stroke="{ROSE}" stroke-width="4"/>')+'</g>'
    card('glm','serve-glm-5-2','Guessing tokens ahead is faster,','until it is not. When does it stop paying?','Study design',a,'@keyframes q{0%,10%{opacity:0}25%,80%{opacity:1}95%,100%{opacity:0}}.q{animation:q 4.5s infinite both}')
    def curve(n):
        d=''; 
        for i in range(48):
            v=math.sin(i/47*math.pi*2.2)*.5+.5; v=round(v*n)/n if n else v; X=30+i*460/48; Y=134-v*106; d+=(f'M{X:.1f} {Y:.1f}' if not i else f'V{Y:.1f}')+f'H{X+460/48:.1f}'
        return d
    a=''.join(f'<path class="g" style="animation-delay:{i*2-6}s" d="{curve(n)}" fill="none" stroke="{c}" stroke-width="4"/>' for i,(n,c) in enumerate(((0,CREAM),(8,GOLD),(3,ROSE))))
    card('gemma','gemma-4-local-m6','How far can Gemma 4 be compressed','and still run well on a laptop?','In progress',a,'@keyframes g{0%{opacity:0}6%,30%{opacity:1}38%,100%{opacity:0}}.g{animation:g 6s infinite}@media (prefers-reduced-motion:reduce){.g{opacity:.6}}')
    a=f'<rect x="60" y="14" width="150" height="134" fill="{CREAM}"/>'+''.join(f'<rect x="76" y="{30+i*15}" width="{[70,118,110,118,90,116,60][i]}" height="6" fill="{MAROON}"/>' for i in range(7))+f'<rect class="l" x="50" y="14" width="170" height="4" fill="{ROSE}"/>'+''.join(f'<rect class="w" style="animation-delay:{i*.42:.2f}s" x="300" y="{26+i*16}" width="{[90,170,160,170,130,168,86][i]}" height="{11 if i==0 else 7}" fill="{GOLD}"/>' for i in range(7))
    card('ocr','slm-ocr-pipeline','Turns PDFs and photos into clean text','with small models you host yourself','Under construction',a,'@keyframes l{0%{transform:none}55%,100%{transform:translateY(130px)}}.l{animation:l 5.5s linear infinite}@keyframes w{0%,8%{opacity:0;transform:scaleX(0)}18%,90%{opacity:1;transform:none}100%{opacity:0}}.w{transform-origin:300px 0;animation:w 5.5s infinite both}')
    a=''.join(f'<g transform="translate({34+i*156} 24)"><rect width="140" height="112" fill="{NIGHT}"/><rect class="h h{i}" width="140" height="42"/><rect x="14" y="58" width="{[96,70,104][i]}" height="8" fill="{CREAM}"/><rect x="14" y="76" width="{[60,100,76][i]}" height="8" fill="{CREAM}" opacity=".6"/></g>' for i in range(3))
    card('occasio','Occasio','One platform, and every wedding or','festival gets a look of its own','In development',a,f'@keyframes h{{0%,28%{{fill:{GOLD}}}33%,61%{{fill:{ROSE}}}66%,95%{{fill:{CREAM}}}100%{{fill:{GOLD}}}}}.h{{fill:{GOLD};animation:h 9s infinite}}.h1{{animation-delay:-3s}}.h2{{animation-delay:-6s}}')
languages();bytesg();scale();path();cards()
