import json
from PIL import Image,ImageDraw
A=Image.open('/home/claude/kageblade/assets/spr/kagami_f.webp').convert('RGBA');B=Image.open('/home/claude/kageblade/assets/spr/kagsk_f.webp').convert('RGBA');a=json.load(open('../kagami/fight_meta.json'));b=json.load(open('fight_meta.json'))
W,H=360,430;S=Image.new('RGB',(W*7,H*2),(96,104,120))
for i in range(7):
    for r in range(2):
        c=Image.new('RGBA',(W,H),(96,104,120,255))
        for IM,m,al in((A,a[i],1 if r==0 else .45),(B,b[i],0 if r==0 else .6)):
            if not al:continue
            f=IM.crop((m[0],0,m[0]+m[1],m[2]));f.putalpha(f.getchannel('A').point(lambda v:int(v*al)));t=Image.new('RGBA',(W,H));t.paste(f,(round(170-m[3]),round(400-m[4])));c.alpha_composite(t)
        if r==0:pass
        d=ImageDraw.Draw(c);d.line([(0,400),(W,400)],fill=(255,220,0));d.line([(170,0),(170,H)],fill=(255,220,0,90));S.paste(c.convert('RGB'),(i*W,r*H))
S.save('/tmp/cmp.png')
S2=Image.new('RGB',(W*7,H),(96,104,120))
for i in range(7):
    c=Image.new('RGBA',(W,H),(96,104,120,255));m=b[i];f=B.crop((m[0],0,m[0]+m[1],m[2]));c.alpha_composite(f,(max(0,round(170-m[3])),max(0,round(400-m[4]))));d=ImageDraw.Draw(c);d.line([(0,400),(W,400)],fill=(255,220,0));S2.paste(c.convert('RGB'),(i*W,0))
S3=Image.new('RGB',(W*7,H*3));S3.paste(S,(0,0));S3.paste(S2,(0,H*2));S3.save('/tmp/cmp.png');print(S3.size)
