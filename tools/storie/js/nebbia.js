// ---- NEBBIA: «Lettere a una figlia di fumo» — teatro delle ombre ----
const FSSIL={ol:'#101010',sk:'#101010',skd:'#101010',skl:'#101010',co:'#101010',cod:'#101010',col:'#101010',sc:'#101010',scd:'#101010',wr:'#101010',wrd:'#101010',wp:'#101010',wpd:'#101010',hr:'#101010',hrl:'#101010',hrd:'#101010',ey:'#101010',wh:'#101010',sh:'#101010',shd:'#101010',shl:'#101010',hb:'#101010',hbd:'#101010'};
const FSGHO={ol:'#7a7a7a',sk:'#8a8a8a',skd:'#8a8a8a',co:'#7e7e7e',cod:'#787878',col:'#8a8a8a',sc:'#8a8a8a',scd:'#808080',wr:'#808080',wrd:'#7a7a7a',wp:'#8a8a8a',wpd:'#808080',ey:'#8a8a8a',wh:'#8a8a8a'};
function fiStHat(c,x,y,s,r){c.save();c.translate(x,y);if(r)c.rotate(r);c.fillStyle='#101010';c.beginPath();c.moveTo(-11*s,0);c.lineTo(0,-6*s);c.lineTo(11*s,0);c.closePath();c.fill();c.restore()}
function fiStFog(c,t,n,a,sp){for(let k=0;k<n;k++){const x=((FSN(k)*FSW*1.6+t*(sp||8)*(0.5+FSN(k+3)))%(FSW*1.6))-FSW*0.3,y=60+FSN(k+7)*110;c.fillStyle='rgba(240,240,240,'+(a*(0.5+FSN(k+11)*0.5))+')';c.beginPath();c.ellipse(x,y,30+FSN(k+2)*40,12+FSN(k+5)*10,0,0,7);c.fill()}}
function fiStHills(c,ox){c.fillStyle='#101010';c.beginPath();c.moveTo(0,FSH);for(let x=0;x<=FSW;x+=8)c.lineTo(x,130-Math.sin((x+ox)*0.02)*18-Math.sin((x+ox)*0.05)*8);c.lineTo(FSW,FSH);c.fill();
 for(let k=0;k<7;k++){const x=((k*60-ox*0.8)%420+420)%420-40;c.fillRect(x,92,3,40);c.beginPath();c.moveTo(x-12,104);c.lineTo(x+1.5,70);c.lineTo(x+15,104);c.fill()}}
function fiStLamp(c,x,y,on){c.fillStyle='#101010';c.fillRect(x-1,y-14,2,6);c.fillRect(x-6,y-8,12,2);c.fillRect(x-6,y+10,12,2);c.fillStyle=on?'#f0c060':'#606060';c.fillRect(x-5,y-6,10,16)}
FSR.nebbia={t:'Lettere a una figlia di fumo',st:'shadow',
 pre(){fiStPal('st_nsil','nebbia',FSSIL);fiStPal('st_nghost','nebbia',FSGHO);fiStPal('st_hsil','nebbia',FSSIL)},
 sc:{
 lantern(c,t){FSG.lamp=Math.min(1,t/2.5);FSG.real=0;c.fillStyle='#ffffff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,0,FSW,10);c.fillRect(0,FSH-10,FSW,10);
  const op=Math.min(1,Math.max(0,(t-1)/2));c.fillStyle='#101010';c.save();c.translate(160,120);c.fillRect(-50,-2,100*op,4);c.restore();
  c.fillStyle='#d0d0d0';c.fillRect(110,60,100*op,64);c.fillStyle='#101010';for(let k=0;k<6;k++)if(op>0.5)c.fillRect(118,70+k*8,(60+FSN(k)*24)*op,1);
  c.fillStyle='#101010';c.beginPath();c.ellipse(96,118,16,10,0.3,0,7);c.fill();c.fillRect(70,112,20,30);c.beginPath();c.ellipse(226,118,16,10,-0.3,0,7);c.fill();c.fillRect(232,112,20,30)},
 mountain(c,t){FSG.lamp=1;FSG.real=0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);fiStHills(c,t*14);const ax=90+t*7,hx=40+t*5;
  if(t<11){fiStDraw(c,'nebbia','st_nsil',fiStPose('nebbia','walk',t*22),ax,134,1,0.75);fiStHat(c,ax+1,107,1.1)}fiStDraw(c,'nebbia','st_hsil',fiStPose('nebbia','walk',t*18),hx,136,1,1.1);
  if(t>8)fiStFog(c,t,14,Math.min(0.95,(t-8)/3),14);if(t>12.5){const u=Math.min(1,(t-12.5)/3);fiStHat(c,FSL(ax+20,hx+24,u),FSL(110,130,u),1.1,-u*8)}},
 huss(c,t){FSG.lamp=1;FSG.real=0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);const ops=['bronco','rocca','dalia'];const i=Math.min(2,Math.floor(t/3)),u=(t%3)/3;
  if(t<9){const op=ops[i];fiStPal('st_sil_'+op,op,Object.fromEntries(Object.keys(FIPAL[op]).map(k=>[k,'#101010'])));fiStDraw(c,'nebbia','st_hsil',fiStPose('nebbia',['pug','cal','rot'][i],u*18),130,152,1,1.6);fiStDraw(c,op,'st_sil_'+op,u>0.5?fiStPose(op,'hurt'):fiStPose(op,'idle'),196+(u>0.5?u*20:0),152,-1,1.6)}
  else{const sh=t>9.5&&t<12?Math.sin(t*60)*2:0;c.save();c.translate(sh,0);c.fillStyle='#101010';c.beginPath();c.moveTo(130,110);c.lineTo(136,60);c.quadraticCurveTo(160,40,184,60);c.lineTo(190,110);c.fill();c.fillRect(158,30,4,14);c.restore();fiStDraw(c,'nebbia','st_hsil',fiStPose('nebbia','win'),90,152,1,1.6)}},
 ret(c,t){FSG.lamp=0.9;FSG.real=0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);c.fillRect(196,40,6,110);c.fillRect(270,40,6,110);c.fillRect(196,34,80,8);
  const a=Math.min(1,t/3);fiStDraw(c,'nebbia','st_nghost',fiStPose('nebbia','idle'),236,152,-1,1.1,0,a);
  const hx=t<9?90:FSL(90,244,(t-9)/2.5);fiStDraw(c,'nebbia','st_hsil',t>8?fiStPose('nebbia','win'):fiStPose('nebbia','idle'),hx,154,1,1.6);
  if(t>11.5){fiStDraw(c,'nebbia','st_nghost',fiStPose('nebbia','idle'),236,152,-1,1.1,0,0.7)}},
 years(c,t){FSG.lamp=1;FSG.real=0;c.fillStyle='#101010';c.fillRect(0,0,FSW,FSH);const P=[[60,90,'kun'],[160,90,'fum'],[260,90,'walk']];
  P.forEach(([x,y,mv],i)=>{if(t<i*3)return;c.save();c.beginPath();c.arc(x,y,46,0,7);c.clip();c.fillStyle='#fff';c.fillRect(x-50,y-50,100,100);c.fillStyle='#101010';c.fillRect(x-50,y+28,100,20);
   const mf=mv==='walk'?t*20:((t-i*3)*16)%26;const ghost=mv==='fum'&&((t*2)|0)%2;fiStDraw(c,'nebbia',ghost?'st_nghost':'st_nsil',fiStPose('nebbia',mv,mf),x-(mv==='walk'?20-((t*8)%40):0),y+28,1,1.2);c.restore();
   c.strokeStyle='#101010';c.lineWidth=3;c.beginPath();c.arc(x,y,46,0,7);c.stroke()});
  if(t>12){for(let k=0;k<12;k++){const x=(FSN(k)*FSW+t*30)%FSW,y=20+FSN(k+4)*140-((t*20+k*13)%60);c.fillStyle='#e0e0e0';c.fillRect(x,y,4,2)}}},
 old(c,t){FSG.lamp=Math.max(0.45,1-t/16);FSG.real=0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);c.fillRect(150,128,90,6);c.fillRect(156,134,4,16);c.fillRect(232,134,4,16);
  fiStDraw(c,'nebbia','st_hsil',fiPO('nebbia',{hy:12,tl:26,hd:16,fx:8,bx:-6,ax:14,ay:16,cx:10,cy:14}),130,152,1,1.6);fiStLamp(c,220,116,1);c.fillStyle='#d8d8d8';c.fillRect(168,122,24,6)},
 win(c,t){FSG.lamp=1;FSG.real=0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);
  if(t<7){const op=['zara','ancora','ruggine'][Math.floor(t/2.4)%3];fiStPal('st_sil_'+op,op,Object.fromEntries(Object.keys(FIPAL[op]).map(k=>[k,'#101010'])));const u=(t%2.4)/2.4;fiStDraw(c,'nebbia','st_nghost',fiStPose('nebbia',['kun','pug','fum'][Math.floor(t/2.4)%3],u*20),130,152,1,1.5);fiStDraw(c,op,'st_sil_'+op,u>0.5?fiStPose(op,'hurt'):fiStPose(op,'idle'),200,152,-1,1.5)}
  else{const b=Math.min(1,(t-7)/1);c.fillStyle='#101010';c.fillRect(226,96,18,56);c.beginPath();c.arc(235,90,7,0,7);c.fill();c.fillRect(224,80,22,3);c.fillRect(228,64,14,17);c.save();c.translate(235,96);c.rotate(-0.5*b);c.fillRect(-20,0,20,4);c.restore();fiStDraw(c,'nebbia','st_nghost',fiStPose('nebbia','idle'),110,152,1,1.5);
   const sh=t>8&&t<10.5?Math.sin(t*60)*2:0;c.save();c.translate(160+sh,40);c.beginPath();c.moveTo(-26,40);c.lineTo(-20,0);c.quadraticCurveTo(0,-16,20,0);c.lineTo(26,40);c.fill();c.restore()}},
 solid(c,t){FSG.lamp=0.85;FSG.real=t>3?1:0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);for(let k=0;k<60;k++){const x=(FSN(k)*FSW+t*20)%FSW,y=(FSN(k+3)*FSH+t*220*(0.8+FSN(k)))%FSH;c.fillRect(x,y,1,6)}
  const s=t<3?'st_nghost':'nebbia';const pz=t>7?fiPO('nebbia',{ax:12,ay:34,cx:8,cy:32,hd:20,w:0,wp:0}):fiStPose('nebbia','idle');fiStDraw(c,'nebbia',s,Object.assign({},pz,{wp:0}),160,152,1,2.2)},
 grave(c,t){FSG.lamp=0.8;FSG.real=1;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);for(let k=0;k<50;k++){const x=(FSN(k)*FSW+t*20)%FSW,y=(FSN(k+3)*FSH+t*220*(0.8+FSN(k)))%FSH;c.fillRect(x,y,1,6)}
  c.fillStyle=t>7?'#c88a3a':'#101010';c.beginPath();c.moveTo(196,150);c.lineTo(196,100);c.quadraticCurveTo(214,84,232,100);c.lineTo(232,150);c.fill();
  const x=t<5?FSL(60,170,t/5):170;fiStDraw(c,'nebbia','nebbia',Object.assign({},t<5?fiStPose('nebbia','walk',t*24):fiPO('nebbia',{hy:10,tl:30,fx:10,fy:0,bx:-8,by:0,ax:22,ay:24,cx:18,cy:22,hd:10}),{wp:0}),x,152,1,1.7)},
 fade(c,t){const u=Math.min(1,t/6);FSG.lamp=Math.max(0.15,0.8-u*0.65);FSG.real=t<2?1:0;c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#101010';c.fillRect(0,150,FSW,30);c.beginPath();c.moveTo(196,150);c.lineTo(196,100);c.quadraticCurveTo(214,84,232,100);c.lineTo(232,150);c.fill();
  if(t<6){fiStDraw(c,'nebbia',t<2?'nebbia':'st_nghost',Object.assign({},fiPO('nebbia',{hy:10,tl:30,fx:10,fy:0,bx:-8,by:0,ax:22,ay:24,cx:18,cy:22,hd:10}),{wp:0}),170,152,1,1.7,0,1-Math.max(0,(t-2)/4))}
  fiStFog(c,t,6,Math.min(0.6,u),6);if(t>6)fiStHat(c,186,150,1.6,0.15);if(t>9){const a=Math.min(1,(t-9)/2);c.fillStyle='rgba(0,0,0,'+a+')';c.fillRect(0,0,FSW,FSH)}}
 }};
