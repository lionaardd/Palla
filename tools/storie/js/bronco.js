// ---- BRONCO: «Bronco contro la Gru» — promo di TeleGru su VHS ----
// il carro del palio a forma di gru: na = piega del collo (rad), br = spezzato
function fiStCrane(c,x,y,s,na,br,wob){c.save();c.translate(x,y);c.scale(s,s);
 c.fillStyle='#6a3a1a';c.fillRect(-40,-12,80,9);c.fillStyle='#8a5a2a';c.fillRect(-40,-12,80,3);c.fillStyle='#2a1a10';for(const wx of[-30,-12,12,30]){c.beginPath();c.arc(wx,-2,5,0,7);c.fill()}c.fillStyle='#d8b040';for(let k=0;k<8;k++)c.fillRect(-38+k*10,-9,4,2);
 c.fillStyle='#2a6a3a';c.fillRect(-36,-16,72,4);
 c.save();c.translate(0,-30+(wob||0));c.fillStyle='#e8e8ee';c.beginPath();c.ellipse(0,0,24,15,0,0,7);c.fill();c.fillStyle='#b8b8c8';c.beginPath();c.ellipse(-6,2,18,10,0.15,0,7);c.fill();c.fillStyle='#2a2a32';c.beginPath();c.moveTo(-22,-2);c.lineTo(-38,-8);c.lineTo(-24,6);c.fill();
 c.fillStyle='#4a4a52';c.fillRect(-4,13,3,6);c.fillRect(6,13,3,6);
 // collo a segmenti
 let px=16,py=-6,a=-Math.PI/2.4+(na||0);c.strokeStyle='#e8e8ee';c.lineWidth=6;c.lineCap='round';const segs=br?3:6;c.beginPath();c.moveTo(px,py);for(let k=0;k<segs;k++){a+=(na||0)*0.25;px+=Math.cos(a)*8;py+=Math.sin(a)*8;c.lineTo(px,py)}c.stroke();
 if(br){c.fillStyle='#e8e8ee';c.save();c.translate(px+18,10);c.rotate(1.4);c.fillRect(-3,-22,6,24);c.fillStyle='#c02838';c.fillRect(-4,-30,8,6);c.fillStyle='#f0a030';c.fillRect(-1,-40,2,12);c.restore();c.fillStyle='#8a6a4a';for(let k=0;k<5;k++)c.fillRect(px-2+k,py-2+FSN(k)*4,2,2)}
 else{c.fillStyle='#e8e8ee';c.beginPath();c.arc(px,py,5,0,7);c.fill();c.fillStyle='#c02838';c.fillRect(px-4,py-7,6,3);c.fillStyle='#1a1a1a';c.fillRect(px+1,py-2,2,2);c.fillStyle='#f0a030';c.save();c.translate(px+3,py);c.rotate(a+Math.PI/2.2);c.fillRect(0,-1,16,2.5);c.restore()}
 c.restore();c.restore()}
function fiStTV(c,t){c.fillStyle='#1a1050';c.fillRect(0,0,FSW,FSH);for(let k=0;k<30;k++){c.fillStyle=k%2?'#ffd23d':'#ff6ab8';c.fillRect((FSN(k)*FSW)|0,(FSN(k+9)*110)|0,2,2)}
 c.fillStyle='#6a1a5a';for(let k=0;k<10;k++)c.fillRect(k*34,0,16,FSH);c.fillStyle='#ff6ab8';fiTxt(c,'TELEGRU',160-fiTW('TELEGRU',4)/2,22,(t*2|0)%2?'#ff6ab8':'#ffd23d',4,'#3a0a3a')}
FSR.bronco={t:'Bronco contro la Gru',st:'vhs',
 pre(){fiStPal('st_pina','vespro',{ht:'#a050d0',htd:'#7030a0',htl:'#c080f0',hr:'#b060e0',hrd:'#8040b0',co:'#d07aa0',cod:'#a05a80',col:'#f0a0c0',gd:'#e8e8e8',wp:'#3a3a3a',wpd:'#202020'});
  fiStPal('st_priore','ancora',{co:'#c02838',cod:'#801020',col:'#e05060'});fiStPal('st_bandit','dalia',{co:'#1a1a22',cod:'#0a0a10',col:'#2a2a36',hr:'#1a1a22',hrd:'#0a0a10',sk:'#2a2a32',skd:'#1a1a22'})},
 over(c,t,X){const ts='29 GIU 1987';if(X.id!=='ad'){fiTxt(c,'TELEGRU',FSW-fiTW('TELEGRU',1)-6,6,'#ffffffaa',1)}if(t<3||X.id==='logo')fiTxt(c,'PLAY ▶',8,8,'#ffffff',1);fiTxt(c,ts+'  21:'+String(14+(t/60|0)).padStart(2,'0'),8,FSH-12,'#ffffffcc',1);
  if(X.id==='gennaro'&&t-FST.bronco.sc[9][1]>6.5){c.fillStyle='rgba(0,0,40,0.5)';c.fillRect(0,0,FSW,FSH);fiTxt(c,'STOP ■',8,8,'#ffffff',1)}},
 sc:{
 logo(c,t){c.fillStyle='#1a3aa8';c.fillRect(0,0,FSW,FSH);if(t<1.2){for(let y=0;y<FSH;y++){c.fillStyle=FSN(y+((t*60)|0)*7)<0.5?'#ddd':'#222';c.fillRect(0,y,FSW,1)}return}
  const a=t*1.5;c.save();c.translate(160,80);c.scale(Math.cos(a),1);fiStCrane(c,0,30,0.9,0,0);c.restore();const w=fiTW('TELEGRU',5);fiTxt(c,'TELEGRU',160-w/2,118,'#ffd23d',5,'#3a0a3a');fiTxt(c,'LA TV DI GRUGLIASCO',160-fiTW('LA TV DI GRUGLIASCO',1)/2,150,'#ffffff',1)},
 studio(c,t,d,X){fiStTV(c,t);c.fillStyle='#3a2a5a';c.fillRect(0,140,FSW,40);c.fillStyle='#c0a070';c.fillRect(196,118,100,30);c.fillStyle='#8a6a40';c.fillRect(196,118,100,4);
  fiStDraw(c,'vespro','st_pina',X.spk==='pina'?fiStPose('vespro','win'):fiStPose('vespro','idle'),246,150,-1,1.25);c.fillStyle='#2a2a2a';c.fillRect(228,96,2,24);c.fillRect(225,94,7,5);fiTxt(c,'NONNA PINA',200,152,'#ffd23d',1,'#000');
  const ent=Math.min(1,t/2.2);const bx=FSL(-40,110,ent);c.fillStyle='#d01828';c.beginPath();c.moveTo(bx-6,104);c.lineTo(bx-22,152);c.lineTo(bx+4,150);c.lineTo(bx+6,106);c.fill();
  fiStDraw(c,'bronco','bronco',t<2.2?fiStPose('bronco','walk',t*14):X.spk==='bronco'?fiStPose('bronco','win'):fiStPose('bronco','idle'),bx,150,1,1.5);
  if(t>2.2&&t<5){fiTxt(c,'BRONCO!',20,58,(t*6|0)%2?'#ffd23d':'#ff4a4a',4,'#000')}if(t>6.5&&t<10)fiTxt(c,'3 VOLTE CAMPIONE',12,58,'#ffd23d',2,'#000');if(t>10.5)fiTxt(c,'(TRANNE LE SCALE)',12,58,'#ffffff',2,'#000')},
 palio(c,t,d,X){const A=fiStArena(c,'Centro di Grugliasco',260+t*3,213,150);
  for(let k=0;k<22;k++){const x=(k*16+((t*4)|0)%16)-8;c.fillStyle=['#e8c090','#c08a5a','#8a5a3a'][k%3];c.beginPath();c.arc(x,160+FSN(k)*6,6,0,7);c.fill();c.fillStyle=['#c02838','#2a6aa8','#e8c040','#3a8a4a'][k%4];c.fillRect(x-7,165+FSN(k)*6,14,20)}
  fiStCrane(c,250-t*2,150,1.1,Math.sin(t*1.3)*0.1,0,Math.sin(t*3));
  fiStDraw(c,'bronco','bronco',fiStPose('bronco',X.spk==='bronco'?'win':'idle'),120,165,1,1.6);if(X.spk==='bronco'||t>8){c.fillStyle='#e8c070';c.fillRect(136,96,12,6);c.fillStyle='#c02838';c.fillRect(137,99,10,1)}},
 pigeon(c,t){c.fillStyle='#87b8e8';c.fillRect(0,0,FSW,FSH);const z=t<4?1:1;
  fiStCrane(c,250,170,2.2,0,0);c.fillStyle='rgba(135,184,232,'+(t<4?0.7:Math.max(0,0.7-(t-4)*0.4))+')';c.fillRect(150,0,170,FSH);
  fiStDraw(c,'bronco','bronco',fiStPose('bronco','idle'),70,230,1,3.2);
  if(t<2.6){c.fillStyle='#e8c070';c.fillRect(110,112,22,10);c.fillStyle='#c02838';c.fillRect(112,116,18,2);fiStPigeon(c,126,112,2,-1,0,t>1.6)}
  else{const u=t-2.6;fiStPigeon(c,126+u*90,112-u*60,2,1,(t*14|0)%2,1)}
  if(t>4.2){c.fillStyle='#ffffff';const e=Math.min(1,(t-4.2)*2);c.fillRect(84,78,10,2*e+1);c.fillRect(98,78,10,2*e+1);if(t>6)fiTxt(c,'!',120,40,'#ff2a2a',4,'#000')}},
 fight(c,t,d){fiStArena(c,'Centro di Grugliasco',230,190,160);const slow=t>9&&t<12.5;const tt=slow?9+(t-9)*0.25:t;
  const hitc=Math.floor(tt*1.3)%3;const na=t>14?0.5+Math.sin(t*4)*0.15:Math.sin(tt*2.2)*0.35;fiStCrane(c,210,168,1.5,na,0,Math.sin(tt*5)*2);
  const ka=['dir','gan','upp','mar'][Math.floor(tt*1.3)%4];fiStDraw(c,'bronco','bronco',hitc?fiStPose('bronco',ka,(tt*24)%18):fiStPose('bronco','hurt'),150+(hitc?0:-10),168,1,1.6,hitc?0:-0.2);
  if(t<3){fiTxt(c,'ROUND 7',160-fiTW('ROUND 7',4)/2,24,'#ffd23d',4,'#000')}if(slow){fiTxt(c,'REPLAY',10,20,(t*3|0)%2?'#ff2a2a':'#ffffff',3,'#000')}
  if(t>12.5){fiTxt(c,'IN DIRETTA DA 3 ORE',160-fiTW('IN DIRETTA DA 3 ORE',2)/2,24,'#ffd23d',2,'#000')}if(((tt*1.3)%1)<0.12){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH)}},
 crack(c,t,d,X){fiStArena(c,'Centro di Grugliasco',230,190,160);fiStCrane(c,210,168,1.5,0.6,t>0.3);fiStDraw(c,'bronco','bronco',fiStPose('bronco','win'),140,168,1,1.6);
  if(t>0.3&&t<0.5){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH)}if(t>1.6){c.fillStyle='#c02838';c.fillRect(0,70,FSW,26);fiTxt(c,'BANDITO A VITA',160-fiTW('BANDITO A VITA',3)/2,75,'#ffffff',3)}
  if(t>3){const px=FSL(340,270,(t-3)/1);fiStDraw(c,'ancora','st_priore',fiStPose('ancora','idle'),px,168,-1,1.4);c.fillStyle='#ffffff';c.save();c.translate(px-20,118);c.rotate(-0.6+Math.sin(t*8)*0.3);c.fillRect(0,0,14,3);c.restore();fiTxt(c,'IL PRIORE',px-30,172,'#ffd23d',1,'#000')}},
 ad(c,t,d,X){const g=c.createRadialGradient(160,90,10,160,90,200);g.addColorStop(0,'#ffe8a0');g.addColorStop(1,'#d04020');c.fillStyle=g;c.fillRect(0,0,FSW,FSH);
  for(let k=0;k<12;k++){const a=k/12*Math.PI*2+t;c.fillStyle='rgba(255,255,255,0.25)';c.beginPath();c.moveTo(160,90);c.lineTo(160+Math.cos(a)*260,90+Math.sin(a)*260);c.lineTo(160+Math.cos(a+0.2)*260,90+Math.sin(a+0.2)*260);c.fill()}
  c.save();c.translate(110,90);c.rotate(Math.sin(t*2)*0.2);c.fillStyle='#8a2a2a';c.beginPath();c.ellipse(0,0,38,14,0,0,7);c.fill();c.fillStyle='#c84a4a';c.beginPath();c.ellipse(-2,-3,32,9,0,0,7);c.fill();c.fillStyle='#f0d0c0';for(let k=0;k<10;k++)c.fillRect(-28+FSN(k)*56,-8+FSN(k+3)*14,2,2);c.restore();
  fiTxt(c,'SALAME',20,20,'#ffffff',4,'#7a1a1a');fiTxt(c,'BERTOLOTTI',20,48,'#ffd23d',3,'#7a1a1a');
  fiStDraw(c,'bronco','bronco',fiStPose('bronco','idle'),250,178,-1,1.6);c.fillStyle='#f8f8f0';c.fillRect(214,98,30,18);fiTxt(c,X.spk==='bronco'||t>6?'MENO':'PIÙ',218,100,'#000',1);fiTxt(c,'MAIALE',216,108,'#000',1)},
 flyer(c,t,d,X){c.fillStyle='#4a3a2a';c.fillRect(0,0,FSW,FSH);c.save();c.translate(160,90);c.rotate(-0.05);const z=1+Math.min(1,t/6)*0.6;c.scale(z,z);c.fillStyle='#f0e8d0';c.fillRect(-80,-60,160,120);
  fiTxt(c,'HUSS',-fiTW('HUSS',5)/2,-50,'#c02838',5);fiTxt(c,'TORNEO SENZA REGOLE',-fiTW('TORNEO SENZA REGOLE',1)/2,-18,'#000',1);fiTxt(c,'VINCI LA',-fiTW('VINCI LA',2)/2,0,'#000',2);
  const blur=t>2.5&&t<7;const wd=blur?'CINTURA':'CAMPANA';const col=blur?'#c02838':'#000';fiTxt(c,wd,-fiTW(wd,3)/2+(blur?(FSN((t*20)|0)-0.5)*3:0),16,col,3);c.restore();
  if(t>7){fiStDraw(c,'bronco','bronco',fiStPose('bronco','win'),70,200,1,2.2);c.fillStyle='#ffd23d';c.fillRect(42,140,56,8);c.fillStyle='#c09020';c.fillRect(62,138,16,12)}},
 bell(c,t,d,X){c.fillStyle='#120a20';c.fillRect(0,0,FSW,FSH);c.fillStyle='rgba(255,240,200,0.25)';c.beginPath();c.moveTo(130,0);c.lineTo(80,180);c.lineTo(260,180);c.lineTo(190,0);c.fill();c.fillStyle='#3a2a4a';c.fillRect(0,160,FSW,20);
  fiStDraw(c,'dalia','st_bandit',Object.assign({},fiStPose('dalia','idle'),{wp:0}),230,162,-1,1.5);c.fillStyle='#0a0a10';c.fillRect(221,104,20,3);c.fillRect(224,90,14,15);c.fillStyle='#c0a040';c.save();c.translate(212,112);c.rotate(0.3);c.beginPath();c.moveTo(0,0);c.lineTo(-14,-5);c.lineTo(-14,7);c.closePath();c.fill();c.restore();
  const tie=t>6.5;fiStDraw(c,'bronco','bronco',fiStPose('bronco',tie?'win':'idle'),120,162,1,1.6);
  const bx=tie?124:FSL(190,150,t/2),by=tie?128:110;c.fillStyle='#8a8a92';c.beginPath();c.moveTo(bx-9,by+12);c.lineTo(bx-6,by-4);c.quadraticCurveTo(bx,by-10,bx+6,by-4);c.lineTo(bx+9,by+12);c.fill();c.fillStyle='#c8c8d0';c.fillRect(bx-4,by-2,2,10);
  if(tie){c.strokeStyle='#d8c890';c.lineWidth=1;c.beginPath();c.moveTo(106,130);c.lineTo(142,130);c.stroke()}},
 gennaro(c,t){c.fillStyle='#6a7aa0';c.fillRect(0,0,FSW,FSH);fiStArena(c,'Centro di Grugliasco',150,240,190);c.fillStyle='rgba(30,20,60,0.35)';c.fillRect(0,0,FSW,FSH);
  c.fillStyle='#2a2a32';c.fillRect(196,60,5,130);c.fillRect(180,56,36,6);c.fillStyle='#ffe8a0';c.fillRect(186,62,24,4);
  const lk=t>3.5;fiStPigeon(c,200,56,2.6,lk?1:-1,0,t<5);if(lk){c.fillStyle='#ffffff';c.fillRect(222,18,2,2)}
  if(t>6.5){fiTxt(c,'CONTINUA... FORSE',160-fiTW('CONTINUA... FORSE',2)/2,150,'#ffd23d',2,'#000')}}
 }};
