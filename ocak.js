'use strict';
const key='yeni-ocak-v2';
const fresh=()=>({name:'Mehmet',origin:0,hair:1,style:0,color:0,growth:10,hat:true,joined:false,sound:true,week:1,day:1,energy:3,cash:35,experience:0,hits:0,kos:0,jobs:0,care:false,sword:0,shield:0,aga:'',total:0,orders:0,skin:1,hue:0,face:0,nose:0,eye:0,brow:1,height:175,weight:77,cut:0,chapter:0,practice:0});
let me=fresh(),audio,notice,edit=false,saveOK=true;
try{me={...me,...JSON.parse(localStorage.getItem(key)||'{}')}}catch{}
function save(){try{localStorage.setItem(key,JSON.stringify(me))}catch{saveOK=false}}
function tone(h=440,t=.06,end=h/2,type='sine'){
 if(!me.sound)return;
 try{audio??=new (window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume();
 let osc=audio.createOscillator(),g=audio.createGain(),s=audio.currentTime;
 osc.type=type;osc.frequency.value=h;osc.frequency.exponentialRampToValueAtTime(end,s+t);
 g.gain.setValueAtTime(.11,s);g.gain.exponentialRampToValueAtTime(.001,s+t);
 osc.connect(g);g.connect(audio.destination);osc.start();osc.stop(s+t)}catch{}
}
const btn=(id,label,cls='',title='',extra='')=>'<button type="button" class="'+cls+'" data-act="'+id+'" '+(title?'aria-label="'+title+'" title="'+title+'"':'')+' '+extra+'>'+label+'</button>';
function toast(t){clearTimeout(notice);$('toast').textContent=t;$('toast').className='show';notice=setTimeout(()=>$('toast').className='',2400)}
function safe(n){return n.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')}
const rivals=['Kara İlyas','Pala Rüstem','Deli Hüseyin','Sarı Ali','Bostancı Halil','Genç Osman'];
function rankings(day=me.day){
 const score=p=>p.growth+p.hits*4+p.kos*14+p.jobs*24;
 let rows=rivals.map((name,i)=>{let x=day*(1-i*.14);return {name,growth:Math.min(100,Math.floor(8+7*x+me.week*3)),hits:Math.floor(1.7*x),kos:Math.floor(.85*x),jobs:Math.floor(x*1.65)}});
 rows.push({...me,mine:true});return rows.map(p=>({...p,points:score(p)})).sort((a,b)=>b.points-a.points||b.kos-a.kos||b.growth-a.growth||b.jobs-a.jobs||b.hits-a.hits)
}
const level=()=>Math.min(5,Math.floor(me.experience/4)+1);
const bar=(n,c='')=>'<span class="bar '+c+'"><i style="width:'+n+'%"></i></span>';
const money=n=>'<span class="money" data-cash="'+n+'">'+icon('coin')+n+' akçe</span>';
function ranks(){
 let list=rankings(),leader=list[0];
 pop('<h2>Ağalık Yarışı</h2><div class="hint">'+me.week+'. hafta · '+me.day+'. gün · Örnek rakipler</div><p>'+(me.aga?'Görevdeki ağa <b>'+(me.aga==='@'?safe(me.name):me.aga)+'</b>':'İlk ağa 7. günün sonunda seçilecek.')+'</p><table><thead><tr><th>Nefer</th><th>Bıyık</th><th>İsabet</th><th>Bayılt.</th><th>Görev</th><th>Puan</th></tr></thead><tbody>'+list.map((r,i)=>'<tr '+(r.mine?'class="mine"':'')+'><td>'+(i+1)+'. '+safe(r.name)+(r.mine?' (sen)':'')+'</td><td>'+r.growth+'</td><td>'+r.hits+'</td><td>'+r.kos+'</td><td>'+r.jobs+'</td><td>'+r.points+'</td></tr>').join('')+'</tbody></table><p class="hint">Her gürlük puanı 1, isabet 4, bayıltma 14, görev 24 puan. Eşitlikte önce bayıltma, ardından bıyık gürlüğü öne geçer.</p>'+btn('close','Avluya Dön','secondary'))
}
function care(){
 pop('<h2>Bıyık Bakımı</h2>'+icon('moustache')+'<p>'+styles[me.style]+' · %'+me.growth+' gürlük</p>'+bar(me.growth)+'<p>Bıyığın her sabah 4 puan gürleşir. Günde bir kez badem yağı sürerek 8 puan daha kazanabilirsin.</p>'+btn('oil',me.growth>=100?'En gür bıyık':me.care?'Bugünkü bakım tamam':me.cash<10?'10 akçe gerekli':'Yağ Sür · 10 akçe','primary','',(me.care||me.growth>=100||me.cash<10)?'disabled':'')+btn('close','Avluya Dön','textbtn'))
}
function market(){
 pop('<h2>Kapalıçarşı</h2>'+money(me.cash)+[['sword','kilic','Pala',65,'Görev başına +10 akçe'],['shield','kalkan','Hilalli Kalkan',90,'Korumada daha geniş kalkan']].map(([id,img,n,c,eff])=>'<div class="goods">'+(id==='sword'?V('-105 -95 210 235',g('translate(-32 -19) rotate(-30)',pala)):V('-70 -70 140 140',buckler))+'<div><h3>'+n+'</h3><small>'+eff+'</small>'+btn(id,me[id]?(me[id]===2?'Çıkar':'Kuşan'):c+' akçe · Satın al','secondary','',!me[id]&&me.cash<c?'disabled':'')+'</div></div>').join('')+'<small>Teçhizatın etkisi kuşanınca başlar.</small>'+btn('close','Avluya Dön','textbtn'))
}
function buy(id){
 let price=id==='sword'?65:90;
 if(!me[id]){if(me.cash<price)return;me.cash-=price;me[id]=2}
 else me[id]=3-me[id];
 save();render();market();
}

let tab=0,full=false,old;
try{old=JSON.parse(localStorage.getItem('yeni-ocak-v1'))}catch{}
const tabs=['Kimlik','Yüz','Saç & Bıyık','Beden','Kaftan'];
const fields={origin:origins,face:faces,hair:hairStyles,nose:noses,eye:eyes,style:styles,brow:['Yumuşak','Kavisli','Çatık']};
const lists={color:shades,hue:hairColors,skin:skins};
function pop(html,closable=true){
 $('modal').innerHTML=(closable?btn('close',icon('cross'),'circle x','Kapat'):'')+html;
 $('veil').hidden=false;$('modal').scrollTop=0;document.querySelector('.stage').inert=true;$('header').inert=true
}
function closePop(){$('veil').hidden=true;$('modal').innerHTML='';document.querySelector('.stage').inert=false;$('header').inert=false}
function logo(){
 let item=me.joined&&!edit;
 return (item?'<div class="day">'+me.day+'. gün<small>'+(['Sabah','İkindi','Akşam'][me.chapter]||'Akşam')+'</small></div>':btn('random',icon('dice'),'circle','Rastgele nefer'))+
 '<div class="logo">Yeniçeri<small>'+(item?me.week+'. HAFTA':'OCAK SİMÜLATÖRÜ')+'</small></div><aside>'+(item?money(me.cash):'')+btn('settings',icon('gear'),'circle','Ayarlar')+'</aside>';
}
function field(title,value){return '<div class="row"><label>'+title+'</label>'+value+'</div>'}
function cycle(key,label){return field(label,btn(key+'-1',icon('left'),'step','Önceki '+label)+'<strong>'+fields[key][me[key]]+'</strong>'+btn(key+'+1',icon('right'),'step','Sonraki '+label))}
function palette(key,label){
 return field(label,'<div class="palette">'+lists[key].map((c,i)=>btn(key+':'+i,me[key]===i?icon('check'):'','swatch',key==='color'?colorNames[i]:label+' '+(i+1),'style="background:'+c+'" aria-pressed="'+(me[key]===i)+'"')).join('')+'</div>')
}
function slider(k,label,min,max,unit){return field(label,`<input type="range" aria-label="${label}" min="${min}" max="${max}" value="${me[k]}" id="${k}"><output id="${k}v">${me[k]} ${unit}</output>`)}
function creator(){
 let content=[
 field('İsim','<div class="name"><input id="name" maxlength="14" aria-label="Neferin adı">'+btn('dice',icon('dice'),'','İsim seç')+'</div>')+cycle('origin','Memleket')+palette('skin','Ten rengi'),
 cycle('face','Yüz tipi')+cycle('nose','Burun')+cycle('eye','Gözler')+cycle('brow','Kaşlar'),
 cycle('hair','Saç')+cycle('style','Bıyık')+palette('hue','Saç rengi'),
 slider('height','Boy',155,202,'cm')+slider('weight','Kilo',53,125,'kg')+field('Vücut',btn('bodyReset','Ölçüleri sıfırla','lite')),
 palette('color','Renk')+field('Başlık',btn('hat',me.hat?'Börkü çıkar':'Börk tak','lite'))+field('Görünüm',btn('view',full?'Yakın plan':'Tam boy','lite'))
 ][tab];
 return '<h1>'+(edit?'Görünüşünü düzenle':'Neferini oluştur')+'</h1><nav>'+tabs.map((t,i)=>btn('tab'+i,t,i===tab?'active':'')).join('')+'</nav><div class="fields">'+content+'</div>'+btn('join',icon(edit?'check':'fight')+(edit?'Avluya Dön':'Ocağa Katıl'),'primary')
}
const chapters=[
 [[0,'Ocağa ilk adım','Hoş geldin, {n}! Ben Hasan Usta. Önce şu avuçta ne kadar kuvvet var, görelim.'],[1,'İlk nevbet','Kösçümüz hastalandı. Akşam nevbetinde onun yerini sen al. Aman, usulü kaçırma!']],
 [[2,'Duman yükseliyor','Gece fırından kıvılcım sıçramış. Tulumbacılar gelene kadar mahalle sana emanet!'],[1,'Mahalleye haber sal','Tehlike geçti. Meydanda toplananlara davulunla haber ver.']],
 [[3,'Saraydan çağrı','Cesaretini duydum, {n}. Bugün alayda yanımda yürü. Kalkanını hazır tut.'],[0,'Meydan okuması','Saraydan dönmüşsün! Bizim bölüğün pehlivanı seni meydanda bekliyor.']],
 [[1,'Sabah yürüyüşü','Bugün bölük senin vuruşlarınla yürüyecek. Sağ ve sol davulu karıştırma!'],[2,'Çarşı alevleri','Bakırcıların ocağı devrildi. Çarşıya yetiş!']],
 [[0,'Ustalık sınavı','Pala Rüstem, ağalığın en güçlü adayı. Bugün rakibin o.'],[3,'Cuma alayı','{n}, taş köprüden geçerken gözün yukarıda olsun.']],
 [[2,'Kışlada telaş','Aşçılar çorbayı unutmuş. Kışlayı duman sarıyor!'],[0,'Son talim','Yarın büyük gün. Gel, elinin ayarını son kez görelim.']],
 [[3,'Divan yolu','Seni son kez yanımda görmek isterim. Yolumu açık tut, {n}.'],[1,'Ağalık töreni','Bütün neferler avluda. Haftayı güzel bir nevbetle kapat!']]
];
const games=['Osmanlı Tokadı','Mehter Takımı','Yangın Söndürme','Hünkârı Koruma'];
const descriptions=['Yanağın dışından başla, yüzün üzerinden hızla sağa ya da sola kaydır.','Renkli işaretler halkaya indiğinde aynı taraftaki davula vur.','Mavi kovayı alevin üstüne sürükleyip bırak. Havuzdan tekrar su al.','Parmağınla kalkanı sağa sola sürükle. Okları hünkâra ulaşmadan yakala.'];
function current(){return chapters[me.day-1][me.chapter]}
function npc(role){return {...fresh(),skin:role==='sultan'?2:1,face:role==='sultan'?2:1,hue:role==='usta'?4:0,growth:82,brow:2,style:role==='usta'?2:3,color:role==='usta'?2:1}}
function picture(){
 const active=me.joined&&!edit,job=active&&current();
 const role=job?(job[0]===3?'sultan':'usta'):'';
 $('portrait').innerHTML=character(job?npc(role):me,active?false:full,role);
 $('scene').className=(job?'story ':'')+(!active&&full?'wide':'');
 $('extras').innerHTML=job?'<div class="bubble"><b>'+(role==='sultan'?'Hünkâr':'Hasan Usta')+'</b>'+job[2].replace('{n}',safe(me.name))+'</div>':active?'<div class="badge">'+safe(me.name)+' · '+(me.aga==='@'?'Yeniçeri Ağası':me.total>7?'Usta Yeniçeri':me.total>2?'Yeniçeri':'Acemi Nefer')+'</div>':'<div class="tools">'+btn('hat',icon('hat')+'Börk',me.hat?'sel':'','Börk')+btn('view',icon(full?'zoom':'out')+(full?'Yaklaş':'Tam boy'))+'</div>';
}
function home(){
 let j=current();
 return '<small class="lead">'+(j?'GÜNÜN GÖREVİ · '+(me.chapter+1)+' / 2':'İKİ GÖREV DE TAMAM')+'</small><h1>'+(j?j[1]:'Paydos vakti')+'</h1>'+btn(j?'brief':'night',j?games[j[0]]:me.day===7?'Haftayı Bitir':'Ertesi Güne Geç','primary')+
 '<div class="status">'+icon('moustache')+' %'+me.growth+icon('hand')+' Sv. '+level()+icon('cup')+' '+(rankings().findIndex(p=>p.mine)+1)+'. sıra</div><div class="actions">'+[['practice','fight','Talim'],['care','moustache','Bakım'],['market','shop','Çarşı'],['ranks','cup','Ağalık'],['edit','coat','Neferim']].map(([a,i,t])=>btn(a,icon(i)+t)).join('')+'</div>'
}
function render(){
 $('game').classList.toggle('inGame',me.joined&&!edit);
 $('header').innerHTML=logo();picture();$('controls').innerHTML=me.joined&&!edit?home():creator();
 if($('name')){$('name').value=me.name;$('name').oninput=e=>{me.name=e.target.value;save()}}
 for(let k of ['height','weight'])if($(k))$(k).oninput=e=>{me[k]=+e.target.value;$(k+'v').textContent=me[k]+(k==='height'?' cm':' kg');picture();save()}
}
function join(){
 if(!me.name.trim()){tab=0;render();toast('Bir isim seç.');$('name').focus();return}
 me.name=me.name.trim();edit=false;me.joined=true;full=false;save();render()
}
function finish(){
 let last=me.day===7,leader=last?rankings()[0]:null;
 me.day++;me.growth=Math.min(100,me.growth+4);me.chapter=0;me.care=false;me.cash+=10;
 if(last){me.aga=leader.mine?'@':leader.name;me.day=1;me.week++;me.hits=me.kos=me.jobs=0;if(leader.mine)me.cash+=100}
 save();render();pop('<h2>'+(last?(leader.mine?'Yeni ağa sensin!':leader.name+' Ağa'):me.day+'. gün başladı')+'</h2>'+(last?'<p>'+leader.points+' puanla '+(leader.mine?'ağalığı ve 100 akçeyi kazandın!':'haftayı '+leader.name+' kazandı.')+' Unvan bir hafta sürer.</p>':'')+'<p>10 akçe aldın. Bıyık gürlüğün %'+me.growth+'.</p>'+btn('close','Avluya Dön','secondary'))
}
function settings(){
 pop('<h2>Ayarlar</h2><p>'+(saveOK?'Bu neferin kaydı tarayıcında tutuluyor.':'Tarayıcı kaydı kapalı.')+'</p>'+btn('sound',icon(me.sound?'sound':'mute')+(me.sound?'Sesi Kapat':'Sesi Aç'),'secondary')+(old?.joined&&!me.joined?btn('import','Önceki Neferimi Getir','secondary'):'')+btn('practice','Serbest Talim','secondary')+btn('guide','Oyun Rehberi','secondary')+btn('restart','Baştan Başla','textbtn'))
}
function practice(){pop('<h2>Serbest Talim</h2><p>Her görevi burada ödül ve puan olmadan deneyebilirsin.</p>'+games.map((t,i)=>btn('try'+i,t,'secondary')).join(''))}
function brief(id,free=false){
 let req=['Üç tokatta 100 kuvvet','En az '+(6+Math.floor(me.day/3))+' doğru vuruş','Bütün alevleri söndür','En fazla iki ok kaçır'][id];
 pop('<h2>'+games[id]+'</h2><p>'+descriptions[id]+'</p><b>'+req+'</b><p>'+(free?'Serbest talim':'Ödül · '+(me.sword===2?45:35)+' akçe ve 24 ağalık puanı')+'</p>'+btn((free?'free':'start')+id,'Başla','primary')+btn(free?'practice':'close','Geri','textbtn'))
}
function complete(id,free,won,report,stats){
 if(won&&!free&&current()?.[0]===id){me.cash+=me.sword===2?45:35;me.jobs++;me.total++;me.chapter++;me.hits+=stats.hits||0;me.kos+=stats.ko||0;me.experience+=id===0?3:1;save()}
 render();
 pop('<h2>'+(won?'Başardın!':'Bir daha deneyelim')+'</h2><p>'+report+'</p>'+(free?'<small>Serbest talim · Puan yazılmaz</small>':won?'<p>+'+(me.sword===2?45:35)+' akçe · +'+(24+(stats.hits||0)*4+(stats.ko||0)*14)+' ağalık puanı</p>':'<p>'+descriptions[id]+'</p>')+(free||!won?btn((free?'free':'start')+id,'Tekrar Dene','primary'):'')+btn(free?'practice':'close',free?'Diğer Talimler':won?'Devam Et':'Avluya Dön',won&&!free?'primary':'textbtn'),false)
}
function act(a){
 tone();
 if(/^\w+[+-]1$/.test(a)){let k=a.slice(0,-2),n=fields[k].length;me[k]=(me[k]+Number(a.slice(-2))+n)%n;if(k==='hair')me.hat=false}
 else if(a.includes(':')){let [k,v]=a.split(':');me[k]=+v}
 else if(a.startsWith('tab')){tab=+a.slice(-1);full=tab>=3;if(tab===2)me.hat=false;if(tab===4)me.hat=true}
 else if(a.startsWith('try'))return brief(+a.slice(-1),true);
 else if(/^(free|start)/.test(a))return launch(+a.slice(-1),a.startsWith('free'));
 else switch(a){
 case 'fx':me.sound=!me.sound;document.querySelector('#play button[data-act=fx]').innerHTML=icon(me.sound?'sound':'mute');save();return;
 case 'sound':me.sound=!me.sound;save();return settings();
 case 'settings':return settings();
 case 'close':return closePop();
 case 'hat':me.hat=!me.hat;break;
 case 'view':full=!full;break;
 case 'bodyReset':me.height=175;me.weight=77;break;
 case 'random':for(let [k,v] of Object.entries({...fields,...lists}))me[k]=Math.floor(Math.random()*v.length);me.height=160+Math.floor(Math.random()*35);me.weight=58+Math.floor(Math.random()*55);
 case 'dice':{let options=['Mehmet','Ali','Erol','Orhan','Murat','Can','Yusuf','Selim','Sinan','Kaya','İskender','Mustafa'].filter(n=>n!==me.name);me.name=options[Math.floor(Math.random()*options.length)];break}
 case 'join':return join();
 case 'edit':edit=true;tab=0;full=false;break;
 case 'import':me={...fresh(),...old,chapter:0};closePop();break;
 case 'market':return market();
 case 'sword':case 'shield':return buy(a);
 case 'ranks':return ranks();
 case 'care':return care();
 case 'oil':if(!me.care&&me.growth<100&&me.cash>=10){me.growth=Math.min(100,me.growth+8);me.cash-=10;me.care=true;closePop();toast('Bıyık gürlüğün %'+me.growth)}break;
 case 'brief':return brief(current()[0]);
 case 'practice':return practice();
 case 'quit':return leave();
 case 'night':if(!current())finish();return;
 case 'guide':return pop('<h2>Ocak Rehberi</h2><p>Her gün iki görevi tamamla. Serbest talimde hepsini deneyebilirsin. Yedi oyun gününün sonunda en yüksek puanı toplayan nefer bir haftalığına ağa olur.</p><p>Tokat seviyesi kuvvetini, kalkan savunma alanını artırır. Pala her görevde fazladan 10 akçe kazandırır.</p><small>Oyun tarihî kurgu içerir. Rakipler bilgisayar kontrolünde.</small>'+btn('settings','Geri','secondary'));
 case 'restart':return pop('<h2>Baştan başla?</h2><p>Bu sürümdeki ilerlemen silinecek.</p>'+btn('reset','Yeni Nefer Oluştur','primary')+btn('close','Vazgeç','textbtn'));
 case 'reset':me=fresh();full=edit=false;tab=0;closePop();break;
 }
 save();render()
}
document.addEventListener('click',e=>{let b=e.target.closest('button');if(b&&!b.disabled)act(b.dataset.act);else if(e.target===$('veil'))closePop()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(!$('play').hidden)leave();else closePop()}});
render();

