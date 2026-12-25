import re,json,sys
from PIL import Image,ImageDraw,ImageFont
S=open('/home/claude/kageblade/index.html').read();D='/home/claude/kageblade/assets/duel/'
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
def arr(txt):return json.loads(txt)
def metas():
    M={}
    i=S.index('const DBD={')
    seg=S[i:i+9000]
    dfr=arr(re.search(r'DFR=(\[\[.*?\]\])',S).group(1));dbf=arr(re.search(r'DBF=(\[\[.*?\]\])',S).group(1))
    o=seg[seg.index(' oni:{'):seg.index(' tengu:{')];M['oni']=dict(a=dfr,b=dbf,s=arr(re.search(r'sf:(\[\[.*?\]\])',o).group(1)))
    def g(t):return dict(a=arr(re.search(r'\bfr:(\[\[.*?\]\])',t).group(1)),b=arr(re.search(r'\bbf:(\[\[.*?\]\])',t).group(1)),s=arr(re.search(r'\bsf:(\[\[.*?\]\])',t).group(1)))
    M['tengu']=g(seg[seg.index(' tengu:{'):])
    for k in('mukuro','kurozane','hanzaki'):j=S.index('DBD.'+k+'=');M[k]=g(S[j:j+3000])
    return M
if __name__=='__main__':
    M=metas();z=.6
    for b in sys.argv[1:]:
        for s,n in(('a','atk'),('b','base'),('s','swing')):
            im=Image.open(D+f'{b}_{n}.webp').convert('RGBA');T=[]
            for i,f in enumerate(M[b][s]):
                x,w,h=int(f[0]),int(f[1]),int(f[2]);c=im.crop((x,0,x+w,h));W,H=round(w*z),round(h*z);t=Image.new('RGBA',(W+4,H+4),(120,170,130,255));t.alpha_composite(c.resize((W,H),Image.LANCZOS));d=ImageDraw.Draw(t)
                for gx in range(0,w,20):d.line((gx*z,0,gx*z,H),fill=(255,255,0,255) if gx%100==0 else (0,40,255,70))
                for gy in range(0,h,20):d.line((0,gy*z,W,gy*z),fill=(255,255,0,255) if gy%100==0 else (0,40,255,70))
                for gx in range(0,w,100):d.text((gx*z+1,0),str(gx),fill='black',font=F)
                for gy in range(100,h,100):d.text((1,gy*z),str(gy),fill='black',font=F)
                d.text((W-26,2),f'{n[0]}{i}',fill='red',font=F);T.append(t.convert('RGB'))
            rows=[T[:4],T[4:]];W=max(sum(t.width+4 for t in r) for r in rows);H=sum(max([t.height for t in r]+[0])+4 for r in rows);C=Image.new('RGB',(W,H),(60,60,60));y=0
            for r in rows:
                x=0
                for t in r:C.paste(t,(x,y));x+=t.width+4
                y+=max([t.height for t in r]+[0])+4
            C.save(f'/tmp/h_{b}_{s}.jpg',quality=84);print(b,s,C.size,len(T))
