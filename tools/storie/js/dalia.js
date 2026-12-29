// ---- DALIA: «Sei nomi» — western all'italiana ----
function fiStTown(c,ox){c.fillStyle='#e8e0d0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#fff';c.beginPath();c.arc(250,30,18,0,7);c.fill();
 c.fillStyle='#8a7050';c.fillRect(0,140,FSW,40);const B=[[0,60,70,'SALOON'],[80,48,60,'BANCA'],[150,70,40,''],[200,40,70,'POLVERE'],[280,56,60,'EMPORIO']];
 for(const[x,h,w,n]of B){const X=x-ox;c.fillStyle='#5a4030';c.fillRect(X,140-h-40,w,h+40);c.fillStyle='#3a2818';for(let k=0;k<w;k+=6)c.fillRect(X+k,140-h-40,1,h+40);c.fillStyle='#2a1a10';c.fillRect(X+w*0.3,110,w*0.4,30);if(n){c.fillStyle='#c8b898';c.fillRect(X+4,140-h-34,w-8,10);fiTxt(c,n,X+w/2-fiTW(n,1)/2,140-h-32,'#2a1a10',1)}}
 c.fillStyle='#4a3020';const tx=170-ox*0.5;c.fillRect(tx,40,14,100);c.beginPath();c.moveTo(tx-3,40);c.lineTo(tx+7,22);c.lineTo(tx+17,40);c.fill();c.fillStyle='#c8b898';c.fillRect(tx+4,48,6,8)}
function fiStCyl(c,x,y,r,rot,n){c.save();c.translate(x,y);c.rotate(rot);c.fillStyle='#606060';c.beginPath();c.arc(0,0,r,0,7);c.fill();c.fillStyle='#909090';c.beginPath();c.arc(-r*0.15,-r*0.15,r*0.9,0,7);c.fill();
 const N=['BLAKE','HOLT','REYES','MORAN','SILAS','CORVO'];for(let k=0;k<6;k++){const a=k/6*Math.PI*2;const cx=Math.cos(a)*r*0.58,cy=Math.sin(a)*r*0.58;c.fillStyle=k<n?'#202020':'#c8a040';c.beginPath();c.arc(cx,cy,r*0.2,0,7);c.fill();
  c.save();c.translate(Math.cos(a)*r*1.12,Math.sin(a)*r*1.12);c.rotate(-rot);fiTxt(c,N[k],-fiTW(N[k],1)/2,-3,'#f0e8d8',1);if(k<n){c.fillStyle='#f0e8d8';c.fillRect(-14,-1,28,2)}c.restore()}c.fillStyle='#404040';c.beginPath();c.arc(0,0,r*0.12,0,7);c.fill();c.restore()}
function fiStHorse(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);c.fillStyle='#2a1a10';const g=Math.sin(t*12);c.beginPath();c.ellipse(0,-22,20,8,0,0,7);c.fill();c.beginPath();c.moveTo(13,-27);c.lineTo(21,-36);c.lineTo(27,-33);c.lineTo(20,-21);c.fill();c.beginPath();c.moveTo(20,-38);c.lineTo(33,-31);c.lineTo(31,-27);c.lineTo(19,-31);c.fill();c.fillRect(20,-41,2,4);
 for(const[lx,ph]of[[-16,0],[-10,2],[12,1],[18,3]]){const a=Math.sin(t*12+ph)*0.5;c.save();c.translate(lx,-16);c.rotate(a);c.fillRect(-1.5,0,3,16);c.restore()}c.beginPath();c.moveTo(-20,-26);c.lineTo(-30,-14+g*2);c.lineTo(-22,-20);c.fill();c.restore()}
FSR.dalia={t:'Sei nomi',st:'sepia',
 pre(){fiStPal('st_ezra','dalia',{ht:'#101010',htd:'#080808',htl:'#202020',co:'#1a1a1a',cod:'#0a0a0a',col:'#2a2a2a',hr:'#3a3a3a',sc:'#2a2a2a',pa:'#1a1a1a',bo:'#101010'});
  fiStPal('st_amos','ancora',{sk:'#d8b090',bd:'#e8e8e8',bdd:'#b0b0b0',st:'#a08060',std:'#806040',cp:'#5a4a3a',sb:'#806040'});fiStPal('st_kid','elio',{hr:'#101010',hrd:'#080808',hrl:'#202020',ja:'#1a1a1a',jad:'#0a0a0a',jal:'#2a2a2a',sn:'#101010'})},
 sc:{
 noon(c,t){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);if(t<4){fiStTown(c,t*4);return}const z=t<8?6:7;c.save();c.beginPath();c.rect(0,50,FSW,80);c.clip();c.fillStyle='#3a2a1a';c.fillRect(0,0,FSW,FSH);fiStDraw(c,'dalia','dalia',Object.assign({},fiStPose('dalia','idle'),{wp:0}),150,90+z*31,1,z);c.restore()},
 cyl(c,t){c.fillStyle='#1a1a1a';c.fillRect(0,0,FSW,FSH);const n=Math.min(5,Math.floor(t/2));const rot=-(Math.floor(t/2)+Math.min(1,(t%2)*4))*Math.PI/3;fiStCyl(c,160,96,52,rot,n);
  if(t>9.4&&t<10.4){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH)}if(t>13){c.fillStyle='rgba(0,0,0,'+Math.min(0.6,(t-13)/2)+')';c.fillRect(0,0,FSW,FSH);fiTxt(c,'CORVO',160-fiTW('CORVO',5)/2,80,'#e8e0d0',5)}},
 town(c,t){fiStTown(c,20+t*2);for(let k=0;k<2;k++){const x=((t*40+k*180)%420)-60;c.strokeStyle='#3a2818';c.lineWidth=1;c.beginPath();c.arc(x,150-Math.abs(Math.sin(t*5+k))*6,6,0,7);c.stroke()}
  fiStDraw(c,'dalia','dalia',t<6?fiStPose('dalia','walk',t*16):Object.assign({},fiStPose('dalia','idle'),{wp:0}),FSL(-20,140,t/6),158,1,1.5);
  fiStDraw(c,'elio','st_kid',Object.assign({},fiStPose('elio','idle'),{wp:0}),240,158,-1,1.0);c.fillStyle='#e8d8a0';c.fillRect(186,128,40-Math.max(0,Math.sin(t*2))*10,2)},
 porch(c,t,d,X){c.fillStyle='#e8e0d0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#5a4030';c.fillRect(170,30,150,120);c.fillStyle='#3a2818';c.fillRect(170,30,150,8);for(let k=0;k<5;k++)c.fillRect(176+k*30,38,4,112);c.fillStyle='#8a7050';c.fillRect(0,150,FSW,30);c.fillStyle='#6a5038';c.fillRect(170,140,150,10);
  const rk=Math.sin(t*1.5)*0.06;fiStDraw(c,'ancora','st_amos',Object.assign({},fiPO('ancora',{hy:10,tl:-8,fx:10,fy:10,bx:6,by:10,ax:10,ay:22,cx:6,cy:22}),{wp:0}),250,142,-1,1.6,rk);c.fillStyle='#2a1a10';c.fillRect(232,128,26,3);c.fillRect(234,128,3,16);
  if(X.spk!=='amos'){c.fillStyle='#c0c0c0';c.fillRect(244,102,6,2)}fiStDraw(c,'dalia','dalia',Object.assign({},fiStPose('dalia','idle'),{wp:0}),110,160,1,1.6)},
 truth(c,t){c.fillStyle='#2a2a2a';c.fillRect(0,0,FSW,FSH);const fl=Math.sin(t*9)*0.5+0.5;c.fillStyle='#606060';c.fillRect(0,140,FSW,40);
  c.fillStyle='#202020';c.fillRect(110,80,100,60);c.beginPath();c.moveTo(104,80);c.lineTo(160,46);c.lineTo(216,80);c.fill();for(let k=0;k<26;k++){const x=110+FSN(k)*100,h=20+FSN(k+((t*8)|0))*50;c.fillStyle=k%2?'#f0f0f0':'#c0c0c0';c.beginPath();c.moveTo(x-6,82);c.lineTo(x,82-h);c.lineTo(x+6,82);c.fill()}
  fiStDraw(c,'dalia','st_ezra',fiStPose('dalia','idle'),70,152,1,1.5);if(t>8){for(let k=0;k<5;k++){fiStDraw(c,'bronco','bronco',fiStPose('bronco','idle'),240+k*14,152,-1,0.7,0,0.7)}}},
 ezra(c,t,d,X){c.fillStyle='#e8e0d0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#8a7050';c.fillRect(0,140,FSW,40);
  if(t<3.4){c.save();c.beginPath();c.rect(0,60,FSW,90);c.clip();fiStDraw(c,'dalia','st_ezra',fiStPose('dalia','walk',t*12),FSL(340,180,t/3.4),300,-1,5);c.restore();return}
  fiStDraw(c,'dalia','st_ezra',X.spk==='ezra'?fiStPose('dalia','win'):fiStPose('dalia','idle'),220,152,-1,1.7);fiStDraw(c,'dalia','dalia',Object.assign({},fiStPose('dalia','idle'),{wp:0}),90,152,1,1.7)},
 crow(c,t){c.fillStyle='#5a4a3a';c.fillRect(0,0,FSW,FSH);const g=Math.min(1,t/2.5);c.fillStyle='#e0c0a0';c.beginPath();c.ellipse(160,100,60,44,0,0,7);c.fill();for(let k=0;k<4;k++){c.fillRect(110+k*24,40,16,50)}c.fillRect(214,80,50,16);
  c.fillStyle='#101010';c.save();c.translate(160,102);c.beginPath();c.ellipse(0,0,14,8,0,0,7);c.fill();c.beginPath();c.arc(14,-6,6,0,7);c.fill();c.beginPath();c.moveTo(18,-6);c.lineTo(28,-3);c.lineTo(18,-2);c.fill();c.beginPath();c.moveTo(-6,-4);c.lineTo(-26,-22);c.lineTo(-8,4);c.fill();c.beginPath();c.moveTo(-12,2);c.lineTo(-24,10);c.lineTo(-10,6);c.fill();c.restore();
  c.fillStyle='#1a1a1a';c.beginPath();c.moveTo(100,40-g*0);c.lineTo(100+0,40);c.rect(96,30-g*80,140,120);c.fill()},
 duel(c,t){const k=Math.floor(t/1.5)%4;const shot=t>12&&t<12.25;if(shot){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);return}
  if(t>12.25){fiStTown(c,40);fiStDraw(c,'dalia','dalia',fiStPose('dalia','spa',8),80,158,1,1.6);fiStDraw(c,'dalia','st_ezra',fiStPose('dalia','lie'),250,160,-1,1.6);const u=Math.min(1,(t-12.25)/2);c.fillStyle='#101010';c.save();c.translate(240+u*40,150-Math.sin(u*Math.PI)*16);c.rotate(u*6);c.fillRect(-9,-2,18,3);c.fillRect(-5,-8,10,6);c.restore();return}
  c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);c.save();c.beginPath();c.rect(0,56,FSW,68);c.clip();c.fillStyle='#3a2a1a';c.fillRect(0,0,FSW,FSH);
  if(k===0)fiStDraw(c,'dalia','dalia',Object.assign({},fiStPose('dalia','idle'),{wp:0}),150,90+6*31,1,6);else if(k===1)fiStDraw(c,'dalia','st_ezra',Object.assign({},fiStPose('dalia','idle'),{wp:0}),170,90+6*31,-1,6);else if(k===2){fiStDraw(c,'dalia','dalia',fiStPose('dalia','idle'),150,300,1,6)}else{fiStTown(c,40)}c.restore()},
 five(c,t){c.fillStyle='#1a1a1a';c.fillRect(0,0,FSW,FSH);fiStCyl(c,110,92,48,t*0.1,6);fiStDraw(c,'dalia','dalia',Object.assign({},fiStPose('dalia','idle'),{wp:0}),240,170,-1,2)},
 ride(c,t){c.fillStyle='#e8e0d0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#fff';c.beginPath();c.arc(250,96,34,0,7);c.fill();c.fillStyle='#8a7050';c.fillRect(0,130,FSW,50);
  if(t<4){fiStDraw(c,'elio','st_kid',Object.assign({},fiStPose('elio','win'),{wp:0}),160,140,-1,1.2);c.fillStyle='#e8d8b8';c.fillRect(124,88,40,18);fiTxt(c,'HUSS',128,92,'#101010',2)}
  const x=t<4?90:90+(t-4)*20;fiStHorse(c,x,140,1.6,t);fiStDraw(c,'dalia','dalia',fiPO('dalia',{hy:14,fx:8,fy:8,bx:-6,by:8,ax:12,ay:24,cx:8,cy:22}),x-4,104,1,1.2);if(t>9){c.fillStyle='rgba(0,0,0,'+Math.min(1,(t-9)/2.5)+')';c.fillRect(0,0,FSW,FSH)}}
 }};
