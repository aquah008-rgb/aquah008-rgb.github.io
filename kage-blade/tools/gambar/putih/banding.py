# bandingkan isi artifact (hasil list_files) dengan folder kerja: python3 banding.py berkas.json index_lama.html
import json,hashlib,os,glob,sys
t=json.load(open(sys.argv[1]));L={f['path']:f.get('sha256') for f in json.loads(t[0]['text'])['files']};h=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest();K='/home/claude/kageblade/'
loc={os.path.relpath(p,K):h(p) for p in glob.glob(K+'**/*',recursive=True) if os.path.isfile(p)};ub=sorted(p for p in L if p in loc and L[p]!=loc[p])
print('hidup',len(L),'lokal',len(loc),'berubah',ub,'baru',[p for p in loc if p not in L],'hilang',[p for p in L if p not in loc],'| index hidup = index lama:',L['index.html']==h(sys.argv[2]))
