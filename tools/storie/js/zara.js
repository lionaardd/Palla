function fiStZara(c,x,y,s,col){fiTxt(c,'ZA',x,y,col,s);const w=fiTW('ZA',s)+s,wr=fiTW('R',s);c.save();c.translate(x+w+wr,y);c.scale(-1,1);fiTxt(c,'R',0,0,col,s);c.restore();fiTxt(c,'A',x+w+wr+s,y,col,s)}
// ---- ZARA: «L'incontro venduto» — falso documentario ----
function fiStGym(c,t,cx){c.fillStyle='#3a3430';c.fillRect(0,0,FSW,FSH);c.fillStyle='#4a423a';for(let k=0;k<10;k++)c.fillRect(k*36-(cx||0)%36,0,30,110);c.fillStyle='#2a2420';c.fillRect(0,0,FSW,16);for(let k=0;k<8;k++){c.fillStyle='#1a1614';c.fillRect(k*44-(cx||0)%44,0,6,16)}
 const tr=Math.sin(t*20)*((t%9)<3?1.5:0);c.fillStyle='rgba(230,220,180,'+(0.08+0.05*Math.sin(t*3))+')';c.beginPath();c.moveTo(150,0);c.lineTo(90,160);c.lineTo(250,160);c.lineTo(200,0);c.fill();
 c.fillStyle='#5a4a3a';c.fillRect(0,150,FSW,30);for(let k=0;k<5;k++){const px=((k*90+(t%9)*0)%FSW);c.fillStyle='rgba(255,255,255,0.4)';c.fillRect(px+FSN(k+((t*4)|0))*4,((t*30+k*40)%140)+16,1,1)}
 // sacco
 c.fillStyle='#202020';c.fillRect(48-(cx||0)*0.2,16,2,40);c.fillStyle='#8a2a2a';c.fillRect(40-(cx||0)*0.2+tr,56,18,52);c.fillStyle='#a03a3a';c.fillRect(42-(cx||0)*0.2+tr,58,6,48)}
function fiStRing(c,x,y,w){c.fillStyle='#3a5a8a';c.fillRect(x,y,w,8);c.fillStyle='#2a3a5a';c.fillRect(x,y+8,w,30);c.fillStyle='#c02838';for(const yy of[-34,-24,-14])c.fillRect(x,y+yy,w,2);c.fillStyle='#d8d8d8';c.fillRect(x-2,y-40,4,40);c.fillRect(x+w-2,y-40,4,40)}
FSR.zara={t:'L\'incontro venduto',st:'doc',
 pre(){fiStPal('st_tonino','bronco',{ov:'#3a4a6a',ovd:'#2a3448',ovl:'#5a6a8a',sk:'#c89070',hr:'#e0e0e0'});fiStPal('st_valeria','zara',{hr:'#e0b050',hrl:'#f8d890',co:'#e8e0d0',cod:'#a8a090',col:'#ffffff',sh:'#2a6aa8',shd:'#1a4a78',shl:'#5a9ad8',sk:'#f0c8a0',skd:'#c08a68'});fiStPal('st_samir','elio',{hr:'#2a1a10',hrd:'#1a0a05',hrl:'#3a2a20',ja:'#c02838',jad:'#801818',jal:'#e05050',sk:'#c08a5a',skd:'#8a5a3a'});
  fiStPal('st_zaraR','zara',{});fiStPal('st_ban3','dalia',{co:'#1a1a22',cod:'#0a0a10',col:'#2a2a36',hr:'#1a1a22',sk:'#2a2a32',skd:'#1a1a22'})},
 over(c,t,X){const T=FST.zara,sc=T.sc.find(s=>s[0]===X.id),lt=sc?t-sc[1]:0;
  if(X.id==='gym'&&lt<5){fiTxt(c,'LA PALESTRA SOTTO I BINARI',160-fiTW('LA PALESTRA SOTTO I BINARI',1)/2,70,'#f0ead8',1);fiTxt(c,'TORINO',160-fiTW('TORINO',1)/2,82,'#c8c0a8',1)}
  if(X.spk==='tonino'&&X.id!=='ring')fiStLower(c,'TONINO «IL MURO» MARRAS','ALLENATORE',t-X.ln[0]);if(X.spk==='zara'&&(X.id==='gym'||X.id==='money'))fiStLower(c,'ZARA BENALI','PUGILE',t-X.ln[0]);if(X.spk==='samir')fiStLower(c,'SAMIR, 10 ANNI','TIFOSO',t-X.ln[0]);if(X.spk==='valeria'&&lt>6)fiStLower(c,'VALERIA CONTI','REGISTA',t-X.ln[0]);
  if(X.id==='archive'){fiTxt(c,'ARCHIVIO · 2018',FSW-fiTW('ARCHIVIO · 2018',1)-18,20,'#f0ead8',1)}c.fillStyle='#ff2a2a';if(X.id!=='archive'&&X.id!=='end'&&((t*1.2)|0)%2){c.beginPath();c.arc(FSW-22,22,2,0,7);c.fill();fiTxt(c,'REC',FSW-48,19,'#f0ead8',1)}},
 sc:{
 gym(c,t){fiStGym(c,t,t*3);const pu=t>6.3&&t<9;fiStDraw(c,'zara','zara',pu?fiStPose('zara',['jab','gom','jab','gin'][Math.floor((t-6.3)*2.5)%4],((t-6.3)*24)%10):fiStPose('zara','idle'),110,160,1,1.6);
  if(t<6){c.fillStyle='rgba(0,0,0,'+(1-t/6)*0.6+')';c.fillRect(0,0,FSW,FSH)}const sh=(t%9)<3?Math.sin(t*40):0;c.fillStyle='rgba(255,255,255,'+(Math.abs(sh)*0.04)+')';c.fillRect(0,0,FSW,FSH)},
 tonino(c,t,d,X){fiStGym(c,t+20,40);fiStRing(c,40,140,240);const s=X.spk==='samir';
  if(!s){fiStDraw(c,'bronco','st_tonino',Object.assign({},fiStPose('bronco',X.spk==='tonino'?'win':'idle'),{wp:0}),190,142,-1,1.6)}
  else{fiStDraw(c,'elio','st_samir',Object.assign({},fiStPose('elio','win'),{wp:0}),150,150,1,1.3);c.fillStyle='#f8f4e8';c.fillRect(160,70,70,30);fiStZara(c,170,74,2,'#c02838');fiTxt(c,'4EVER',176,88,'#202020',1)}},
 archive(c,t){c.fillStyle='#202020';c.fillRect(0,0,FSW,FSH);const fl=0.6+FSN((t*12)|0)*0.4;fiStRing(c,20,150,280);c.fillStyle='#606060';for(let k=0;k<24;k++){c.beginPath();c.arc(k*14+4,40+FSN(k)*10,6,0,7);c.fill()}
  const down=t>6.8;fiStDraw(c,'zara','zara',down?(t>7.6?fiStPose('zara','lie'):fiStPose('zara','hurt')):fiStPose('zara','idle'),140,150,1,1.5,down&&t<7.6?-0.3:0);fiStDraw(c,'zara','st_valeria',t>5.8&&t<6.8?fiStPose('zara','jab',(t-5.8)*20):fiStPose('zara','idle'),190,150,-1,1.5);
  if(t>9&&t<12){fiTxt(c,String(Math.min(10,8+Math.floor((t-9)*0.9))),150,60,'#ffffff',4)}c.fillStyle='rgba(0,0,0,'+(1-fl)+')';c.fillRect(0,0,FSW,FSH);c.fillStyle='rgba(255,255,255,0.5)';c.fillRect((FSN((t*24)|0)*FSW)|0,0,1,FSH)},
 money(c,t){fiStGym(c,t+40,t*6);const items=[[70,120,'GUANTONI'],[150,60,'CORDE'],[240,100,'SACCHI']];items.forEach(([x,y,n],i)=>{if(t>6+i*2){c.strokeStyle='#c02838';c.lineWidth=1;c.strokeRect(x-14,y-14,28,28);fiTxt(c,n,x-fiTW(n,1)/2,y+16,'#f0ead8',1)}});
  fiStDraw(c,'zara','zara',fiStPose('zara','idle'),200,160,-1,1.7)},
 twist(c,t){c.fillStyle='#14100c';c.fillRect(0,0,FSW,FSH);c.fillStyle='rgba(230,210,160,0.12)';c.beginPath();c.arc(170,80,70,0,7);c.fill();c.fillStyle='#5a4a3a';c.fillRect(0,150,FSW,30);
  const z=1+t*0.02;fiStDraw(c,'bronco','st_tonino',Object.assign({},fiStPose('bronco','idle'),{wp:0}),170,190,-1,2.6*z)},
 climb(c,t){const ph=Math.floor(t/2.5)%8,u=(t%2.5)/2.5;
  if(ph===0||ph===4){c.fillStyle='#c8a070';c.fillRect(0,0,FSW,FSH);c.fillStyle='#e8c890';c.beginPath();c.arc(260,110,30,0,7);c.fill();c.fillStyle='#4a3a2a';c.fillRect(0,130,FSW,50);fiStDraw(c,'zara','zara',fiStPose('zara','walk',t*30),60+u*200,140,1,1.3)}
  else if(ph===1||ph===5){fiStGym(c,t,t*20);fiStDraw(c,'zara','zara',fiStPose('zara',['jab','gom','gin','raf'][Math.floor(t*3)%4],(t*24)%12),110,160,1,1.7)}
  else if(ph===2){fiStGym(c,t,0);c.fillStyle='#d8d0b8';c.fillRect(0,0,FSW,30);c.fillStyle='#8a8070';c.fillRect(((u*400)|0)-80,4,240,22);fiStDraw(c,'elio','st_samir',fiStPose('elio','walk',t*30),40+u*240,160,1,1.2)}
  else{const op=['rocca','bronco','dalia','nebbia'][ph%4];fiStArena(c,'Metropolitana',256,213,160);fiStDraw(c,'zara','zara',fiStPose('zara',['raf','gin','gom'][ph%3],u*20),130,160,1,1.6);fiStDraw(c,op,op,u>0.5?fiStPose(op,'hurt'):fiStPose(op,'idle'),190+u*20,160,-1,1.6)}
  if(u<0.03){c.fillStyle='rgba(255,255,255,0.7)';c.fillRect(0,0,FSW,FSH)}},
 bell(c,t,d,X){c.fillStyle='#14100c';c.fillRect(0,0,FSW,FSH);c.fillStyle='rgba(230,210,160,0.2)';c.beginPath();c.moveTo(200,0);c.lineTo(170,150);c.lineTo(260,150);c.lineTo(230,0);c.fill();c.fillStyle='#3a3028';c.fillRect(0,150,FSW,30);
  fiStDraw(c,'dalia','st_ban3',Object.assign({},fiStPose('dalia','idle'),{wp:0}),216,152,-1,1.5);c.fillStyle='#0a0a10';c.fillRect(205,96,20,3);c.fillRect(208,82,14,15);
  c.fillStyle='#8a8a92';c.beginPath();c.moveTo(176,152);c.lineTo(180,126);c.quadraticCurveTo(188,118,196,126);c.lineTo(200,152);c.fill();fiStDraw(c,'zara','zara',fiStPose('zara',X.spk==='zara'?'win':'idle'),100,154,1,1.7)},
 val(c,t,d,X){fiStGym(c,t+60,0);const z=t<3?1:1.15;if(t<3){c.fillStyle='rgba(0,0,0,0.5)';c.fillRect(0,0,FSW,FSH);c.strokeStyle='#f0ead8';c.lineWidth=1;c.strokeRect(20,24,280,132);fiTxt(c,'REC',30,30,'#ff2a2a',1)}
  fiStDraw(c,'zara','zara',fiStPose('zara','idle'),100,160,1,1.6);fiStDraw(c,'zara','st_valeria',Object.assign({},fiStPose('zara',X.spk==='valeria'?'win':'idle'),{wp:0}),220,160,-1,1.6);
  if(t>2.6&&t<5){c.fillStyle='#202020';c.save();c.translate(236,112);c.rotate(0.4);c.fillRect(-10,-6,20,12);c.fillRect(8,-3,6,6);c.restore()}},
 ring(c,t){fiStArena(c,'Metropolitana',256,213,150);c.fillStyle='rgba(20,16,12,0.45)';c.fillRect(0,0,FSW,FSH);fiStRing(c,30,150,260);
  const tr=t>1&&t<9;if(tr){c.fillStyle='#d8d0b8';c.fillRect(0,14,FSW,24);c.fillStyle='#4a4a52';for(let k=0;k<12;k++)c.fillRect(((k*60-t*260)%800+800)%800-120,18,40,14)}
  fiStDraw(c,'zara','zara',fiStPose('zara','guard'),118,152,1,1.5);fiStDraw(c,'zara','st_valeria',fiStPose('zara','guard'),210,152,-1,1.5);fiStDraw(c,'bronco','st_tonino',Object.assign({},fiStPose('bronco','idle'),{wp:0}),164,150,1,1.2);
  fiStDraw(c,'elio','st_samir',Object.assign({},fiStPose('elio','win'),{wp:0}),40,180,1,1.2);c.fillStyle='#f8f4e8';c.fillRect(22,96,40,18);fiStZara(c,27,100,1,'#c02838');if(t>10.2&&t<10.6){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH)}},
 end(c,t){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);if(t>0.5)fiTxt(c,'ULTIMO ROUND',160-fiTW('ULTIMO ROUND',4)/2,80,'#f0ead8',4)}
 }};
