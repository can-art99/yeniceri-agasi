# Cibali koşusunun ve yangının sesleri: gerçek kayıtlar (CC0: Kenney, OpenGameArt) üst üste bindirilir.
# Bağırışlar: Türkçe konuşma sentezi, WORLD ile perdesi ve uzunluğu bağırışa çekilir, dört nefer birlikte bağırır.
import numpy as np, subprocess, base64, json, os, sys
from scipy.signal import butter, sosfilt, fftconvolve
SR=32000; D='../sfx/public/sounds/'; rng=np.random.default_rng(11); T_='/tmp/tts/'
def oku(f,hiz=1): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+f+'.mp3','-ac','1','-af',f'asetrate=44100*{hiz},aresample={SR},silenceremove=start_periods=1:start_threshold=-45dB','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,'<i2')/32768
def nrm(x): return x/(np.abs(x).max()+1e-9)
def sz(x,f,t,o=2): return sosfilt(butter(o,np.array(f)/(SR/2) if np.ndim(f) else f/(SR/2),t,output='sos'),x)
def mix(L,sn):
    y=np.zeros(int(sn*SR))
    for t,x,v in L:
        i=int(t*SR); m=min(len(x),len(y)-i)
        if m>0: y[i:i+m]+=x[:m]*v
    return y
# dar sokak: iki ahşap cephe arası, kısa ve sıkı yansıma
ir=np.zeros(int(.7*SR)); ir[0]=1
for t,v in ((.021,.34),(.037,.3),(.058,.22),(.083,.2),(.121,.13),(.17,.1)): ir[int(t*SR)]=v
k=np.arange(len(ir))/SR; kuy=sz(rng.normal(0,1,len(ir)),[250,4200],'band')*np.exp(-k/.13)*.03; kuy[:int(.02*SR)]=0; ir+=kuy
def sokak(x,m=1): y=fftconvolve(np.r_[x,np.zeros(int(.5*SR))],ir); return x_m(x,y,m)
def x_m(x,y,m): z=y*m; z[:len(x)]+=x*(1-m); return z
def son(y,db=1.3,son_=.06): y=np.tanh(nrm(y)*db); n=int(son_*SR); y[-n:]*=np.linspace(1,0,n); return y
def mp3(y,k='64k'): return base64.b64encode(subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a',k,'-map_metadata','-1','-f','mp3','-'],input=(np.clip(y,-1,1)*26000).astype('<i2').tobytes(),capture_output=True).stdout).decode()
o={}; ham={}
def ekle(ad,*L): ham[ad]=L; o[ad]=[mp3(y) for y in L]
# koşan dört nefer: her adımda ayaklar birkaç milisaniye arayla taşa iner, topuk gümü, kösele ve sandığın sarsıntısı
tas=[nrm(oku(f'impact-sounds/footstep_concrete_00{i}',.86)) for i in range(5)]; kos=[nrm(oku(f'rpg-audio/footstep0{i}',.9)) for i in range(8)]; tht=[nrm(oku(f'impact-sounds/impactWood_light_00{i}',.62)) for i in range(5)]
gic=[nrm(oku(f'rpg-audio/creak{i}',1.25)) for i in (1,2,3)]; su=[nrm(oku(f'opengameart/splash-{i}',1.15)) for i in range(1,6)]
def adim(i):
    L=[]
    for n in range(4):
        t=.012+abs(rng.normal(0,.017))+(n%2)*.02; L+=[(t,tas[(i+n)%5],rng.uniform(.55,1)*(1 if n<2 else .6)),(t+.004,kos[(i*3+n)%8],.45)]
    gum=np.sin(2*np.pi*(72*np.arange(int(.12*SR))/SR+6*np.exp(-np.arange(int(.12*SR))/SR/.012)/6))*np.exp(-np.arange(int(.12*SR))/SR/.032)
    L+=[(.014,gum,.5),(.03,tht[i%5],.2),(.02,sz(gic[i%3][int(.05*SR):int(.3*SR)],700,'high'),.13)]
    if i%2: L.append((.05,sz(su[i%5],500,'high')[:int(.3*SR)],.16))
    return son(sokak(mix(L,.4),.8)[:int(.62*SR)],1.5,.2)
ekle('kosadim',*[adim(i) for i in range(8)])
ekle('yalpa',*[son(sokak(mix([(0,gic[i],.7),(.03,su[i+1],.8),(.05,nrm(oku(f'rpg-audio/cloth{i+1}',.8)),.6),(.1,tht[i],.35)],.75),.8)[:int(1*SR)],1.3,.25) for i in range(3)])
cm=[nrm(oku(f'impact-sounds/impactGlass_heavy_00{i}',.55)) for i in range(5)]; cl=[nrm(oku(f'impact-sounds/impactGlass_light_00{i}',.6)) for i in range(5)]
def testi(i): return son(sokak(mix([(0,sz(cm[i],2600,'low'),1),(0,nrm(oku(f'impact-sounds/impactPlank_medium_00{i}',.7)),.7),(.02,su[i],.8)]+[(.05+rng.uniform(0,.5),sz(cl[n%5],3200,'low'),rng.uniform(.1,.34)) for n in range(11)],1),.8)[:int(1.3*SR)],1.6,.3)
ekle('testik',testi(0),testi(2))
def tahta(i): return son(sokak(mix([(0,nrm(oku(f'impact-sounds/impactWood_heavy_00{i}',.75)),1),(.02,nrm(oku(f'opengameart/wood_chop-{i+1}',.8)),.8),(.05,nrm(oku('opengameart/crate_break-1',.9)) if os.path.exists(D+'opengameart/crate_break-1.mp3') else nrm(oku(f'impact-sounds/impactPlank_medium_00{i}',.8)),.8)]+[(.12+rng.uniform(0,.45),nrm(oku(f'impact-sounds/impactWood_medium_00{n%5}',.8)),rng.uniform(.12,.4)) for n in range(7)],1),.8)[:int(1.3*SR)],1.6,.3)
ekle('kufek',tahta(0),tahta(2))
def cokme():
    L=[(0,sz(rng.normal(0,1,int(2.4*SR)),[35,170],'band')*np.exp(-np.arange(int(2.4*SR))/SR/.75),1.6),(0,gic[1],.6)]
    for n in range(46): t=.12+rng.beta(1.3,3)*1.9; L.append((t,nrm(oku(['impact-sounds/impactWood_heavy_00','impact-sounds/impactPlank_medium_00','impact-sounds/impactWood_medium_00'][n%3]+str(n%5),rng.uniform(.5,.85))),rng.uniform(.25,.9)*np.exp(-t*.6)))
    for n in range(8): L.append((.5+rng.uniform(0,1.5),sz(cl[n%5],3000,'low'),.2))
    return son(sokak(mix(L,2.7),.8)[:int(2.9*SR)],1.8,.7)
ekle('cokme',cokme())
# tulumba: kol gıcırtısı, piston gümü, supabın şakı, suyun emilişi
def pompa(i): f=sz(rng.normal(0,1,int(.3*SR)),[500,2600],'band')*np.sin(np.linspace(0,np.pi,int(.3*SR)))**2; return son(mix([(0,sz(gic[i%3][int(.04*SR):int(.3*SR)],500,'high'),.35),(.05,nrm(oku(f'impact-sounds/impactWood_heavy_00{i}',.8 if i%2 else .9)),.9),(.07,nrm(oku(f'impact-sounds/impactMetal_medium_00{i}',.75)),.3),(.05,f,.16),(.08,sz(su[i],400,'high')[:int(.25*SR)],.28)],.5),1.4,.15)
ekle('pompa',*[pompa(i) for i in range(4)])
# ---- bağırışlar ----
import sherpa_onnx, pyworld as pw
from scipy.signal import resample_poly
def ses(m):
    d=f'{T_}{m}/vits-piper-tr_TR-{m}-medium/'; return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=d+f'tr_TR-{m}-medium.onnx',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data'))))
TT={m:ses(m) for m in ('fahrettin','fettah')}
def soyle(m,t,hz=.8):
    a=TT[m].generate(t,sid=0,speed=hz); x=resample_poly(np.array(a.samples),SR,a.sample_rate); e=np.where(np.abs(x)>.02)[0]; return x[max(0,e[0]-300):e[-1]+1500].astype(np.float64)
# bağırış: perde yukarı ve dik, sonu uzar, gırtlak sertleşir (tiz harmonikler açılır), rezonans hafif yukarı
def bagir(x,f_hedef,uzat=1.05,form=1.05,son_uzat=1.4,dus=.86):
    f0,t=pw.harvest(x,SR,f0_floor=60,f0_ceil=400); sp=pw.cheaptrick(x,f0,t,SR); ap=pw.d4c(x,f0,t,SR); n=len(f0)
    w=np.ones(n)*uzat; b=int(n*.62); w[b:int(n*.93)]*=son_uzat; c=np.cumsum(w); idx=np.interp(np.arange(int(c[-1])),c,np.arange(n)); i0=np.clip(np.round(idx).astype(int),0,n-1)
    F=f0[i0].copy(); sp=sp[i0]; ap=ap[i0]; v=F>0; q=np.linspace(0,1,len(F)); med=np.median(f0[f0>0]); kon=np.interp(q,[0,.18,.55,.8,1],[.82,1,1.06,1.02,dus]); F[v]=f_hedef*kon[v]*(F[v]/med)**.35*(1+.012*np.sin(2*np.pi*5.6*q[v]*len(F)*.005)+rng.normal(0,.006,v.sum()))
    N=sp.shape[1]; fr=np.arange(N)*SR/2/(N-1); kay=np.clip(np.arange(N)/form,0,N-1); sp=np.array([np.interp(kay,np.arange(N),s) for s in sp]); eg=10**(np.interp(fr,[0,300,900,2600,4500,9000,16000],[-9,-4,4,9,7,-1,-8])/10); sp=np.ascontiguousarray(sp*eg)
    y=pw.synthesize(F,sp,np.ascontiguousarray(ap),SR); y=nrm(y); return np.tanh(y*2.2)*.8
def koro(t,L,sn,m=.75,sok=1.5):
    X=[(o_,bagir(soyle(s,t,h),f,u),v) for o_,s,h,f,u,v in L]; return son(sokak(sz(mix(X,sn),140,'high'),m)[:int((sn+.35)*SR)],sok,.3)
# baş nefer önde ve anlaşılır, öbürleri arkasında kısık: hep birden aynı güçte bağırınca söz boğuluyor
ekip=lambda k,h=.85:[(0,'fahrettin',h,216*k,1.06,1),(.012,'fahrettin',h,188*k,1.06,.42),(.018,'fettah',.7,236*k,1.02,.3)]
ekle('savulun',koro('Savulun!',ekip(1),1.1,.42),koro('Savulun!',ekip(1.1,.8),1.1,.42),koro('Savulun, savulun!',ekip(.95,1),1.6,.42))
ekle('yanginvar',koro('Yangın var!',[(0,'fahrettin',.7,232,1.2,1)],1.7,.55),koro('Yangın var!',[(0,'fahrettin',.7,205,1.15,1)],1.7,.65))
ekle('imdat',koro('İmdat!',[(0,'fettah',.7,262,1.1,1)],1.1,.45))
ekle('hoyda',koro('Haydi!',ekip(1),.9,.4))
# ürken kalabalık: gerçek kalabalık kaydı kısa bir hava ile, üstüne kaçışan ayaklar
kl=nrm(oku('opengameart/crowd-1',1.12)); zr=np.minimum(1,np.arange(len(kl))/SR/.05)*np.exp(-np.maximum(0,np.arange(len(kl))/SR-.5)/.35); ekle('urkme',son(sokak(mix([(0,kl*zr,1)]+[(.12+i*.075+rng.uniform(0,.03),tas[i%5],.35) for i in range(10)],1.3),.8)[:int(1.6*SR)],1.3,.3))
# uzakta büyüyen yangın: gerçek ateş kaydı kalınlaştırılır, çıtırtı ve uğultu üstüne; başı sonu birbirine geçer
a=nrm(oku('opengameart/campfire-1',.7)); n=int(5.2*SR); a=np.resize(a,n); u=np.arange(n)/SR; ug=sz(rng.normal(0,1,n),[40,260],'band'); ug*=1+.45*np.sin(2*np.pi*.6*u)+.3*np.sin(2*np.pi*1.7*u+1); y=sz(a,120,'high')*.9+nrm(ug)*.55
for _ in range(38): i=int(rng.uniform(0,n-3000)); c=rng.normal(0,1,900)*np.exp(-np.arange(900)/rng.uniform(40,190)); y[i:i+900]+=sz(c,1200,'high')*rng.uniform(.1,.45)
c=int(.5*SR); z=y[:-c].copy(); f=np.linspace(0,1,c); z[:c]=z[:c]*np.sqrt(f)+y[-c:]*np.sqrt(1-f); o['harlama']=[mp3(np.tanh(nrm(z)*1.5))]; ham['harlama']=[z]
open('../yeni/js/kayitlar3.js','w').write('// Yangın sesleri. muzik/yangin.py yazar: CC0 kayıtlar ve Türkçe bağırışlar.\nObject.assign(KAYIT, '+json.dumps(o)+');\n'); print({k:[len(x)//1024 for x in v] for k,v in o.items()})
import wave
for k_,L in ham.items():
    for i,x in enumerate(L):
        w=wave.open(f'/tmp/tts/{k_}{i}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(nrm(x),-1,1)*30000).astype('<i2').tobytes()); w.close()
