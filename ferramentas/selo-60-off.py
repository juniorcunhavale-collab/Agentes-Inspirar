import sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
src,dst,cxcol,cy,k=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
im=Image.open(src).convert('RGBA')
S=4; W,H=460,420; c=(W//2,H//2)
big=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(big)
rot=math.radians(8); N=18; pts=[]
for i in range(N*2):
    a=math.pi*i/N+rot; r=(165 if i%2==0 else 128)*S
    pts.append((c[0]*S+r*math.cos(a),c[1]*S+r*math.sin(a)))
d.polygon(pts,fill=(10,10,15,255))
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',92*S); gold=(255,196,61,255)
b1=d.textbbox((0,0),'60%',font=f); b2=d.textbbox((0,0),'OFF',font=f)
h1,h2=b1[3]-b1[1],b2[3]-b2[1]; gap=16*S; top=c[1]*S-(h1+gap+h2)/2
for t,b,y in (('60%',b1,top),('OFF',b2,top+h1+gap)):
    d.text((c[0]*S-(b[2]-b[0])/2-b[0],y-b[1]),t,font=f,fill=gold)
bw,bh=int(W*k),int(H*k); badge=big.resize((bw,bh),Image.LANCZOS)
sh=Image.new('RGBA',(bw,bh),(0,0,0,0)); sh.paste((0,0,0,70),(0,0),badge.split()[3]); sh=sh.filter(ImageFilter.GaussianBlur(6*k))
bx=int(cxcol-bw/2); by=int(cy-bh/2)
im.alpha_composite(sh,(bx+4,by+7)); im.alpha_composite(badge,(bx,by)); im.convert('RGB').save(dst)
print(im.size,bx,by,bw,bh)
