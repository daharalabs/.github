import sys,json,subprocess,numpy as np
from kit import *
FPS=15
def mix(a,b,t): a,b=rgb(a),rgb(b); return tuple(a[i]+(b[i]-a[i])*t for i in range(3))+(1,)
def enc(name,W,H,frames,still,cols=48,start=0):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf',f'split[a][b];[a]palettegen=max_colors={cols}:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',f'/tmp/{name}_raw.gif'],stdin=subprocess.PIPE)
    for s in frames: p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait(); still.write_to_png(f'assets/{name}-still.png')
def new(W,H): s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgba(*rgb(MAROON)); c.paint(); return s,c
def tx(c,s,x,y,z,col=CREAM,a=1,anchor='start',f=LAT): f.draw(c,s,x,y,z,anchor=anchor); c.set_source_rgba(*rgb(col,a)); c.fill()
# ---- experts: real loads from moe-lab logs/full
R='/home/claude/scan/moe-lab/logs/full/'
def load(n):
    L=[json.loads(l) for l in open(R+n+'.jsonl')]; A=np.array([[l['counts'] for l in r['layers']] for r in L],float); return A/A.mean(-1,keepdims=True),[r['tokens'] for r in L]
EW,EH=1000,560
A0,tok=load('bal-none'); A1,_=load('sh-linear-bias-g1e-3')
def cell(v): return mix(NIGHT,'#A33A3F',min(1,v)) if v<1 else mix('#A33A3F','#FFE2A0',min(1,(v-1)/2.2))
def experts(f):
    i=min(len(tok)-1,int(f)); u=min(1,f-i) if i<len(tok)-1 else 0; s,c=new(EW,EH)
    for A,y,t in ((A0,62,'No balancing'),(A1,302,'With a balancer')):
        B=A[i]*(1-u)+A[min(i+1,len(tok)-1)]*u; tx(c,t,40,y-14,25)
        idle=int((B<.1).sum()); tx(c,f'{idle} of 768 experts nearly idle',960,y-14,22,GOLD,anchor='end')
        for l in range(12):
            for e in range(64): c.rectangle(40+e*14.4,y+l*15.6,13.2,14.4); c.set_source_rgba(*cell(B[l,e])); c.fill()
    M=(tok[i]*(1-u)+tok[min(i+1,len(tok)-1)]*u)/1e6; c.rectangle(40,520,920,5); c.set_source_rgba(*rgb(NIGHT)); c.fill(); c.rectangle(40,520,920*M/30,5); c.set_source_rgba(*rgb(GOLD)); c.fill()
    tx(c,f'{M:.0f} million tokens read',40,550,20); return s
# ---- attention: which earlier tokens each token reads
n=24; AW,AH=1000,520
def pat(fn): return np.array([[1. if j<=i and fn(i,j) else 0 for j in range(n)] for i in range(n)])
k=5
PT=[('2017','Full attention','Every token reads every token before it.',pat(lambda i,j:1)),
 ('2019','Sparse Transformer','Read nearby tokens, then every fifth.',pat(lambda i,j:i-j<k or (i-j)%k==0)),
 ('2020','Sliding window','Read only the last five tokens.',pat(lambda i,j:i-j<k)),
 ('2023','StreamingLLM','The last five, plus the first two as anchors.',pat(lambda i,j:i-j<k or j<2))]
sm=lambda x:0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
SEG=2.6
def attn(t):
    g=int(t/SEG)%4; u=(t%SEG); s,c=new(AW,AH); a,b=PT[g],PT[(g+1)%4]; C=18; x0,y0=40,44
    for i in range(n):
        for j in range(i+1):
            m=sm((u-1.75-(i+j)/(2*n)*.35)/.45); v=a[3][i,j]*(1-m)+b[3][i,j]*m; sweep=max(0,1-abs(u/1.5*n-i)/2.2) if u<1.6 else 0
            c.rectangle(x0+j*C,y0+i*C,C-2.4,C-2.4); base=mix(NIGHT,GOLD,v); c.set_source_rgba(*(base[l]+(rgb('#FFF6DC')[l]-base[l])*sweep*.75*v for l in range(4))); c.fill()
    for z,al in ((a,1-sm((u-1.8)/.3)),(b,sm((u-2.2)/.3))):
        if al<=0: continue
        tx(c,z[0],540,130,34,GOLD,al); tx(c,z[1],540,184,46,CREAM,al); tx(c,z[2],540,232,21.5,CREAM,al*.85)
    N0=a[3].sum()*(1-sm((u-1.8)/.7))+b[3].sum()*sm((u-1.8)/.7); full=PT[0][3].sum()
    tx(c,f'{N0:.0f} lookups',540,340,34); c.rectangle(540,362,420,10); c.set_source_rgba(*rgb(NIGHT)); c.fill(); c.rectangle(540,362,420*N0/full,10); c.set_source_rgba(*rgb(GOLD)); c.fill()
    tx(c,f'for {n} tokens, out of {full:.0f} with full attention',540,404,20,CREAM,.8); return s
if __name__=='__main__':
    if len(sys.argv)>1: experts(6).write_to_png('/tmp/e0.png'); experts(90).write_to_png('/tmp/e1.png'); attn(0.7).write_to_png('/tmp/a0.png'); attn(SEG+1).write_to_png('/tmp/a1.png'); attn(SEG*2+1).write_to_png('/tmp/a2.png'); attn(SEG*3+1).write_to_png('/tmp/a3.png')
    else:
        T=len(tok)-1; fr=[T*(i/90)**1.5 for i in range(91)]+[T]*22
        enc('experts',EW,EH,(experts(f) for f in fr),experts(T),40)
        enc('attention',AW,AH,(attn(i/FPS) for i in range(int(SEG*4*FPS))),attn(1.0),32)
