# Cibali Yangını'nın sesleri: hepsi sentez. Tulumbacılar söz söylemez, mırıldanır; eşya ve su da çizgi film gibi küçük, perdeli seslerle konuşur.
import numpy as np, subprocess, base64, json, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR=32000; rng=np.random.default_rng(7)
def nrm(x): return x/(np.abs(x).max()+1e-9)
def sz(x,f,t,o=2): return sosfilt(butter(o,np.array(f)/(SR/2) if np.ndim(f) else f/(SR/2),t,output='sos'),x)
def ekl(sn,*L):
    y=np.zeros(int(sn*SR))
    for t,x,v in L:
        i=int(t*SR); m=min(len(x),len(y)-i)
        if m>0: y[i:i+m]+=x[:m]*v
    return y
def z(sn): return np.arange(int(sn*SR))/SR
def gur(sn): return rng.normal(0,1,int(sn*SR))
ir=np.zeros(int(.5*SR)); ir[0]=1; k=np.arange(len(ir))/SR; ir+=sz(gur(.5),[300,3000],'band')*np.exp(-k/.09)*.035
def oda(x,sn,m=.6): return (fftconvolve(np.r_[x,np.zeros(int(.4*SR))],ir)*m+np.r_[x,np.zeros(int(.4*SR)+len(ir)-1)]*(1-m))[:int(sn*SR)]
def son(y,g=1.3,s=.05): y=np.tanh(nrm(y)*g); n=int(s*SR); y[-n:]*=np.linspace(1,0,n); return y
def mp3(y): return base64.b64encode(subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','56k','-map_metadata','-1','-f','mp3','-'],input=(np.clip(y,-1,1)*26000).astype('<i2').tobytes(),capture_output=True).stdout).decode()
o={}
def ekle(ad,*L):
    o[ad]=[mp3(y) for y in L]
    for i,x in enumerate(L): w=wave.open(f'/tmp/s_{ad}{i}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*30000).astype('<i2').tobytes()); w.close()
# ---- mırıltı: harmonikler ağız rezonansından geçer. U: [an, ünlü, perde, ses, nefes] ----
UN={'a':(720,1180,2450,1),'o':(470,820,2350,.95),'u':(340,760,2250,.8),'e':(520,1700,2450,.95),'i':(310,2050,2750,.75),'ı':(400,1350,2350,.8),'m':(250,1050,2150,.42),'l':(360,1050,2500,.6),'ü':(320,1550,2250,.75)}
def mir(U,k=1,ag=1,kir=.012,tiz=3300):
    n=int(U[-1][0]*SR); t=np.arange(n)/SR; T=[u[0] for u in U]; al=lambda f: np.interp(t,T,[f(u) for u in U]); F1,F2,F3,AG=[al(lambda u,i=i: UN[u[1]][i]) for i in range(4)]; w=np.hanning(int(.018*SR)); w/=w.sum(); yu=lambda x: np.convolve(np.pad(x,len(w)//2,'edge'),w,'same')[len(w)//2:][:n]
    F1,F2,F3=[yu(f)*ag for f in (F1,F2,F3)]; f0=yu(al(lambda u:u[2]))*k*(1+kir*np.sin(2*np.pi*(5.2+rng.uniform(-.5,.5))*t+rng.uniform(0,6))+yu(rng.normal(0,.05,n))); a=yu(al(lambda u:u[3]))*AG; h_=yu(al(lambda u:u[4])); fz=2*np.pi*np.cumsum(f0)/SR; y=np.zeros(n)
    rez=lambda f: 1/(1+((f-F1)/95)**2)+.62/(1+((f-F2)/130)**2)+.28/(1+((f-F3)/190)**2)+.018
    for h in range(1,int(tiz/f0.min())+1): f=h*f0; y+=np.sin(h*fz+h*h*.35)*rez(f)*h**-.62*(f<tiz*1.05)
    ne=sz(gur(n/SR+.01)[:n],[700,4200],'band'); y=y*a+ne*h_*.5; return sz(y,120,'high')
# takım: aynı mırıltıyı dört ayrı gırtlak
def takim(U,sn,G=((1,1,1,0),(.75,.93,.7,.02),(1.26,1.07,.5,.012),(1.5,1.13,.32,.03)),m=.55,g=1.35): return son(oda(ekl(sn,*[(t,nrm(mir(U,k,a)),v) for k,a,v,t in G]),sn+.25,m),g,.12)
D3=146.8; P=lambda s: D3*2**(s/12)
def hece(b,f,sn,ci=.8,ka='u'): return [(0,b,f*.93,0,.9),(.035,b,f,.35,.5),(.07,b,f*1.03,1,.06),(sn*.6,b,f,.9,.03),(sn*.86,ka,f*ci,.35,.02),(sn,ka,f*ci*.95,0,0)]
# koşu ezgisi: her iki adımda bir hece. Hey-hop, hım-hım; dört heceden sonra perde iner, başa döner
SES=[('e',0,.3,'i'),('o',0,.24,'u'),('e',3,.3,'i'),('o',2,.24,'u'),('m',5,.3,'m'),('m',3,.28,'m'),('e',2,.3,'i'),('o',-2,.26,'u')]
ekle('hele',*[takim(hece(b,P(s),sn,.94,ka),sn+.12) for b,s,sn,ka in SES])
# savulun! sözü değil ezgisi: "sa-vu-luuun"
def sav(s,uz): f=P(s); return [(0,'a',f,0,1.5),(.07,'a',f,.1,1.2),(.1,'a',f*1.12,1,.05),(.2,'a',f*1.16,1,.02),(.235,'u',f*1.2,.3,.1),(.27,'u',f*1.3,1,.03),(.36,'u',f*1.34,.95,.02),(.4,'l',f*1.42,.55,0),(.44,'u',f*1.5,1,.02),(.44+uz,'u',f*1.42,.95,.02),(.52+uz,'m',f*1.25,.5,0),(.64+uz,'m',f*1.1,0,0)]
ekle('savulun',takim(sav(4,.2),1),takim(sav(6,.24),1.05),takim(sav(2,.3),1.1))
# köşklü uzaktan: "yan-gın vaaar"
def yv(s): f=P(s); return [(0,'i',f,0,.1),(.04,'i',f,.6,.05),(.09,'a',f*1.05,1,.02),(.26,'a',f*1.05,.9,0),(.31,'m',f*1.02,.5,0),(.36,'ı',f*1.12,.9,0),(.5,'m',f*1.1,.4,0),(.57,'u',f*1.3,.5,.05),(.62,'a',f*1.5,1,.02),(1.05,'a',f*1.46,.95,.02),(1.25,'a',f*1.2,.4,.05),(1.4,'a',f,0,0)]
ekle('yanginvar',son(oda(nrm(mir(yv(9),1,1.05,.02)),1.75,.75),1.3,.3))
def imd(): f=P(17); return [(0,'i',f,0,.1),(.04,'i',f*1.05,1,.03),(.14,'m',f,.5,0),(.22,'m',f*1.02,.5,0),(.25,'a',f*1.3,1,.05),(.42,'a',f*1.36,1,.03),(.5,'a',f*1.1,.2,.1),(.55,'a',f*1.2,.9,.05),(.75,'a',f*.95,.6,.05),(.88,'a',f*.8,0,0)]
ekle('imdat',son(oda(nrm(mir(imd(),1,1.2,.03,3900)),1.1,.5),1.3,.2))
ekle('hoyda',takim(hece('a',P(3),.2,1.15,'i')[:-1]+[(.2+a,b,c,d,e) for a,b,c,d,e in hece('i',P(5),.16,1,'i')[2:]]+[(.42+a,b,c,d,e) for a,b,c,d,e in hece('o',P(8),.3,.8,'u')],.95))
# itiş sesi: tulumbaya her basışta kısık "hıh", kalkarken "ho"
ekle('hih',takim(hece('ı',P(-1),.17,.8,'ı'),.3,g=1.1),takim(hece('o',P(2),.17,.85,'u'),.3,g=1.1))
ekle('of',takim([(0,'o',P(7),0,.6),(.05,'o',P(8),1,.1),(.2,'u',P(3),.8,.1),(.36,'u',P(-3),.3,.5),(.45,'u',P(-4),0,.4),(.52,'u',P(-4),0,0)],.65))
# ürken ahali: her biri ayrı perdeden "aa!", "hii!"
def urk(): return son(oda(ekl(1,*[(rng.uniform(0,.16),nrm(mir([(0,b,P(s),0,.5),(.05,b,P(s+3),1,.1),(.16,b,P(s+6),1,.05),(.34,b,P(s+1),.5,.1),(.46,b,P(s-3),0,0)],1,a,.03)),v) for b,s,a,v in (('a',5,1,1),('i',14,1.15,.6),('e',10,1.1,.7),('a',0,.93,.8),('o',12,1.18,.5))]),1.2,.55),1.35,.2)
ekle('urkme',urk(),urk())
ekle('sevinc',son(oda(ekl(1.5,*[(rng.uniform(0,.1),nrm(mir([(0,'e',P(s),0,.5),(.06,'e',P(s+2),1,.05),(.5,'e',P(s+5),1,.03),(.95,'i',P(s+4),.8,.03),(1.25,'i',P(s),0,0)],1,a,.02)),v) for s,a,v in ((0,.95,1),(4,1,.8),(7,1.05,.7),(12,1.15,.5),(16,1.2,.35))]),1.8,.6),1.3,.3))
# ---- eşya: vurunca çınlayan küçük gövdeler. M: (oran, güç, sönüm) ----
def cin(f,sn,M,vur=.25,dus=0): t=z(sn); y=sum(a*np.sin(2*np.pi*(f*r*t+dus*f*r*.02*(1-np.exp(-t/.02))))*np.exp(-t/d) for r,a,d in M); return y*np.minimum(1,t/.0012)+sz(gur(sn),[1200,5000],'band')*np.exp(-t/.004)*vur
AH=[(1,1,.07),(2.76,.4,.035),(5.4,.15,.018)]; CO=[(1,1,.13),(2.3,.6,.09),(3.9,.4,.06),(5.8,.2,.03)]; ME=[(1,1,.4),(2.01,.6,.3),(2.98,.5,.22),(4.2,.35,.15),(5.43,.2,.1)]
def tom(f,sn=.2,d=.05): t=z(sn); return np.sin(2*np.pi*(f*t+f*.018*(1-np.exp(-t/.018))*1.6))*np.exp(-t/d)*np.minimum(1,t/.0015)
# adım: tokmaklı küçük davul gibi, sağ sol ayrı perde
ekle('kosadim',*[son(oda(ekl(.2,(0,tom(a),1),(.012,tom(a*1.3),.45),(0,cin(b,.1,AH),.3),(.05,cin(b*1.26,.08,AH),.14)),.32,.35),1.2,.1) for a,b in ((98,430),(82,380),(104,455),(86,395))])
def lik(f,sn=.12,y=1.9): t=z(sn); return np.sin(2*np.pi*np.cumsum(f*(1+(y-1)*(t/sn)**1.6))/SR)*np.sin(np.pi*np.minimum(1,t/sn))**1.2
def fis(sn,a,b,m=.4): t=z(sn); q=t/sn; e=np.where(q<m,(q/m)**1.5,(1-(q-m)/(1-m))**1.6); return (sz(gur(sn),[a,b],'band'))*e
ekle('yalpa',*[son(oda(ekl(.5,(0,nrm(fis(.26,500,2600)),.55),(.05,lik(f),.8),(.14,lik(f*1.35,.1),.6),(.23,lik(f*.85,.12),.45)),.6,.4),1.15,.1) for f in (330,390,290)])
ekle('testik',*[son(oda(ekl(.9,(0,tom(150),.5),(0,cin(620*q,.4,CO,.7),1),*[(.05+i*.055+rng.uniform(0,.02),cin(q*f,.3,CO,.3),.6-.05*i) for i,f in enumerate((1240,980,1480,830,1110,700,930))]),1.1,.5),1.3,.2) for q in (1,.88)])
ekle('kufek',*[son(oda(ekl(.9,(0,tom(105,.3,.09),1),(0,cin(260*q,.3,AH,.6),1),*[(.09+i*.075,cin(q*f,.25,AH,.3),.75-.08*i) for i,f in enumerate((330,250,390,290,210,240))]),1.1,.45),1.35,.2) for q in (1,1.14)])
t=z(2); ekle('cokme',son(oda(ekl(2.1,(0,sz(gur(2),[35,240],'band')*np.exp(-t/.5)*np.minimum(1,t/.03),1.4),(0,np.sin(2*np.pi*np.cumsum(150*np.exp(-t/.5)+38)/SR)*np.exp(-t/.55),1),*[(.05+i*.085*(1+i*.03),cin(f,.3,AH,.5),.85-.045*i) for i,f in enumerate((520,410,470,350,390,300,330,250,280,205,230,170))]),2.4,.6),1.5,.5))
# tulumba: kol iner "gıy", su çıkar "fış". Sağ ve sol iki ayrı nota
def gicir(f1,f2,sn=.13): t=z(sn); f=np.linspace(f1,f2,len(t))*(1+.03*np.sin(2*np.pi*31*t)); return sz(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6,[500,2600],'band')*np.sin(np.pi*t/sn)
ekle('pompa',*[son(oda(ekl(.42,(0,nrm(gicir(a,b)),.28),(.06,tom(c,.2,.06),1),(.07,cin(c*4,.12,AH),.3),(.1,nrm(fis(.26,900,5200,.25)),.42),(.13,lik(c*3.4,.09),.3)),.5,.3),1.25,.1) for a,b,c in ((640,900,110),(900,620,92))])
def dongu(y,c=.4): c=int(c*SR); x=y[:-c].copy(); f=np.linspace(0,1,c); x[:c]=x[:c]*np.sqrt(f)+y[-c:]*np.sqrt(1-f); return x
t=z(2.4); ekle('fisir',np.tanh(nrm(dongu(sz(gur(2.4),[900,5200],'band')*(1+.25*np.sin(2*np.pi*9*t))+sz(gur(2.4),[250,700],'band')*.8*(1+.5*np.sin(2*np.pi*4*t))))*1.2))
t=z(5.2); y=nrm(sz(gur(5.2),[50,330],'band')*(1+.5*np.sin(2*np.pi*.6*t)+.35*np.sin(2*np.pi*1.7*t+1)))+.35*nrm(sz(gur(5.2),[400,1300],'band')*(1+.6*np.sin(2*np.pi*2.3*t)))
for _ in range(34): i=int(rng.uniform(0,len(y)-5000)); c=cin(rng.uniform(700,2100),.05,AH,.4); y[i:i+len(c)]+=c*rng.uniform(.12,.4)
ekle('harlama',np.tanh(nrm(dongu(y))*1.4))
ekle('puf',son(oda(ekl(.5,(0,nrm(fis(.4,180,1500,.3)),1),(0,tom(120,.25,.08),.5)),.6,.3),1.2,.1))
ekle('cingir',son(oda(ekl(1.7,*[(i*.17,cin(f,.9,ME,.2),1-.1*i) for i,f in enumerate((880,1175,880,1175,880,1175))]),2,.45),1.2,.4))
ekle('kanca',son(oda(ekl(.6,(0,cin(1320,.5,ME,.5),1),(.07,cin(1760,.45,ME,.3),.6)),.75,.4),1.2,.2))
# horozun mırıltısı: ü-ürü-üüü
f=520; ekle('horozm',son(oda(nrm(mir([(0,'ü',f,0,.1),(.05,'ü',f,1,.05),(.2,'ü',f*1.1,.9,.03),(.25,'ü',f*1.1,.1,.05),(.3,'u',f*1.35,1,.03),(.42,'u',f*1.35,.2,.03),(.47,'ü',f*1.62,1,.03),(1,'ü',f*1.5,.9,.04),(1.25,'u',f*1.05,0,.05)],1,1.45,.02,5200)),1.5,.5),1.2,.25))
open('../yeni/js/kayitlar3.js','w').write('// Yangın sesleri. muzik/yangin.py yazar: hepsi sentez, mırıltı ve oyun efektleri.\nObject.assign(KAYIT, '+json.dumps(o)+');\n'); print({k:[len(x)//1024 for x in v] for k,v in o.items()}, sum(len(x) for v in o.values() for x in v)//1024,'KB')
