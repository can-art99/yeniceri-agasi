'use strict';
let run=null;
const limit=(n,a,b)=>Math.min(b,Math.max(n,a));
function noise(length,vol,bass){
 if(!me.sound||!audio)return;
 let a=audio,s=a.currentTime,buffer=a.createBuffer(1,Math.floor(length*a.sampleRate),a.sampleRate),data=buffer.getChannelData(0);
 for(let j=0;j<data.length;j++)data[j]=(Math.random()*2-1)*Math.pow(1-j/data.length,2);
 let src=a.createBufferSource(),gain=a.createGain(),filter=a.createBiquadFilter();
 filter.frequency.value=bass;src.buffer=buffer;gain.gain.value=vol;src.connect(filter);filter.connect(gain);gain.connect(a.destination);src.start(s);
}
function leave(){if(run){run.stop=true;cancelAnimationFrame(run.frame)}run=null;$('play').innerHTML='';$('play').hidden=true;$('game').classList.remove('playing');closePop()}
function launch(id,free){
 leave();const st=run={id,free,t:0,stop:false,points:0,hits:0,ko:0,mistakes:0,press:null};
 $('play').hidden=false;$('game').classList.add('playing');
 document.querySelector('.stage').inert=true;$('header').inert=true;
 $('play').innerHTML=`<header>${btn('quit',icon('cross'),'circle','Görevden çık')}<div><b>${games[id]}</b><small>${free?'Serbest talim':me.day+'. gün · '+current()[1]}</small></div>${btn('fx',icon(me.sound?'sound':'mute'),'circle','Görev sesi')}</header>
 <div class="arena">${V('0 0 400 480','<g id="objects"></g><g id="dust"></g>','field')}<div id="announce"></div></div>
 <footer><div id="score"></div><div id="hint">${descriptions[id]}</div></footer>`;
 const field=document.querySelector('.field');let last=performance.now(),timer;
 st.finish=(won,msg)=>{if(st.stop||st.end)return;st.end=true;setTimeout(()=>{if(run!==st)return;leave();complete(id,free,won,msg,st)},850)};
 st.score=html=>{if(st.scoreText!==html){$('score').innerHTML=html;st.scoreText=html}};
 st.say=(msg,ok=true)=>{let box=$('announce');box.textContent=msg;box.className=ok?'good':'bad';clearTimeout(timer);timer=setTimeout(()=>box.className='',750)};
 st.fx=(x,y,c,k=14)=>{for(let i=0;i<k;i++){let a=Math.random()*6.28,dx=Math.cos(a)*(30+Math.random()*64),dy=Math.sin(a)*69;$('dust').insertAdjacentHTML('beforeend',ellipse(x,y,2+Math.random()*4,4,c,1));let el=$('dust').lastElementChild;let anim=el.animate([{transform:'translate(0,0)'},{transform:'translate('+dx*.6+'px,'+(dy-25)+'px)',opacity:1},{transform:'translate('+dx+'px,'+(dy+45)+'px)',opacity:0}],{duration:400+Math.random()*210});anim.onfinish=()=>el.remove()}};
 [slap,mehter,fire,guard][id](st);
 function point(e){let r=field.getBoundingClientRect();return {x:(e.clientX-r.left)*400/r.width,y:(e.clientY-r.top)*480/r.height,t:performance.now()}}
 let zone=field.parentNode;
 zone.onpointerdown=e=>{if(st.end||st.pid!=null)return;e.preventDefault();zone.setPointerCapture(e.pointerId);st.pid=e.pointerId;st.press=point(e);st.down?.(st.press)};
 zone.onpointermove=e=>{if(e.pointerId===st.pid&&!st.end)st.move?.(point(e))};
 zone.onpointerup=zone.onpointercancel=e=>{if(e.pointerId!==st.pid)return;st.pid=null;if(!st.end)st.up?.(point(e),e.type==='pointercancel');st.press=null};
 function tick(now){
 if(st.stop||st.end)return;
 const dt=limit((now-last)/1000,0,.05);last=now;
 if(!document.hidden){st.t+=dt;st.tick?.(dt)}
 st.frame=requestAnimationFrame(tick)
 }tick(last)
}
const handArt=path('M-36 167L-33 49Q-44 18 -43 -9L-48 -58Q-47 -71 -35 -66L-25 -16 -30 -88Q-20 -104 -15 -88L-8 -25 -8 -101Q1 -116 8 -99L11 -24 16 -86Q27 -97 31 -79L28 0Q50 -41 62 -23L38 25 26 53 35 167Z',skins[1],3)+path('M-27 -9Q2 -5 9 14M-26 7Q-22 16 -20 33M9 32Q4 10 28 -1','none',2,'#bb6942')+path('M-41 54L35 54 47 208H-49Z','#243f70')+path('M-40 62H36V75H-41Z',gold);
function slap(st){
 let enemy={...npc('usta'),color:4,hue:1,skin:2,face:2,style:0,eye:1};
 let hand=handArt.replaceAll(skins[1],skins[me.skin]).replace('#243f70',shades[me.color]);
 $('objects').innerHTML=character(enemy,false,'rival')+g('',sym(ellipse(-55,0,24,24,'#fff2c342',2.5,'#fff6e5')),'id="cheeks"')+g('',hand,'id="palm"')+g('translate(200 412)',path('M-92 0H92L74 -12M92 0L74 12M-92 0L-74 -12M-92 0L-74 12','none',5,cream),'id="swipe"');
 const target=document.querySelector('.opponent'),head=target.querySelector('.head'),face=head.querySelector('.features'),palm=$('palm');
 let attempts=0,offset=0,lag=0,cool=-1,power=0,drag=false,landed=false,dir=1,start,samples=[];
 function update(){st.score('Kuvvet '+Math.round(st.points)+' / 100 <span>Hak '+(3-attempts)+'/3</span>')}
 function setHand(x,y,angle,d){palm.setAttribute('transform','translate('+x+' '+y+') rotate('+angle+') scale('+d+' 1)')}
 function aim(p,release){
 if(!drag||landed)return;
 const dx=p.x-start.x,d=dx>=0?1:-1;
 setHand(p.x,p.y,d*limit(Math.abs(dx)/6,0,45),d);
 samples.push(p);while(samples.length>2&&p.t-samples[1].t>100)samples.shift();
 let cheekX=200+offset-d*55,cheekY=237+lag;if(d*(start.x-cheekX)>10)cheekX+=d*110;
 const distance=Math.abs(dx);
 if(distance<51||d*(p.x-cheekX)<-14){if(release)st.say('Yanağın üstünden kaydır',false);return}
 let cross=limit((cheekX-start.x)/dx,0,1),hitY=start.y+(p.y-start.y)*cross;
 let gap=Math.abs(hitY-cheekY);
 if(d*(start.x-cheekX)>18)gap+=95;
 const speed=Math.max(distance/Math.max(15,p.t-start.t),Math.abs(p.x-samples[0].x)/Math.max(15,p.t-samples[0].t));
 const alignment=limit(1-gap/57,0,1);
 power=Math.round((.46+.54*alignment)*Math.min(1,Math.pow(speed/.72,.61))*(61+level()*6)*limit(distance/82,.7,1));
 if(gap>55||speed<.07)power=0;
 landed=true;dir=d;cool=st.t;attempts++;st.points+=power;
 if(power){st.hits++;st.fx(cheekX,cheekY,'#ffd460');noise(.145,.75,6900);tone(172,.15,40,'triangle');navigator.vibrate?.(25)}
 else noise(.14,.24,1050);
 
 if(st.points>=100)st.ko=1;
 st.say(power?(power>=56?'Şak! ':'İsabet! ')+'+'+power:gap>55?'Iska!':'Biraz daha hızlı!',!!power);
 update();
 if(st.points>=100||attempts>=3){st.finish(st.points>=100,st.points+' kuvvet · '+st.hits+' isabet'+(st.ko?' · Rakip bayıldı!':''))}
 if(power){
 const amount=d*power*.57;
 head.animate([{rotate:'0deg'},{rotate:amount+'deg',offset:.19},{rotate:(st.ko?d*54:-amount*.21)+'deg',offset:.55},{rotate:(st.ko?d*61:0)+'deg'}],{duration:620,fill:'forwards'});
 let eyes=face.querySelector('.blink');eyes.animate([{scale:'1 1'},{scale:'1 .08',offset:.15},{scale:'1 .08',offset:.7},{scale:'1 1'}],{duration:310});face.animate([{translate:'0px'},{translate:d*13+'px'},{translate:'0px'}],{duration:420});
 if(st.ko)target.animate([{translate:'0px 0px'},{translate:d*92+'px 310px',rotate:d*36+'deg'}],{duration:680,fill:'forwards',easing:'ease-in'});
 }
 palm.animate([{translate:'0px 0px'},{translate:d*86+'px 16px'},{translate:d*125+'px 220px',opacity:0}],{duration:340});
 }
 st.down=p=>{if(st.t-cool<.39)return;drag=true;landed=false;start=p;samples=[p];$('swipe').style.opacity=0;setHand(p.x,p.y,0,1)};
 st.move=p=>aim(p,false);
 st.up=(p,cancel)=>{if(!cancel)aim(p,true);drag=false};
 st.tick=()=>{offset=Math.sin(st.t*2.3)*(12+me.day*2);lag=Math.sin(st.t*3)*5;target.setAttribute('transform','translate('+(200+offset)+' '+(213+lag)+')');$('cheeks').setAttribute('transform','translate('+(200+offset)+' '+(237+lag)+')');if(st.t-cool>.4&&!drag){setHand(75,383+Math.sin(st.t*4)*6,-18,1);palm.style.opacity=.95}else palm.style.opacity=landed&&st.t-cool>.32?0:1};
 update()
}
function mehter(st){
 let count=12,needed=6+Math.floor(me.day/3),beat=.75-.028*me.day;
 let notes=Array.from({length:count},(_,i)=>({x:[0,1,0,0,1,0,1,1,0,1,1,0][(i+me.day)%12]?295:105,t:2.6+beat*i}));
 const drum=c=>path('M-80 0V68C-80 128 80 128 80 68V0Z',c)+path('M-79 16L-61 88 -29 37 0 107 32 38 60 92 78 15','none',4,gold)+ellipse(0,0,81,48,gold,3)+ellipse(0,0,74,41,cream,2)+ellipse(0,0,34,28,c,3)+ellipse(0,0,23,19,cream,2);
 const cols=['#d54230','#20688e'];
 $('objects').innerHTML=[105,295].map((x,i)=>g('translate('+x+' 344)',path('M-37 -660H37V10H-37Z','#fff8df8a',1.7,'#4222527a')+g('',drum(cols[i]),'id="drum'+i+'"'))).join('')+notes.map((n,i)=>g('translate(0 -1000)',ellipse(0,0,23,23,cols[n.x===105?0:1],3)+ellipse(0,0,15,15,'none',2,cream),'id="n'+i+'"')).join('');
 const score=()=>st.score('Doğru '+st.points+' / '+needed+'<span>Vuruş '+notes.filter(n=>n.done).length+' / 12</span>');
 let last=-1;
 function strike(side){
 if(st.t-last<.16)return;last=st.t;
 tone(side?171:107,.29,side?70:36,'sine');noise(.09,.34,1400);
 $('drum'+side).animate([{translate:'0 0'},{translate:'0 10px'},{translate:'0 0'}],{duration:165});
 let n=notes.find(n=>!n.done&&Math.abs(n.t-st.t)<.235);
 if(!n)return;
 n.done=true;
 if((n.x===105?0:1)===side){st.points++;st.say(Math.abs(n.t-st.t)<.095?'Tam vaktinde!':'Güzel!');st.fx(n.x,342,gold,7)}else st.say('Diğer davul!',false);
 score()
 }
 st.down=p=>{if(p.y>249)strike(p.x>200?1:0)};
 st.key=key=>{if(['ArrowLeft','ArrowRight'].includes(key))strike(key==='ArrowLeft'?0:1)};
 st.tick=()=>{notes.forEach((n,i)=>{const y=344+(st.t-n.t)*188;
 if(!n.done&&st.t>n.t+.235){n.done=true;st.say('Kaçtı!',false);score()}
 $('n'+i).setAttribute('transform','translate('+n.x+' '+(n.done?-1000:y)+')')});
 if(st.t>notes.at(-1).t+.38)st.finish(st.points>=needed,st.points+' doğru vuruş yaptın. Hedef '+needed+' vuruştu.')
 };
 score()
}


function fire(st){
 let flames=[[81,138],[198,140],[317,138],[107,265],[286,265]].map(([x,y],i)=>({x,y,id:i,life:me.day>=5&&i%2===0?2:1}));
 const flame=path('M0 38Q-57 30 -32 -24L-19 -6Q-1 -23 -8 -64Q23 -46 21 -19L31 -26Q58 32 0 38Z','#f34a26',3)+path('M4 30Q-24 26 -17 -6L-10 4 4 -27Q34 27 4 30Z',gold,0);
 const house=path('M28 104H372V326H28Z','#e6a075',3)+[133,164,195,226,257,288].map(y=>path('M29 '+y+'H371','none',1.3,'#914d4d')).join('')+path('M6 99L64 28H336L394 99Z','#bc503b',3)+path('M12 101H388','none',9,'#542d40')+path('M157 325V227A43 43 0 0 1 243 227V325Z','#2f5f65',3)+path('M200 193V325M163 261H237','none',3,gold);
 const bucket=path('M-35 0Q0 -66 35 0','none',5)+path('M-36 -2L-28 44Q0 60 28 44L36 -2Z','#248dc5',3)+ellipse(0,0,36,11,'#9eeafb',3)+path('M-25 2Q-17 -4 -8 0L6 1','none',3,'white')+path('M-30 36Q0 47 30 36','none',4,gold);
 $('objects').innerHTML=house+flames.map(f=>g('translate('+f.x+' '+f.y+')',path('M-31 35V-14A31 31 0 0 1 31 -14V35Z','#553549',3)+g('',flame,'class="flame" id="f'+f.id+'"'))).join('')+path('M68 399Q200 350 332 399L322 451Q200 499 78 451Z','#bea398',3)+ellipse(200,402,132,25,'#50c1d4',3)+ellipse(200,405,95,14,'#a8f3ed')+g('translate(200 393)',bucket,'id="bucket"');
 let dragging=false,busy=false,maxT=22-me.day;
 function update(){st.score('Söndü '+st.points+' / 5<span>'+Math.max(0,Math.ceil(maxT-st.t))+' sn</span>')}
 function move(p){if(!dragging)return;$('bucket').setAttribute('transform','translate('+limit(p.x,14,386)+' '+limit(p.y,10,450)+') rotate('+limit((p.x-200)*.17,-24,24)+')')}
 st.down=p=>{if(busy)return;if(p.y<342||Math.abs(p.x-200)>120){st.say('Önce kovayı tut',false);return}dragging=true;move(p);noise(.2,.2,1900)};
 st.move=move;
 st.up=(p,cancel)=>{
 if(!dragging)return;dragging=false;
 const f=flames.find(f=>f.life&&Math.hypot(f.x-p.x,f.y-p.y)<68);
 if(!cancel&&f){
 f.life--;if(!f.life){st.points++;$('f'+f.id).style.display='none'}else $('f'+f.id).style.scale='.7';
 st.say(f.life?'Bir kova daha!':'Söndü!');st.fx(f.x,f.y,'#7ce1f6',24);noise(.46,.49,4800);update()
 }else st.say('Alevin üstüne bırak',false);
 busy=true;$('bucket').animate([{rotate:'0deg'},{rotate:'100deg',offset:.4},{translate:'0 80px',opacity:0}],{duration:260});
 setTimeout(()=>{if(run!==st)return;busy=false;$('bucket').setAttribute('transform','translate(200 393)')},260);
 if(st.points===5)st.finish(true,'Beş ocağı da söndürdün. Mahalle kurtuldu!')
 };
 st.tick=()=>{update();if(st.t>=maxT)st.finish(false,st.points+' alevi söndürdün. Süre doldu.')};
}
function guard(st){
 let radius=me.shield===2?74:53;
 let bolts=Array.from({length:9},(_,i)=>({x:[88,251,156,321,105,198,290,70,238][(i+me.day)%9],start:.65+i*(1.32-me.day*.045)}));
 let shieldX=200,goal=200;
 const king=character(npc('sultan'),false,'sultan').replace(/^<svg[^>]*>|<\/svg>$/g,'');
 const arrow=path('M0 -98V-16','none',5,'#733c26')+path('M0 0L-13 -27 0 -22 13 -27Z','#d8eced',2.5)+path('M0 -95L-10 -104 -9 -84 0 -77 9 -84 10 -104Z','#b93535');
 $('objects').innerHTML=path('M0 400H400V480H0Z','#cf6651')+path('M18 409H384','none',5,gold)+g('translate(200 391) scale(.59)',king)+bolts.map((a,i)=>g('translate(0 -150)',arrow,'id="a'+i+'"')).join('')+g('translate(200 238) scale('+radius/64+')',buckler,'id="defense"');
 const score=()=>st.score('Tutulan '+st.points+' / 9<span>Can '+(3-st.mistakes)+' / 3</span>');
 st.down=st.move=p=>goal=limit(p.x,42,358);
 st.key=k=>goal=limit(goal+(k==='ArrowLeft'?-58:k==='ArrowRight'?58:0),42,358);
 st.tick=dt=>{
 shieldX+=limit(goal-shieldX,-dt*970,dt*970);
 $('defense').setAttribute('transform','translate('+shieldX+' 238) scale('+radius/64+')');
 for(let [i,a] of bolts.entries()){
 if(st.t<a.start||a.done)continue;
 const y=(st.t-a.start)*(172+me.day*10);
 $('a'+i).setAttribute('transform','translate('+a.x+' '+y+')');
 if(Math.hypot(shieldX-a.x,238-y)<=radius+3){
 a.done=true;st.points++;st.fx(a.x,y,gold);tone(1120,.23,560,'triangle');st.say('Korudun!');
 $('defense').animate([{translate:'0 0'},{translate:'0 11px'},{translate:'0 0'}],{duration:190})
 }else if(y>365){a.done=true;st.mistakes++;st.say('Ok geçti!',false);noise(.19,.3,910)}
 if(a.done){$('a'+i).style.display='none';score()}
 }
 if(st.mistakes>=3||bolts.every(a=>a.done))st.finish(st.mistakes<3,st.points+' oku durdurdun. '+(st.mistakes>=3?'Alay durdu.':'Hünkâr saraya ulaştı.'))
 };score()
}
document.addEventListener('keydown',e=>{if(run&&!e.repeat)run.key?.(e.key)});

