import sys,subprocess,random
from kit import *
W,H,FPS,TT=1000,440,20,8.0; N=int(FPS*TT)
random.seed(7); CX,CY=232,220
let=[(DEV,c) for c in 'अआइउएकखगघचजटडतदनपबमयरलवशसह']+[(BEN,c) for c in 'অআইএকখগঘচজটডতদনপবমরলশসহ']+[(CHA,c) for c in '𑄃𑄇𑄈𑄉𑄌𑄎𑄑𑄓𑄖𑄘𑄚𑄛𑄝𑄟𑄢𑄣𑄥𑄦']
P=[]
for i in range(620):
    f,c=random.choice(let); r=(random.random()**.62)*760+26; z=random.random()
    P.append((f,c,r,random.random()*math.tau,(.10+34/(r+90))*(.8+.4*z),7+15*z*z+4,.28+.62*z,random.choices([GOLD,CREAM,ROSE],[5,4,2])[0],random.random()))
ease=lambda x:0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
# cached glyph paths
paths={}
def glyph(c,f,ch):
    if (id(f),ch) not in paths:
        f.draw(c,ch,0,10*.35,10,anchor='middle'); paths[(id(f),ch)]=c.copy_path(); c.new_path()
    return paths[(id(f),ch)]
gx=DEV.path; S=640; k=S/DEV.u
from fontTools.pens.boundsPen import BoundsPen
q=BoundsPen(DEV.gs); DEV.gs[DEV.shape('द')[0][0]].draw(q); bx=[v*k for v in q.bounds]
def frame(t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgba(*rgb(MAROON)); c.paint()
    out=ease((t-6.35)/.55); back=t>6.9
    # letters: a slow galaxy, drawn into one point, then released from it
    for f,ch,r,a0,w,z,al,col,u in P:
        if t<3.1:
            d=u*.35+r/760*.35; p=max(0,min(1,(t-1.5-d*.8)/(1.05))); g=p*p*p; th=a0+w*t+g*2.6; rr=r*(1-g)
            if p>=1: continue
        elif back:
            p=min(1,max(0,(t-6.9-u*.12)/.98)); g=1-(1-p)**3; th=a0+w*(t-TT)-(1-g)*2.6; rr=r*g
            if p<=0: continue
        else: continue
        x=CX+(rr*math.cos(th))*1.15; y=CY+rr*math.sin(th)*.62
        if not(-20<x<W+20 and -20<y<H+20): continue
        zz=z*(.35+.65*min(1,rr/120))/10
        c.save(); c.translate(x,y); c.scale(zz,zz); c.append_path(glyph_path(f,ch)); c.set_source_rgba(*rgb(col,al)); c.fill(); c.restore()
    # the point
    pt=ease((t-1.7)/1.2)*(1-ease((t-2.95)/.5)) if t<4 else ease((t-6.6)/.3)*(1-ease((t-6.95)/.5))
    if pt>0:
        g=cairo.RadialGradient(CX,CY,0,CX,CY,70*pt+1); g.add_color_stop_rgba(0,1,.97,.86,pt); g.add_color_stop_rgba(.12,1,.9,.6,.8*pt); g.add_color_stop_rgba(1,*rgb(GOLD,0)); c.set_source(g); c.paint()
    # the seal
    o=ease((t-2.85)/.75)*(1-out)
    if o>0:
        R=150*o; c.save(); c.translate(CX,CY); c.arc(0,0,R,0,math.tau); c.set_source_rgba(*rgb(DEEP,.55*o)); c.fill()
        sw=ease((t-2.85)/1.0); c.set_line_width(7*o); c.set_source_rgba(*rgb(GOLD)); c.arc(0,0,R,-math.pi/2,-math.pi/2+math.tau*sw+.001); c.stroke()
        q=.47*o*ease((t-3.05)/.7)
        if q>0.01: c.scale(q,q); DEV.draw(c,'द',-(bx[0]+bx[2])/2,(bx[1]+bx[3])/2,S); c.set_source_rgba(*rgb(CREAM)); c.fill()
        c.restore()
    x=440
    for i,ch in enumerate('Dahara Labs'):
        a=ease((t-3.55-i*.05)/.5)*(1-ease((t-6.2)/.35)); 
        if a>0 and ch!=' ': LAT.draw(c,ch,x,226,92); c.set_source_rgba(*rgb(CREAM,a)); c.fill()
        x+=LAT.width(ch,92)
    a=ease((t-4.35)/.6)*(1-ease((t-6.2)/.35))
    if a>0: LAT.draw(c,'Exploring the latent space',444,282,33,.6); c.set_source_rgba(*rgb(GOLD,a)); c.fill()
    return s
_s=cairo.ImageSurface(cairo.FORMAT_RGB24,8,8); _c=cairo.Context(_s)
def glyph_path(f,ch): return glyph(_c,f,ch)
if __name__=='__main__':
    if len(sys.argv)>1:
        import cv2,numpy as np
        fr=[]
        for t in map(float,sys.argv[1:]): s=frame(t); fr.append(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3].copy())
        n=len(fr); cv2.imwrite('/tmp/hero.png',np.vstack([np.hstack(fr[i:i+2]) for i in range(0,n,2)]))
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','split[a][b];[a]palettegen=max_colors=64:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0','/tmp/hero_raw.gif'],stdin=subprocess.PIPE)
        for i in range(N): p.stdin.write(bytes(frame((5.0+i/FPS)%TT).get_data()))
        p.stdin.close(); p.wait(); frame(5.5).write_to_png('assets/hero-still.png')
