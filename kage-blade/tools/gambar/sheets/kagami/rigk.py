# boneka lari Kagami: badan + kaki dekat (paha, betis, telapak) dari pose lari ke-0
import sys,json,os;sys.path.insert(0,'/home/claude/rig')
from PIL import Image
import view,ann
ID,SRC,META=(sys.argv[1:4]+['kagami','kagami_r.webp','run_meta0.json'][len(sys.argv)-1:]) if len(sys.argv)<4 else sys.argv[1:4]
M=json.load(open(META));view.RN[ID]=M;S=Image.open(SRC).convert('RGBA')
view.crop=lambda id,i:S.crop((M[i][0],0,M[i][0]+M[i][1],M[i][2]))
exec(open(ID+'_ann.py').read())
import cut;cut.crop=view.crop;cut.RN=view.RN;cut.OUT='/home/claude/sheets/kagami/out/';os.makedirs(cut.OUT,exist_ok=True);cut.build([ID])
