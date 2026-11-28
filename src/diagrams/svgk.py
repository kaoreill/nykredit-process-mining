import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import *
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
class S:
    def __init__(s,w,h,y0=0): s.w,s.h,s.y0=w,h,y0; s.b=[]
    def add(s,x): s.b.append(x)
    def text(s,x,y,t,size=14,fill=INK,anchor='middle',weight=400,family='Inter',extra=''):
        s.add(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{esc(t)}</text>')
    def label(s,x,y,t,size=13,fill=INK2,anchor='middle',weight=400,halo=True):
        h='stroke="#ffffff" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if halo else ''
        s.text(x,y,t,size,fill,anchor,weight,extra=h)
    def svg(s):
        defs='''<defs>'''+''.join(f'<marker id="ar{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="17" markerHeight="17" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in [BLUE,ORANGE,RED,GREY,INK,NAVY,'#7d8ad6','#3b4257','#9aa3b5'])+''.join(f'<marker id="as{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in [BLUE,ORANGE,RED,GREY,INK,NAVY,'#3b4257','#9aa3b5'])+'</defs>'
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {s.y0} {s.w} {s.h}" width="100%">{defs}'+'\n'.join(s.b)+'</svg>'
    def path(s,d,color,w,dash=None,arrow=True,op=1):
        a=(f'marker-end="url(#{"as" if w<=3.2 else "ar"}{color[1:]})"') if arrow else ''
        da=f'stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {da} {a} stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')
