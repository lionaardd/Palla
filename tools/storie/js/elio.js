// ---- ELIO: «Una stella» — videogioco a 8 bit ----
function fiStBike(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);c.strokeStyle='#202020';c.lineWidth=2;for(const wx of[-14,14]){c.beginPath();c.arc(wx,-6,7,0,7);c.stroke();c.fillStyle='#808080';c.fillRect(wx-1+Math.cos(t*20)*4,-7+Math.sin(t*20)*4,2,2)}
 c.beginPath();c.moveTo(-14,-6);c.lineTo(-2,-6);c.lineTo(8,-18);c.lineTo(14,-6);c.moveTo(-2,-6);c.lineTo(-6,-18);c.moveTo(8,-18);c.lineTo(10,-24);c.stroke();c.fillStyle='#e0e0e0';c.fillRect(-20,-30,14,12);c.fillStyle='#404040';c.fillRect(-18,-28,10,2);c.restore()}
function fiStCity(c,ox,t,rain){c.fillStyle='#d8d8d8';c.fillRect(0,0,FSW,FSH);for(let L=0;L<2;L++){const sp=L?0.6:0.25,col=L?'#505050':'#a0a0a0';let k=Math.floor(ox*sp/34);let x=-((ox*sp)%34);while(x<FSW){const h=40+FSN(k*7+L*99)*60;c.fillStyle=col;c.fillRect(x,130-h-(L?0:20),32,h+40);c.fillStyle=L?'#d8d8d8':'#f0f0f0';for(let wy=0;wy<h-10;wy+=10)for(let wx=4;wx<28;wx+=8)if(FSN(k*31+wx+wy)<0.5)c.fillRect(x+wx,130-h-(L?0:20)+6+wy,4,5);x+=34;k++}}
 c.fillStyle='#303030';c.fillRect(0,140,FSW,40);c.fillStyle='#909090';for(let k=0;k<10;k++)c.fillRect(((k*40-ox)%400+400)%400-40,158,20,3);if(rain){c.fillStyle='#606060';for(let k=0;k<70;k++){const x=(FSN(k)*FSW-t*60*(1+FSN(k+3)))%FSW,yy=(FSN(k+7)*FSH+t*240)%FSH;c.fillRect((x+FSW)%FSW,yy,1,5)}}}
FSR.elio={t:'Una stella',st:'gb',
 pre(){fiStPal('st_gian','ancora',{co:'#9a6a8a',cod:'#6a4a5a',col:'#c08aa8',sk:'#e8c0a0'});fiStPal('st_ban2','dalia',{co:'#9a6a8a',cod:'#6a4a5a',col:'#c08aa8',hr:'#202020',sk:'#c8a080'})},
 sc:{
 title(c,t){c.fillStyle='#e8e8e8';c.fillRect(0,0,FSW,FSH);c.fillStyle='#303030';c.fillRect(0,0,FSW,8);c.fillRect(0,FSH-8,FSW,8);fiTxt(c,'ELIO',160-fiTW('ELIO',8)/2,18,'#202020',8);fiTxt(c,'UNA STELLA',160-fiTW('UNA STELLA',2)/2,66,'#505050',2);
  fiStDraw(c,'elio','elio',fiStPose('elio','idle'),160,150+Math.round(Math.sin(t*4)),1,1.4);if(t<6.5){if((t*2|0)%2)fiTxt(c,'PRESS START',160-fiTW('PRESS START',1)/2,160,'#202020',1)}else fiTxt(c,'START!',160-fiTW('START!',2)/2,156,'#000',2)},
 ride(c,t){fiStCity(c,t*90,t,1);fiStBike(c,150,154,1.6,t);fiStDraw(c,'elio','elio',fiPO('elio',{hy:13,tl:24,fx:10,fy:4,bx:-4,by:6,ax:16,ay:22,cx:14,cy:20}),148,140,1,1.3);
  c.fillStyle='#fff';c.fillRect(0,0,FSW,16);fiTxt(c,'CORSO FRANCIA 21:14',6,4,'#000',1);const rem=Math.max(0,240-t*16);fiTxt(c,String((rem/60)|0).padStart(2,'0')+':'+String((rem%60)|0).padStart(2,'0'),240,4,'#000',1);c.fillStyle='#000';c.fillRect(286,4,24,9);c.fillStyle='#fff';c.fillRect(288,6,20,5);c.fillStyle='#000';c.fillRect(288,6,2,5);fiTxt(c,'2%',292,16,'#000',1)},
 bolt(c,t){fiStCity(c,40,t,1);fiStBike(c,150,154,1.6,0);const lit=t>0.5&&t<2.2;
  if(t>0.5&&t<0.9){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#000';let x=170,y=0;c.beginPath();c.moveTo(x,y);while(y<120){x+=(FSN(y)-0.5)*30;y+=14;c.lineTo(x,y)}c.lineWidth=4;c.strokeStyle='#000';c.stroke();return}
  fiStDraw(c,'elio','elio',lit?fiStPose('elio','hurt'):fiStPose('elio','win'),150,140,1,1.4);if(lit&&(t*16|0)%2){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH)}
  if(t>2.2){c.strokeStyle='#202020';c.lineWidth=1;for(let k=0;k<8;k++){const a=k/8*Math.PI*2+t;c.beginPath();c.moveTo(150+Math.cos(a)*18,110+Math.sin(a)*18);c.lineTo(150+Math.cos(a)*30,110+Math.sin(a)*30);c.stroke()}fiStBox(c,'LIVELLO SU!\nCORRENTE',124,0,2)}},
 powers(c,t){const ph=Math.min(3,Math.floor(t/4.5)),u=(t%4.5)/4.5;c.fillStyle='#e0e0e0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#909090';c.fillRect(0,150,FSW,30);
  const obj=[['PRESA',(x,y)=>{c.fillStyle='#fff';c.fillRect(x-14,y-20,28,28);c.strokeStyle='#000';c.strokeRect(x-14,y-20,28,28);c.fillStyle='#000';c.fillRect(x-6,y-10,3,6);c.fillRect(x+3,y-10,3,6)}],
   ['TOSTAPANE',(x,y)=>{c.fillStyle='#b0b0b0';c.fillRect(x-24,y-24,48,30);c.fillStyle='#000';c.fillRect(x-16,y-26,10,4);c.fillRect(x+6,y-26,10,4)}],
   ['LAMPIONE',(x,y)=>{c.fillStyle='#404040';c.fillRect(x-2,y-100,4,104);c.fillRect(x-14,y-104,28,6);c.fillStyle='#fff';c.fillRect(x-10,y-98,20,4)}],
   ['SEMAFORO',(x,y)=>{c.fillStyle='#303030';c.fillRect(x-2,y-80,4,84);c.fillRect(x-8,y-110,16,34);for(let k=0;k<3;k++){c.fillStyle=k===((t*3|0)%3)?'#fff':'#707070';c.beginPath();c.arc(x,y-102+k*10,3.5,0,7);c.fill()}}]][ph];
  const ox=220;obj[1](ox,150);fiTxt(c,obj[0],ox-fiTW(obj[0],1)/2,160,'#000',1);
  if(u<0.35){fiStDraw(c,'elio','elio',fiStPose('elio','idle'),90,150,1,1.3,0,1-u*2.5)}if(u>0.3&&u<0.5){c.strokeStyle='#000';c.lineWidth=2;c.beginPath();let x=90,y=110;c.moveTo(x,y);while(x<ox){x+=12;y=110+(FSN(x+ph*9)-0.5)*20;c.lineTo(x,y)}c.stroke()}
  if(u>0.45){const pz=ph===1?150-Math.sin(Math.min(1,(u-0.45)*3)*Math.PI)*40:150;fiStDraw(c,'elio','elio',fiStPose('elio','win'),ox+(ph===2||ph===3?0:0),ph>=2?pz-(ph===2?100:110)+150-150:pz,1,1.3)}
  fiTxt(c,'+37 SEC',10,10,(t*4|0)%2?'#000':'#606060',2)},
 door(c,t,d,X){c.fillStyle='#d0d0d0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#606060';c.fillRect(170,30,80,124);const op=t>1.4;c.fillStyle=op?'#202020':'#a0a0a0';c.fillRect(176,36,68,118);if(!op){c.fillStyle='#000';c.fillRect(232,92,6,4)}
  c.fillStyle='#fff';c.fillRect(190,16,40,10);fiTxt(c,'GIANFRANCO',192,18,'#000',1);c.fillStyle='#909090';c.fillRect(0,154,FSW,26);
  fiStDraw(c,'elio','elio',fiStPose('elio','idle'),110,156,1,1.4);c.fillStyle='#fff';c.fillRect(t<4.5?128:150,112,18,4);
  if(op){fiStDraw(c,'ancora','st_gian',Object.assign({},fiStPose('ancora','idle'),{wp:0}),208,156,-1,1.4);c.fillStyle='#fff';c.fillRect(186,150,10,4);c.fillRect(204,150,10,4)}
  if(t>6.2&&t<8.6){fiStBox(c,'',124,0,2);fiStStars(c,34,140,1,7);fiTxt(c,'FREDDA.',150,134,'#000',2)}if(t>8.6){c.fillStyle='rgba(0,0,0,0.75)';c.fillRect(0,0,FSW,FSH);fiTxt(c,'GAME OVER',160-fiTW('GAME OVER',4)/2,70,'#fff',4)}},
 bosses(c,t){c.fillStyle='#e0e0e0';c.fillRect(0,0,FSW,FSH);fiTxt(c,'BOSS SCONFITTI',20,12,'#000',2);const L=['BLACKOUT','ASCENSORE','GATTO NONNA','SCALE MOBILI'];
  L.forEach((s,i)=>{if(t<1.5+i*4)return;const y=38+i*28;c.fillStyle='#fff';c.fillRect(12,y-4,296,24);fiTxt(c,s,18,y+2,'#000',2);fiStStars(c,216,y+8,1,6)});
  fiStDraw(c,'elio','elio',fiStPose('elio','hurt'),288,176,-1,0.9)},
 huss(c,t){c.fillStyle='#e0e0e0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#808080';c.fillRect(0,140,FSW,40);const ops=['zara','rocca','dalia','ruggine','bronco'];const i=Math.min(4,Math.floor(t/2.6)),u=(t%2.6)/2.6;const op=ops[i];
  c.fillStyle='#000';c.fillRect(10,8,120,8);c.fillRect(190,8,120,8);c.fillStyle='#fff';c.fillRect(12,10,116,4);c.fillRect(192,10,116*(1-u),4);fiTxt(c,'ELIO',12,20,'#000',1);fiTxt(c,FICH[op].n.toUpperCase(),190,20,'#000',1);
  fiStDraw(c,'elio','elio',fiStPose('elio',['cal','bas','sco','glo'][i%4],u*22),130,142,1,1.5);fiStDraw(c,op,op,u>0.5?fiStPose(op,'hurt'):fiStPose(op,'idle'),200+(u>0.5?u*30:0),142,-1,1.5);if(u>0.45&&u<0.55){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH)}},
 reveal(c,t,d,X){c.fillStyle='#303030';c.fillRect(0,0,FSW,FSH);c.fillStyle='#909090';c.beginPath();c.moveTo(190,0);c.lineTo(160,150);c.lineTo(260,150);c.lineTo(230,0);c.fill();c.fillStyle='#606060';c.fillRect(0,150,FSW,30);
  fiStDraw(c,'dalia','st_ban2',Object.assign({},fiStPose('dalia','idle'),{wp:0}),212,152,-1,1.6);c.fillStyle='#101010';c.fillRect(200,95,22,3);c.fillRect(204,80,14,16);c.fillStyle='#fff';c.fillRect(196,148,10,4);c.fillRect(214,148,10,4);
  fiStDraw(c,'elio','elio',X.spk==='elio'?fiStPose('elio','hurt'):fiStPose('elio','idle'),90,152,1,1.6);if(t>9)fiStBox(c,'GIANFRANCO?!',130,0,2)},
 review(c,t){c.fillStyle='#a0a0a0';c.fillRect(0,0,FSW,FSH);c.fillStyle='#202020';c.fillRect(100,10,120,165);c.fillStyle='#e8e8e8';c.fillRect(106,22,108,140);fiTxt(c,'MAMMA',160-fiTW('MAMMA',2)/2,28,'#000',2);fiTxt(c,'NUOVO',160-fiTW('NUOVO',2)/2,50,'#000',2);fiTxt(c,'VOTO',160-fiTW('VOTO',2)/2,66,'#000',2);
  const n=t<2.5?0:Math.min(4,1+Math.floor((t-2.5)/0.5));fiStStars(c,121,96,n,8);if(t>4.5){fiTxt(c,'VELOCE.',160-fiTW('VELOCE.',2)/2,118,'#000',2);fiTxt(c,'ELETTRICO.',160-fiTW('ELETTRICO.',2)/2,136,'#000',2)}},
 cont(c,t){c.fillStyle=t<0.6?'#a0a0a0':'#202020';c.fillRect(0,0,FSW,FSH);if(t<0.6)return;fiTxt(c,'CONTINUE?',160-fiTW('CONTINUE?',4)/2,50,'#e0e0e0',4);const n=Math.max(0,Math.min(9,9-Math.floor((t-2.6))));fiTxt(c,String(n),160-fiTW(String(n),6)/2,96,'#e0e0e0',6)}
 }};
