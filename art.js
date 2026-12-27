const $=id=>document.getElementById(id);
const drawings={
 sound:'<path d="M3 13h6l8-7v20l-8-7H3Z" fill="currentColor"/><path d="M21 11q5 5 0 10m4-14q9 9 0 18"/>',
 mute:'<path d="M3 13h6l8-7v20l-8-7H3Z" fill="currentColor"/><path d="M22 12l7 8m0-8-7 8"/>',
 gear:'<path fill="currentColor" fill-rule="evenodd" d="M13 2h6l1 4 3 1 4-1 3 5-3 3v4l3 3-3 5-4-1-3 1-1 4h-6l-1-4-3-1-4 1-3-5 3-3v-4l-3-3 3-5 4 1 3-1ZM21 16a5 5 0 1 0-10 0 5 5 0 1 0 10 0Z" stroke="none"/>',
 dice:'<g transform="rotate(16 16 16)" fill="currentColor"><rect x="5" y="5" width="22" height="22" rx="4" fill="none" stroke-width="2.6"/><circle cx="11" cy="11" r="1.2"/><circle cx="21" cy="21" r="1.2"/><circle cx="16" cy="16" r="1.2"/><circle cx="11" cy="21" r="1.2"/><circle cx="21" cy="11" r="1.2"/></g>',
 name:'<path fill="#33787b" d="M7 24C9 10 12 5 29 2l-4 9-6 2 4 1q-4 7-16 10Z"/><path d="M3 29 21 10M12 28h16"/>',
 origin:'<path fill="#bd4527" fill-rule="evenodd" d="M16 30Q5 18 5 13a11 11 0 0 1 22 0q0 5-11 17ZM20.5 13a4.5 4.5 0 1 0-9 0 4.5 4.5 0 1 0 9 0Z"/>',
 hair:'<path fill="#493226" d="M4 22Q0 11 7 8L5 6l7 .2Q17 1 25 5l-4 1q11 2 6 17l-2-8-4-4-7 5 1-4-8 5-1 7Z"/><path d="M9 23q7 12 14 0"/>',
 moustache:'<path fill="#372319" d="M16 13c-5-7-11 10-15 2q1 12 15 4 14 8 15-4c-4 8-10-9-15-2Z"/>',
 coat:'<path fill="#b3321e" d="M11 4 5 7 1 18l6 2 2-6-2 15h18l-2-15 2 6 6-2-4-11-6-3Z"/><path fill="#ffd276" d="m11 4 5 10 5-10M9 17h14v4H9Z"/><path d="M16 21v7"/>',
 left:'<path d="M20 7 11 16 20 25" stroke-width="3.5"/>',right:'<path d="M12 7 21 16 12 25" stroke-width="3.5"/>',
 check:'<path d="M6 16l6 6L26 8" stroke-width="4"/>',
 zoom:'<circle cx="13" cy="13" r="10"/><path d="m21 21 8 8M13 8v10m-5-5h10" stroke-width="2.8"/>',
 out:'<circle cx="13" cy="13" r="10"/><path d="m21 21 8 8M8 13h10" stroke-width="2.8"/>',
 hat:'<path fill="#fff8dc" d="M8 25 6 4Q16 6 26 4L24 25Z"/><path fill="#bd3021" d="M7 20h18v7H7Z"/><path stroke="#a9661a" d="M16 9v15"/>',
 cross:'<path d="M7 7 25 25M25 7 7 25" stroke-width="3"/>',
 fight:'<path fill="currentColor" stroke-width=".6" d="M2 1 8 4 25 22l-3 3L4 7Zm28 0-6 3L7 22l3 3L28 7Z"/><path d="m19 27 8-8m-22 0 8 8m-9 1 5-5m14 0 5 5" stroke-width="3"/>',
 coin:'<circle cx="16" cy="16" r="14" fill="#f5ac35"/><circle cx="16" cy="16" r="10" stroke="#fff6a0"/><path d="M16 9 21 16 16 23 11 16Z" fill="#ffdc61"/>',
 book:'<path fill="#e7ac52" d="M5 4h22v24H5Z"/><path d="M11 4v24m4-17h8m-8 6h8"/>',
 cup:'<path d="M9 5H3q0 10 8 10M23 5h6q0 10-8 10M16 20v7m-7 2h14"/><path fill="#e8a438" d="M8 3h16q0 16-8 18Q8 19 8 3Z"/>',
 shop:'<path fill="#d99436" d="M3 14q0-9 6-9h14q6 0 6 9v13H3Z"/><path d="M3 14h26M9 5v22m14-22v22"/><path fill="#ffdb6a" d="M13 13h6v7h-6Z"/>',
 hand:'<path fill="#eeab70" d="M12 29 3 17q-2-6 3-3l4 4V6q2-4 4 0v8V3q2-4 4 0v11V5q2-4 4 0v10V9q3-4 4 1v12l-4 7Z"/>'
};
const icon=k=>'<svg class="icon" aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'+drawings[k]+'</svg>';

const shades=['#e74835','#218a83','#386ab4','#9160a3','#363550'],colorNames=['Al','Turkuaz','Lacivert','Mor','Füme'],hairStyles=['Kazılı','Kısa','Dalgalı','Uzun'],styles=['Pala','Kaytan','Burma','Pos'],origins=['Türk','Arap','Acem','Arnavut','Sırp','Boşnak','Gürcü','Rum','Çerkes'];
const skins=['#ffe0c6','#f9c89b','#e6a473','#be7954','#905438','#693c31'],hairColors=['#302138','#683926','#9d5031','#cb924c','#837585'];
const noses=['Düz','Kemerli','Kısa','Geniş'],faces=['Oval','Köşeli','Yuvarlak','İnce'],eyes=['Badem','Yuvarlak','Kısık'];
const ink='#35223d',gold='#ffca50',cream='#fff5dc',wine='#ac3137';
const path=(d,fill='none',sw=2.6,s=ink)=>`<path d="${d}" stroke-width="${sw}" fill="${fill}" stroke="${s}"/>`;
const ellipse=(x,y,rx,ry,c,sw=0,s=ink)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${c}" stroke="${s}" stroke-width="${sw}"/>`;
const g=(t,d,attr='')=>`<g transform="${t}" ${attr}>${d}</g>`;
const sym=d=>d+g("scale(-1 1)",d);
const V=(box,d,cl='')=>`<svg viewBox="${box}" class="${cl}" xmlns="http://www.w3.org/2000/svg" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const moon=path('M5 -13A14 14 0 1 0 11 9A12 12 0 1 1 5 -13',cream,0);
const buckler=ellipse(0,0,64,64,gold,3)+ellipse(0,0,56,56,wine,2)+ellipse(0,0,14,14,gold,2)+[0,120,240].map(a=>g('rotate('+a+') translate(0 -34) rotate(-30)',moon)).join('')+Array.from({length:16},(_,i)=>g('rotate('+22.5*i+')',ellipse(0,60,2,2,'#98543a'))).join('');
const pala=path('M-6 -34L-6 0Q-15 131 29 146Q13 111 10 0L7 -33Z','#dbe7eb',3)+path('M2 7Q0 68 11 93','none',2,'white')+path('M-6 -34L-9 0H9L8 -34Z','#914526')+path('M-21 2V-6L0 -10 21 -6V2L0 5Z',gold)+ellipse(0,-35,10,7,gold,2);
const moustaches=[
'M0 2 C-13 -12 -32 20 -60 0 Q-57 23 -35 20Q-3 17 0 9Z',
'M0 0Q-29 3 -52 20Q-33 13 0 8Z',
'M0 2C-18 -11 -45 31 -59 4Q-63 -7 -55 -4Q-54 -13 -64 -8Q-77 1 -64 16Q-41 39 0 11Z',
'M0 1Q-41 -3 -57 26L-41 23 -44 30 -29 24 -27 29 -1 20Z'];
const tips=['M-3 -18Q-4 -1 -11 5Q-16 14 5 15Q13 15 12 10','M-4 -23Q-2 -12 12 -2Q31 15 3 18Q-8 18 -11 13','M-11 5Q-7 -3 4 0Q20 8 8 12L1 13','M-9 -14Q-11 1 -19 4Q-25 17 -10 15Q0 23 11 15Q25 18 18 5'];
const hairCuts=['','M-81 4Q-101 -96 -44 -97Q-8 -132 53 -101Q95 -93 81 1L71 -32 62 -57Q22 -38 -26 -56L-12 -45 -62 -56 -70 -18Z',
'M-80 8Q-106 -22 -91 -47Q-102 -66 -77 -81Q-90 -105 -51 -104Q-29 -138 2 -114Q31 -137 54 -107Q86 -113 82 -83Q110 -74 93 -49Q107 -25 80 8L65 -47Q39 -33 32 -56Q18 -26 -11 -42Q-39 -24 -59 -49Z',
'M-81 9Q-112 -89 -47 -104Q-1 -129 12 -102Q87 -117 88 -32L80 12 64 -37 15 -69Q-14 -41 -63 -33Z'];
function character(p,full=false,role=''){
 let c=shades[p.color],s=skins[p.skin],h=hairColors[p.hue],sultan=role==='sultan',master=role==='usta',foe=role==='rival',b=p.hat&&!sultan&&!foe;
 let weight=(p.weight-77)/150,height=(p.height-175)/180;
 let hatBack=path('M-98 111Q-98 -35 -81 -203L82 -203Q99 -18 100 111Q76 99 29 90L23 49H-23L-29 90Q-72 99 -98 111Z','#eedbbf',3)+sym(path('M-96 106L-80 -145 -65 94Z','#d6bfa8',0));
 let hat=path('M-80 -43L-86 -190Q-88 -214 -63 -210Q0 -198 62 -209Q92 -217 85 -184L80 -44Z',cream,3.2)+sym(path('M-80 -179L-70 -84 -52 -167 -51 -40H-79Z','#eddac1',0))+path('M-82 -83Q0 -66 82 -83L82 -41Q0 -26 -82 -41Z',wine,3)+path('M-81 -77Q0 -60 81 -77M-81 -47Q0 -32 81 -47','none',4,gold)+sym([-28,-46,-65].map((x,i)=>ellipse(x,-54-i*2,3,3,gold)).join(''))+path('M0 -186Q-24 -157 -6 -145L-8 -68 -18 -53 0 -31 18 -53 8 -68 6 -145Q24 -157 0 -186Z',gold,2.6)+path('M0 -170V-148M0 -134V-78','none',3,'#fff5bd')+ellipse(0,-53,8,9,'#299a9e',2);
 let turban=ellipse(0,-92,119,76,'#fff2d3',3)+sym(path('M-74 -149Q-119 -65 -43 -34M-41 -163Q-73 -104 -19 -42M-10 -163Q-26 -100 0 -54'))+path('M-88 -43Q-5 -75 88 -43Q28 -94 -64 -94Z','#fdf3d5')+path('M-14 -66Q-59 -174 0 -181Q47 -163 15 -67Z','#19988f')+ellipse(0,-85,22,25,gold,3)+ellipse(0,-85,14,17,wine,2);
 let headPath=['M-81 -12C-85 -137 85 -140 81 -12Q85 66 26 86Q0 98 -26 86Q-86 63 -81 -12Z','M-83 -10Q-84 -101 0 -98Q84 -101 83 -10L75 56 35 85Q0 95 -35 85L-75 56Z','M-85 -10C-89 -141 89 -141 85 -10C117 118 -117 118 -85 -10Z','M-75 -15C-81 -134 81 -134 75 -15Q69 76 0 96Q-69 76 -75 -15Z'][p.face];
 let hair=(!b&&!sultan&&!foe&&p.hair?path(hairCuts[p.hair],h,2.5)+path('M-62 -73Q-33 -98 5 -92Q-29 -85 -62 -73','#ffffff3a',0):'');
 let ear=ellipse(-79,12,15,22,s,3)+path('M-87 7Q-84 -2 -79 13L-84 16','none',2,'#833f36');
 let eye=sym(g('translate(-34 0) scale(1 '+[1,1.36,.55][p.eye]+')',path('M-17 3Q-6 -21 15 1Q6 12 -17 3Z','#fff9ee',1.6)+ellipse(1,0,7,8,master?'#442b37':h,1.8)+ellipse(3,-2,2.4,2.5,'white')+path('M-17 3Q-5 -21 15 1','none',3)));
 let face=`<g class="features">${sym(g('translate(-36 -20) rotate('+(foe?19:p.brow*10-3)+')',path('M-24 4Q-9 -16 23 -6L23 1Q-11 -6 -24 4Z',h,2)))}<g class="blink">${eye}</g>${sym(path('M-48 11Q-43 14 -38 13','none',1.9,'#a66245'))}${path('M-4 -13Q2 -6 10 4Q18 14 1 18L-7 14Z','#a6322429',0)}${path(tips[p.nose], 'none',2.7)}${path('M-15 50Q2 '+(foe?42:63)+' 18 49M-6 63L3 64','none',2.6)}${g('translate(0 27) scale('+(0.72+p.growth*.0045)+' '+(.67+p.growth*.007)+')',sym(path(moustaches[p.style],h,1.9)))} </g>`;
 let head=(b?hatBack:'')+(p.hair===3&&!foe?sym(path('M-78 -42Q-88 58 -104 90L-34 93 -47 -73Z',h)):'')+sym(ear)+path(headPath,s,3.2)+path('M-78 -22Q-68 74 14 88Q-88 91 -78 -22','#b0523829',0)+sym(ellipse(-52,24,28,24,'url(#rouge)'))+hair+(sultan?path('M-77 26Q-2 101 77 26Q69 114 0 125Q-70 107 -77 26Z','#51303b',3):'')+face+(b?hat:sultan?turban:foe?path('M-83 -25Q-87 -118 0 -114Q85 -118 83 -24Q0 -48 -83 -25Z','#bd413b',3)+path('M-79 -36Q0 -57 79 -36','none',6,gold):'');
 let tulip=path('M-11 0L-4 9 0 -7 4 9 11 0Q11 21 0 21Q-11 21 -11 0Z',gold,1.3)+path('M0 21V48M-12 24L0 39 12 24','none',2,gold);
 let torso=path('M-101 332L-119 175Q-115 106 -39 88L0 100 39 88Q115 106 119 175L101 332Z',c,3)+sym(path('M-87 127Q-140 145 -139 274Q-125 284 -95 280L-83 194',c,3)+path('M-139 261L-95 270V301H-140Z','#303659',3)+path('M-134 290L-97 290','none',4,gold)+path('M-135 300Q-149 352 -117 344Q-87 351 -99 300Z',s)+path('M-53 95Q-85 144 -74 301L-56 299Q-66 152 -40 96Z','#3a3a60',2)+path('M-50 98Q-76 154 -67 298','none',3,gold)+g('translate(-91 154) rotate(7)',tulip))+
 path('M-40 91L0 120 40 91 55 315H-55Z','#243959',3)+path('M-27 53V99L0 130 27 99V53Z',s,3)+path('M-25 73V93Q0 111 25 95V71','#78372c55',0)+sym(path('M-30 96L0 130 -13 150 -44 104Z',c,2.5)+path('M-31 108L-12 140','none',3,gold))+
 [164,192,220,248].map(y=>path('M-25 '+y+'h50','none',4,gold)+sym(ellipse(-23,y,5,5,gold,1.8))).join('')+
 path('M-99 259Q0 274 99 259L101 306Q0 324 -101 306Z','#189890',3)+path('M-98 290L96 271M-89 303L80 284','none',2,'#146066')+path('M-101 295Q0 312 101 295V322Q0 341 -101 322Z','#7f4536')+ellipse(0,315,24,23,gold,2.6)+ellipse(0,315,13,13,wine,2)+g('translate(0 315) scale(.74)',moon);
 let lower=sym(path('M-97 309Q-127 458 -75 476L-25 479 -1 346V307Z','#293753',3)+path('M-92 456L-18 467 -20 541H-115Q-124 516 -87 508Z','#63393a',3)+path('M-87 469L-25 477','none',5,gold)+path('M-97 317L-130 428 -38 451 0 331Z',c,3)+path('M-118 422L-46 440 -10 333','none',5,gold)+g('translate(-86 364) rotate(16)',tulip));
 let gear=(p.shield===2?g('translate(112 254)',buckler):'')+(p.sword===2?g('translate(-131 340) rotate(28)',pala):'');
 let body=g('scale('+(1+weight)+' '+(1+height)+')',lower+torso+gear);
 let pic=body+g('translate(0 '+(height*82)+') scale('+(1+weight*.46)+' 1)',head,'class="head"');
 if(full)pic=g('translate(0 '+(13-height*482)+') scale(.95)',pic);return role==='rival'?g('translate(200 213)',pic,'class="opponent"'):V(full?'-235 -284 470 864':sultan?'-196 -198 392 490':b?'-192 -225 384 503':'-190 -143 380 421',pic,'person'+(full?' full':''));
}

