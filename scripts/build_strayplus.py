from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import pathops

SRC='src/Stray-Regular.otf'
UP=57            # letters sat below baseline
R,K=85.7,.5523   # dot radius (matches period)
T=42.857         # outline weight (matches lowercase)

f=TTFont(SRC);gs=f.getGlyphSet()
order=f.getGlyphOrder();cmap=dict(f.getBestCmap())
recs,adv={},{}
for n in order:
    p=RecordingPen();gs[n].draw(TransformPen(p,(1,0,0,1,0,0 if n=='.notdef' else UP)))
    recs[n],adv[n]=p,gs[n].width
for n in 'three four five six seven eight nine'.split(): adv[n]=721

def rect(p,x0,y0,x1,y1,hole=False):
    pts=[(x0,y1),(x0,y0),(x1,y0),(x1,y1)]
    if hole: pts.reverse()
    p.moveTo(pts[0]);[p.lineTo(q) for q in pts[1:]];p.closePath()

def dot(p,x,y,r=R):
    k=r*K
    p.moveTo((x+r,y))
    p.curveTo((x+r,y+k),(x+k,y+r),(x,y+r));p.curveTo((x-k,y+r),(x-r,y+k),(x-r,y))
    p.curveTo((x-r,y-k),(x-k,y-r),(x,y-r));p.curveTo((x+k,y-r),(x+r,y-k),(x+r,y))
    p.closePath()

def bar(p,a,b):  # capsule, axis aligned
    (x0,y0),(x1,y1)=a,b
    dot(p,x0,y0);dot(p,x1,y1)
    if y0==y1: rect(p,x0,y0-R,x1,y0+R)
    else: rect(p,x0-R,y0,x0+R,y1)

def add(ch,name,width,draw):
    p=RecordingPen();draw(p)
    path=pathops.Path();p.replay(path.getPen());path.simplify(clockwise=False)
    out=RecordingPen();path.draw(out)
    order.append(name);recs[name],adv[name]=out,width;cmap[ord(ch)]=name

y0,y1=14+UP,586+UP
def zero(p):     # hollow "1": one cell, nothing in it
    rect(p,73,263,262,451);rect(p,73+T,263+T,262-T,451-T,True)

L=70+R; M=357
def vb(p,x,y0,y1,flat=''):   # flat = 'top' / 'bot', other ends round
    a=y0 if flat=='bot' else y0+R; z=y1 if flat=='top' else y1-R
    rect(p,x-R,a,x+R,z)
    if flat!='bot': dot(p,x,a)
    if flat!='top': dot(p,x,z)
def hb(p,x0,x1,y,flat=''):   # flat = 'l' / 'r'
    a=x0 if flat=='l' else x0+R; z=x1 if flat=='r' else x1-R
    rect(p,a,y-R,z,y+R)
    if flat!='l': dot(p,a,y)
    if flat!='r': dot(p,z,y)
def poly(p,*q): p.moveTo(q[0]);[p.lineTo(i) for i in q[1:]];p.closePath()

add(' ','space',330,lambda p:None)
add('0','zero',334,zero)
add(',','comma',312,lambda p:vb(p,L,-143,171,'top'))
add(':','colon',312,lambda p:(dot(p,L,R),dot(p,L,500)))
add("'",'quotesingle',312,lambda p:vb(p,L,430,714,'top'))
add('"','quotedbl',542,lambda p:(vb(p,L,430,714,'top'),vb(p,L+230,430,714,'top')))
add('-','hyphen',490,lambda p:hb(p,70,420,M,'l'))
add('_','underscore',712,lambda p:hb(p,70,642,R,'l'))
add('+','plus',771,lambda p:(dot(p,L,M),vb(p,L+230,143,571),dot(p,L+460,M)))
add('=','equal',612,lambda p:(hb(p,70,542,477,'l'),hb(p,70,542,237,'r')))
add('!','exclam',542,lambda p:(vb(p,L,250,714,'top'),vb(p,L+230,250,714,'top'),dot(p,L+115,R)))
add('?','question',570,lambda p:(hb(p,70,500,628,'l'),vb(p,500-R,271,714-R,''),dot(p,285,R)))
add('/','slash',520,lambda p:poly(p,(70,0),(240,0),(450,714),(280,714)))
add('(','parenleft',440,lambda p:(rect(p,70,0,70+2*R,714),hb(p,70,370,714-R,'l'),hb(p,70,370,R,'l')))
add(')','parenright',440,lambda p:(rect(p,370-2*R,0,370,714),hb(p,70,370,714-R,'r'),hb(p,70,370,R,'r')))

cmap[0xA0]='space';cmap[0x2019]='quotesingle'

cs,mt={},{}
for n in order:
    pen=T2CharStringPen(adv[n],None);recs[n].replay(pen);cs[n]=pen.getCharString()
    b=BoundsPen(None);recs[n].replay(b);mt[n]=(adv[n],round(b.bounds[0]) if b.bounds else 0)

fb=FontBuilder(1000,isTTF=False)
fb.setupGlyphOrder(order);fb.setupCharacterMap(cmap)
fb.setupCFF('StrayPlus-Regular',{'FullName':'Stray Plus'},cs,{})
fb.setupHorizontalMetrics(mt)
fb.setupHorizontalHeader(ascent=850,descent=-200,lineGap=0)
fb.setupNameTable({'familyName':'Stray Plus','styleName':'Regular','fullName':'Stray Plus',
 'psName':'StrayPlus-Regular','version':'Version 1.100','copyright':f['name'].getDebugName(0)})
fb.setupOS2(version=4,sTypoAscender=850,sTypoDescender=-200,sTypoLineGap=0,usWinAscent=850,usWinDescent=200,
 sxHeight=714,sCapHeight=714,fsSelection=0x40|0x80)
fb.setupPost()
out='fonts/StrayPlus-Regular'
fb.save(out+'.otf')
w=TTFont(out+'.otf');w.flavor='woff2';w.save(out+'.woff2')

