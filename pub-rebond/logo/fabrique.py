# logo Rebond Motion : tout en traces (aucune police a installer)
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D=sys.argv[1]+'/';F=TTFont('f/outfit.ttf');G=F.getGlyphSet();cm=F.getBestCmap();U=F['head'].unitsPerEm;H=F['hmtx']
def texte(t,x,y,s,tr=-.012):
    k=s/U;d='';x0=None
    for c in t:
        g=cm[ord(c)];p=SVGPathPen(G,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));G[g].draw(TransformPen(p,(k,0,0,-k,x,y)));d+=p.getCommands();x+=H[g][0]*k+tr*s
    return d,x-tr*s
N,B,BL='#111218','#ffffff','#3b5bff'
# le symbole, dans une boite 93 x 100 : tige + quart de cercle (epaisseur 26) puis la balle (diametre 32)
def sym(x,y,h,c,b=BL):k=h/100;return f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f})"><path d="M0 100V56A53 53 0 0 1 53 3V29A27 27 0 0 0 26 56V100Z" fill="{c}"/><circle cx="77" cy="16" r="16" fill="{b}"/></g>'
def svg(n,w,h,c,bg=None):open(D+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}">'+(f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else '')+c+'</svg>\n')
for n,c in(('noir',N),('blanc',B)):
    svg('symbole-'+n,93,100,sym(0,0,100,c))
    d,x=texte('rebond motion',122,97,96);svg('logo-'+n,x-3,100,sym(0,0,97,c)+f'<path d="{d}" fill="{c}"/>')
    a,xa=texte('rebond',116,43.5,60);b,xb=texte('motion',116,100,60);svg('logo-2-lignes-'+n,max(xa,xb)-2,101,sym(0,0,100,c)+f'<path d="{a}{b}" fill="{c}"/>')
s=520;svg('profil-noir',1080,1080,sym((1080-s*.93)/2+6,(1080-s)/2,s,B),N);svg('profil-bleu',1080,1080,sym((1080-s*.93)/2+6,(1080-s)/2,s,B,B),BL)
