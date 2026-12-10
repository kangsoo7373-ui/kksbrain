# After make_audio.py: writes the list of recorded clips (hashes.json) into index.html's AUD set.
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))
hs=json.load(open(os.path.join(H,'hashes.json')))
p=os.path.join(H,'index.html');s=open(p,encoding='utf-8').read()
s,n=re.subn(r"const AUD=new Set\('[0-9a-f ]*'\.split\(' '\)\);","const AUD=new Set('"+' '.join(hs)+"'.split(' '));",s)
assert n==1,'AUD line not found';open(p,'w',encoding='utf-8').write(s);print('AUD',len(hs))
