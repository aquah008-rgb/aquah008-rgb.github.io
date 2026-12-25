import sys,re,json
from PIL import Image,ImageDraw,ImageFont
S=open('/home/claude/index_v151.html').read();A='/home/claude/kageblade/assets/spr/'
def runs():
    R={}
    m=re.search(r'const SPRUN=(\{.*?\]\]\});?',S,re.S);txt=m.group(1)
    R.update(json.loads(txt))
    for k,v in re.findall(r'SPRUN\.([a-z]+)=(\[\[.*?\]\]);',S):R[k]=json.loads(v)
    for k,v in re.findall(r'SPRUN\["?([a-z]+)"?\]=(\[\[.*?\]\]);',S):R[k]=json.loads(v)
    ef=re.search(r'const EF=(\{.*?\});?\n',S,re.S).group(1)
    try:
        E=json.loads(ef)
        for k,v in E.items():
            if 'r' in v:R[k]=v['r']
    except Exception as e:print('EF',e)
    for k in ('hanz','kuro'):R[k]=json.loads(re.search(r'EF\.'+k+r'=(\{.*?\});',S).group(1))['r']
    return R
RN=runs()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
def crop(id,i):
    x,y,w,h=RN[id][i][0],0,RN[id][i][1],RN[id][i][2];im=Image.open(A+id+'_r.webp').convert('RGBA');return im.crop((int(x),0,int(x+w),int(h)))
def grid(im,z,name,st=20):
    W,H=round(im.width*z),round(im.height*z);b=Image.new('RGBA',(W+26,H+16),(150,150,160,255));b.alpha_composite(im.resize((W,H),Image.LANCZOS),(26,16));d=ImageDraw.Draw(b)
    for x in range(0,im.width+1,st):
        X=26+x*z;d.line((X,16,X,16+H),fill=(255,255,0,255) if x%100==0 else (0,60,255,110),width=1)
        if x%40==0:d.text((X-8,2),str(x),fill='black',font=F)
    for y in range(0,im.height+1,st):
        Y=16+y*z;d.line((26,Y,26+W,Y),fill=(255,255,0,255) if y%100==0 else (0,60,255,110),width=1)
        if y%40==0:d.text((1,Y-6),str(y),fill='black',font=F)
    d.text((32,20),name,fill='red',font=F);return b.convert('RGB')
if __name__=='__main__':
    z=float(sys.argv[1]);L=[a.split(':') for a in sys.argv[3:]];T=[grid(crop(a[0],int(a[1]) if len(a)>1 else 0),z,':'.join(a)) for a in L]
    c=Image.new('RGB',(sum(t.width for t in T)+6*len(T),max(t.height for t in T)));x=0
    for t in T:c.paste(t,(x,0));x+=t.width+6
    c.save(sys.argv[2],quality=90);print(c.size)
