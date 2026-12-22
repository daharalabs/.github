import glob,math,uharfbuzz as hb,cairocffi as cairo
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.basePen import BasePen
import io,functools
MAROON,NIGHT,DEEP,GOLD,CREAM,ROSE='#5A1220','#2E0810','#43101A','#E9B44C','#F6E7C1','#D9606A'
class F:
    def __init__(s,p):
        t=TTFont(glob.glob(p,recursive=True)[0]); t.flavor=None; b=io.BytesIO(); t.save(b); s.t=TTFont(io.BytesIO(b.getvalue())); s.hb=hb.Font(hb.Face(b.getvalue())); s.u=t['head'].unitsPerEm; s.gs=s.t.getGlyphSet(); s.o=s.t.getGlyphOrder()
    def shape(s,txt):
        b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(s.hb,b); return [(s.o[i.codepoint],p.x_offset,p.y_offset,p.x_advance) for i,p in zip(b.glyph_infos,b.glyph_positions)]
    def width(s,txt,size,tr=0): g=s.shape(txt); return sum(a for *_,a in g)*size/s.u+tr*(len(g)-1)
    def path(s,txt,x,y,size,tr=0,anchor='start'):
        if anchor!='start': x-=s.width(txt,size,tr)*(1 if anchor=='end' else .5)
        k=size/s.u; d=''
        for n,ox,oy,a in s.shape(txt):
            p=SVGPathPen(s.gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); s.gs[n].draw(TransformPen(p,(k,0,0,-k,x+ox*k,y-oy*k))); d+=p.getCommands(); x+=a*k+tr
        return d
    def draw(s,c,txt,x,y,size,tr=0,anchor='start'):
        if anchor!='start': x-=s.width(txt,size,tr)*(1 if anchor=='end' else .5)
        k=size/s.u
        for n,ox,oy,a in s.shape(txt):
            s.gs[n].draw(TransformPen(CP(s.gs,c),(k,0,0,-k,x+ox*k,y-oy*k))); x+=a*k+tr
class CP(BasePen):
    def __init__(s,gs,c): super().__init__(gs); s.c=c
    def _moveTo(s,p): s.c.move_to(*p)
    def _lineTo(s,p): s.c.line_to(*p)
    def _curveToOne(s,a,b,c): s.c.curve_to(*a,*b,*c)
    def _closePath(s): s.c.close_path()
LAT=F('/tmp/f/**/marcellus-latin-400-normal.woff2'); DEV=F('/tmp/f/**/tiro-devanagari-sanskrit-devanagari-400-normal.woff2'); BEN=F('/tmp/f2/**/tiro-bangla-bengali-400-normal.woff2'); CHA=F('/tmp/f2/**/noto-sans-chakma-chakma-400-normal.woff2')
def rgb(h,a=1): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))+(a,)
def T(f,s,x,y,z,col=CREAM,tr=0,anchor='start',extra=''): return f'<path fill="{col}" d="{f.path(s,x,y,z,tr,anchor)}" {extra}/>'
RM='@media (prefers-reduced-motion:reduce){*{animation:none!important}.mv{display:none}}'
def svg(name,w,h,body,css='',label=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>{css}{RM}</style>{body}</svg>'
    open(f'assets/{name}.svg','w').write(s); return len(s)
