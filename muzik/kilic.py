# kılıç şakırtısı ve kalkan: Kenney (CC0) metal darbe ve bıçak kayıtları üst üste bindirilir, çeliğin çınlaması eklenir
import numpy as np, subprocess, base64, json, sys
SR=32000; D='../sfx/public/sounds/'; rng=np.random.default_rng(3)
def oku(f,hiz=1): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+f+'.mp3','-ac','1','-af',f'asetrate=44100*{hiz},aresample={SR},silenceremove=start_periods=1:start_threshold=-45dB','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,'<i2')/32768
def mix(L,n):
    y=np.zeros(n)
    for t,x,v in L: i=int(t*SR); m=min(len(x),n-i); y[i:i+m]+=x[:m]*v
    return y
def cin(f0,d,n): u=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f0*r*(1+rng.uniform(-.01,.01))*u+rng.uniform(0,6))*np.exp(-u/(d*q)) for r,a,q in ((1,1,1),(1.51,.7,.8),(2.32,.8,.6),(3.09,.5,.45),(4.17,.4,.3),(5.4,.3,.2)))*np.minimum(1,u/.001)
def yaz(y): y=np.tanh(y/np.abs(y).max()*1.4); y[-2000:]*=np.linspace(1,0,2000); return base64.b64encode(subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','-map_metadata','-1','-f','mp3','-'],input=(y*24000).astype('<i2').tobytes(),capture_output=True).stdout).decode()
o={'cakis':[],'kalkan':[],'at':[],'su':[]}
for i,(f0,h) in enumerate(((1850,1.25),(2140,1.4),(1620,1.12),(2380,1.5),(1980,1.3))):
    n=int(SR*.75); y=mix([(0,oku(f'impact-sounds/impactMetal_light_00{i}',h),.9),(.004,oku(f'impact-sounds/impactMetal_medium_00{(i+2)%5}',h*.95),.55),(0,cin(f0,.26,n),.17),(.03,oku('rpg-audio/knifeSlice2' if i%2 else 'rpg-audio/knifeSlice',1.15),.4)],n)
    if i in (1,3): y+=mix([(.085,oku(f'impact-sounds/impactMetal_light_00{(i+1)%5}',h*1.1),.5),(.085,cin(f0*1.12,.2,n)[:n-3000],.1)],n)
    o['cakis'].append(yaz(y))
for i in range(2): n=int(SR*.5); o['kalkan'].append(yaz(mix([(0,oku(f'impact-sounds/impactPlate_heavy_00{i}',.95),.8),(0,oku(f'impact-sounds/impactWood_heavy_00{i}',.9),.8)],n)))
o['at'].append(yaz(mix([(0,oku('opengameart/horse-1'),1)],int(SR*1.6)))); o['su'].append(yaz(mix([(0,oku('opengameart/water_flow-1'),1)],int(SR*3))))
open('../yeni/js/kayitlar2.js','w').write('// Savaş ve su kayıtları (CC0: Kenney, OpenGameArt). muzik/kilic.py yazar.\nObject.assign(KAYIT, '+json.dumps(o)+');\n'); print({k:[len(x)//1024 for x in v] for k,v in o.items()})
