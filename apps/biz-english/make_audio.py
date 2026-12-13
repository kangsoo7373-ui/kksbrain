# Regenerates audio/*.mp3 from the app's sentences. Needs texts.json (extracted from index.html) and the edge-tts package.
import asyncio,json,os,edge_tts
import sys
HERE=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(os.path.join(HERE,'texts.json')))
F={'Nasrin','Shirin','Farzana','Sultana'};
def voice(r):
    if r=='me':return 'en-US-GuyNeural'
    if r=='key':return 'en-US-AriaNeural'
    if r=='Laura':return 'en-GB-SoniaNeural'
    if r=='Tan':return 'en-SG-WayneNeural'
    if r=='Park':return 'en-US-ChristopherNeural'
    return 'en-IN-NeerjaNeural' if r in F else 'en-IN-PrabhatNeural'
def fnv(s):
    h=0x811c9dc5;b=s.encode('utf-16-le')
    for i in range(0,len(b),2):
        h^=b[i]|(b[i+1]<<8);h=(h*0x01000193)&0xffffffff
    return '%08x'%h
seen={}
for t in T:
    seen.setdefault(t['text'],voice(t['role']))
OUT=os.path.join(HERE,'audio')
P=os.environ.get('HTTPS_PROXY')
sem=asyncio.Semaphore(6);fails=[]
async def one(text,v):
    f=f'{OUT}/{fnv(text)}.mp3'
    if os.path.exists(f) and os.path.getsize(f)>1000:return
    async with sem:
        for k in range(4):
            try:
                await edge_tts.Communicate(text,v,proxy=P).save(f)
                if os.path.getsize(f)>1000:return
            except Exception as e:err=e
            await asyncio.sleep(1+k*2)
        fails.append(text)
async def main():
    await asyncio.gather(*[one(t,v) for t,v in seen.items()])
asyncio.run(main())
hs=sorted(fnv(t) for t in seen)
assert len(set(hs))==len(hs),'hash collision'
json.dump(hs,open(os.path.join(HERE,'hashes.json'),'w'))
print('done',len(seen),'fails',len(fails),fails[:3])
