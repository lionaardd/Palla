// ---- SERA: «Il colpo che non dai» — inchiostro, bianco/nero/rosso ----
FSR.sera={t:'Il colpo che non dai',st:'ink',
 pre(){fiStPal('st_ilario','sera',{hr:'#f2f2f2',hrl:'#ffffff',co:'#6a6a6a',cod:'#3a3a3a',col:'#9a9a9a',sc:'#202020',scd:'#101010',pa:'#2a2a2a'});
  fiStPal('st_mask','nebbia',{co:'#101010',cod:'#050505',col:'#202020',sc:'#101010',scd:'#000',sk:'#202020',skd:'#101010'});
  fiStPal('st_shadow','sera',{sk:'#0a0a0a',skd:'#050505',hr:'#0a0a0a',hrl:'#151515',co:'#0a0a0a',cod:'#050505',col:'#151515',pa:'#0a0a0a',pad:'#050505',bo:'#0a0a0a',bod:'#050505',sc:'#e01020',scd:'#b00010',bl:'#1a1a1a',bld:'#0a0a0a',gd:'#1a1a1a',ey:'#ff2030',wh:'#ff2030'});
  fiStPal('st_seraK','sera',{co:'#9a9a9a',col:'#cfcfcf',cod:'#5a5a5a',bl:'#c8a060',bld:'#8a6a3a'})},
 sc:{
 // una goccia d'inchiostro cade e diventa la notte sui tetti
 drop(c,t,d){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);
  if(t<1.0){const y=FSL(-6,90,(t-0.4)/0.6);c.fillStyle='#000';c.beginPath();c.ellipse(160,y,3,4.5,0,0,7);c.fill();return}
  const k=Math.min(1,(t-1.0)/2.6);const R=8+k*k*260;c.fillStyle='#000';c.beginPath();for(let a=0;a<=64;a++){const an=a/64*Math.PI*2;const rr=R*(1+0.18*FSN(a*3+((t*2)|0)*0)+0.08*Math.sin(an*7));a?c.lineTo(160+Math.cos(an)*rr,90+Math.sin(an)*rr*0.8):c.moveTo(160+Math.cos(an)*rr,90+Math.sin(an)*rr*0.8)}c.fill();
  for(let s=0;s<9;s++){const an=FSN(s)*7,dd=R*1.1+FSN(s+9)*30;c.beginPath();c.arc(160+Math.cos(an)*dd,90+Math.sin(an)*dd*0.8,1+FSN(s+4)*3,0,7);c.fill()}
  if(t>3.2){const u=Math.min(1,(t-3.2)/2.5);c.save();c.globalAlpha=u;const g=c.createLinearGradient(0,0,0,FSH);g.addColorStop(0,'#000');g.addColorStop(1,'#9a9a9a');c.fillStyle=g;c.fillRect(0,0,FSW,FSH);
   c.fillStyle='#fff';c.beginPath();c.arc(250,42,24,0,7);c.fill();c.fillStyle='#000';c.beginPath();c.arc(243,37,22,0,7);c.fill();c.restore();
   const by=FSH+40-u*70;fiStRoofs(c,40+t*2,by,'#000',3,1);fiStSnow(c,t,80,'#fff',12,6);
   if(t>4.6){const a=Math.min(1,(t-4.6)/1.2);fiStDraw(c,'sera','sera',fiStPose('sera','idle'),96,by-38,1,1.5,0,a)}}},
 // la palestra nel sottotetto: Sera bambina e il maestro Ilario
 dojo(c,t,d,X){c.fillStyle='#e8e8e8';c.fillRect(0,0,FSW,FSH);const pan=t*1.2;
  c.fillStyle='#000';for(let i=0;i<6;i++){const x=i*70-pan%70;c.fillRect(x,0,6,FSH)}c.fillRect(0,18,FSW,5);c.beginPath();c.moveTo(0,0);c.lineTo(160-pan*0.3,-20);c.lineTo(FSW,0);c.fill();
  c.fillStyle='#000';c.fillRect(30-pan*0.5,36,66,56);c.save();c.beginPath();c.rect(33-pan*0.5,39,60,50);c.clip();c.fillStyle='#8a8a8a';c.fillRect(0,0,FSW,FSH);fiStRoofs(c,40,92,'#000',5,0);fiStSnow(c,t,40,'#fff',8,3);c.restore();
  c.fillStyle='#777';c.fillRect(0,150,FSW,30);c.fillStyle='#000';for(let i=0;i<12;i++)c.fillRect(i*32-pan%32,150,1,30);
  const cyc=t%2.2,kid=cyc<1.1?fiStPose('sera','tag',cyc*14):fiStPose('sera','idle');const par=cyc>0.55&&cyc<1.4;
  fiStDraw(c,'sera','sera',kid,118-pan*0.2,156,1,1.0);
  const il=X.spk==='ilario'?fiStPose('sera','win'):par?fiStPose('sera','guard'):fiStPose('sera','idle');fiStDraw(c,'sera','st_ilario',il,200-pan*0.2,158,-1,1.6);
  if(par&&cyc<0.75){c.fillStyle='#fff';for(let k=0;k<6;k++){const a=k*1.05;fiStBrush(c,[[160-pan*0.2,110],[160-pan*0.2+Math.cos(a)*16,110+Math.sin(a)*16]],2,'#000',k)}}
  if(X.spk==='ilario'){c.fillStyle='#000';for(let k=0;k<3;k++)fiStBrush(c,[[222-pan*0.2+k*6,74-k*4],[232-pan*0.2+k*7,64-k*6]],2,'#000',k+5)}},
 // tre vignette: gli anni di allenamento
 train(c,t){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);const P=[[0,0,120,180,0.0,0.6,'sto'],[110,0,110,180,3.5,0.85,'mon'],[210,0,110,180,7.5,1.0,'spz']];
  P.forEach(([x,y,w,h,t0,sc,mv],i)=>{if(t<t0)return;const u=Math.min(1,(t-t0)/0.5);c.save();c.beginPath();c.moveTo(x+12,y);c.lineTo(x+w+12,y);c.lineTo(x+w-12,h);c.lineTo(x-12,h);c.closePath();c.clip();
   c.fillStyle=i===1?'#999':'#ddd';c.fillRect(x-20,0,w+40,h);c.fillStyle='#000';for(let k=0;k<14;k++){const yy=FSN(k+i*20)*h;c.fillRect(x-20,yy,w+40,1)}
   const mf=((t-t0)*16)%30;fiStDraw(c,'sera',i===2?'sera':'st_seraK',fiStPose('sera',mv,mf),x+w/2+(1-u)*30,150,1,sc*1.25);c.restore();
   c.strokeStyle='#000';c.lineWidth=4;c.beginPath();c.moveTo(x+12,y);c.lineTo(x+w+12,y);c.lineTo(x+w-12,h);c.lineTo(x-12,h);c.closePath();c.stroke()});
  if(t>11.2){c.fillStyle='rgba(0,0,0,'+Math.min(1,(t-11.2)/2)+')';c.fillRect(0,0,FSW,FSH)}},
 // la notte della neve: due sagome sulla luna
 night(c,t,d){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);const z=1+t*0.01;
  c.fillStyle='#fff';c.beginPath();c.arc(162,92,70*z,0,7);c.fill();c.fillStyle='#d8d8d8';for(let k=0;k<8;k++){c.beginPath();c.arc(120+FSN(k)*80,40+FSN(k+4)*80,3+FSN(k+8)*7,0,7);c.fill()}
  fiStRoofs(c,60,150,'#000',11,1);c.fillStyle='#000';c.fillRect(0,140,FSW,40);fiStSnow(c,t,90,'#fff',18,14);
  if(t<14.5){const f=t>9.3?Math.floor((t-9.3)*1.8)%2:0;const a=t>9.3?fiStPose('sera',['con','aff','tag'][Math.floor(t*1.8)%3],((t*20)%14)):fiStPose('sera','guard');
   fiStDraw(c,'sera','st_shadow',a,128-(f?5:0),148,1,2.0);fiStDraw(c,'nebbia','st_mask',t>9.3?fiStPose('nebbia','pug',((t*18)%10)):fiStPose('nebbia','idle'),196+(f?5:0),148,-1,2.0);
   if(t>9.3&&((t*1.8)%1)<0.2){c.fillStyle='#fff';fiStBrush(c,[[140,84],[166,70],[196,80]],3,'#fff',(t*9)|0)}}
  else{const u=t-14.5;c.fillStyle='#000';fiStRoofs(c,u*120,165,'#000',2,0);fiStDraw(c,'sera','st_shadow',fiStPose('sera','walk',u*30),120,166,1,1.6)}},
 // Ilario a terra, il rosso sulla neve
 fall(c,t){if(t>5.4&&t<6.4){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);return}
  if(t>=6.4){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);const y=((t-6.4)*12)%FSH;c.fillStyle='#000';c.fillRect(158,y,2,2);return}
  c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#000';c.fillRect(0,0,FSW,40);fiStSnow(c,t,40,'#000',10,4);
  const r=Math.min(42,4+t*9);c.fillStyle='#d01020';c.beginPath();for(let a=0;a<=40;a++){const an=a/40*Math.PI*2,rr=r*(0.8+0.3*FSN(a*7));a?c.lineTo(160+Math.cos(an)*rr*1.6,140+Math.sin(an)*rr*0.35):c.moveTo(160+Math.cos(an)*rr*1.6,140+Math.sin(an)*rr*0.35)}c.fill();
  fiStDraw(c,'sera','st_ilario',fiStPose('sera','lie'),150,146,1,2.2)},
 // dieci anni di Scalate
 climb(c,t){const ops=['bronco','elio','zara','dalia','rocca','ancora','ruggine','vespro','nebbia'];const i=Math.min(ops.length-1,Math.floor(t/1.45));const u=(t%1.45)/1.45;
  c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);c.fillStyle='#000';for(let k=0;k<40;k++){const y=FSN(k+i*40)*FSH;const w=FSN(k*3)*180+40;c.fillRect(FSW-((u*900+FSN(k)*400)%(FSW+w)),y,w,1)}
  if(t<13.2){const op=ops[i];fiStDraw(c,'sera','sera',fiStPose('sera',['sto','spz','aff','mon'][i%4],u*26),120,160,1,1.6);fiStDraw(c,op,op,u>0.35?fiStPose(op,'hurt'):fiStPose(op,'idle'),205+u*30,160-(u>0.35?(u-0.35)*40:0),-1,1.6,u>0.35?0.4*(u-0.35):0);
   if(u>0.3&&u<0.45){c.fillStyle='#d01020';fiStBrush(c,[[140,90],[190,70],[230,100]],6,'#d01020',i)}}
  else{const v=Math.min(1,(t-13.2)/1);c.fillStyle='#000';for(let k=0;k<60;k++){const x=FSN(k)*FSW,h=30+FSN(k+5)*25;c.beginPath();c.arc(x,FSH-h*v+8,9,0,7);c.fill();c.fillRect(x-10,FSH-h*v+12,20,60)}
   fiStDraw(c,'sera','sera',fiStPose('sera','win'),160,140,1,1.6);fiTxt(c,'HUSS',160-fiTW('HUSS',6)/2,18,'#000',6)}},
 // il Banditore e la Campana
 bandit(c,t,d,X){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);const sp=Math.min(1,t/2.5);
  c.fillStyle='rgba(255,255,255,'+sp+')';c.beginPath();c.moveTo(196,0);c.lineTo(160,150);c.lineTo(260,150);c.lineTo(224,0);c.fill();c.beginPath();c.ellipse(210,150,52,8,0,0,7);c.fill();
  c.fillStyle='#d01020';c.beginPath();c.moveTo(150,28);c.quadraticCurveTo(150,8,170,8);c.quadraticCurveTo(190,8,190,28);c.lineTo(198,60);c.lineTo(142,60);c.closePath();c.fill();c.fillStyle='#000';c.fillRect(168,0,4,9);c.fillRect(140,58,60,4);
  c.fillStyle='#6a6a6a';c.fillRect(0,156,FSW,30);
  const bx=FSL(250,212,(t-1)/2);c.fillStyle='#000';c.fillRect(bx-9,82,18,68);c.beginPath();c.moveTo(bx-14,150);c.lineTo(bx-9,95);c.lineTo(bx+9,95);c.lineTo(bx+14,150);c.fill();c.beginPath();c.arc(bx,76,8,0,7);c.fill();c.fillRect(bx-13,66,26,3);c.fillRect(bx-8,48,16,19);
  c.fillStyle='#fff';c.fillRect(bx-4,76,3,1);c.fillStyle='#555';c.save();c.translate(bx-8,92);c.rotate(-0.3+(X.spk==='banditore'?0.15:0));c.beginPath();c.moveTo(0,0);c.lineTo(-18,-6);c.lineTo(-18,8);c.closePath();c.fill();c.restore();
  if(X.spk==='banditore'){c.strokeStyle='#fff';c.lineWidth=1;for(let k=0;k<3;k++){const r=8+((t*20+k*8)%24);c.beginPath();c.arc(bx-28,88,r,2.4,3.9);c.stroke()}}
  fiStDraw(c,'sera','sera',X.spk==='sera'||t>9?fiStPose('sera','guard'):fiStPose('sera','idle'),70,178,1,2.4)},
 // dal buio: l'Ombra ride prima di parare
 ombra(c,t,d,X){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);const beats=[0.5,1.6,2.7];let fl=0,step=0;for(const b of beats)if(t>=b){step++;if(t<b+0.25)fl=1}
  if(step===0)return;const sc=[0,1.3,2.0,3.2][step];const x=[0,240,215,196][step];
  if(fl){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH)}
  const pose=t>4?fiStPose('sera','guard'):fiStPose('sera','idle');if(!fl&&step===3){c.fillStyle='#3a3a3a';c.beginPath();c.ellipse(x-10,FSH-50,70,110,0,0,7);c.fill()}fiStDraw(c,'sera','st_shadow',pose,x,FSH+(step===3?70:12),-1,sc);
  if(t>4&&t<6.2){c.fillStyle='#fff';for(let k=0;k<4;k++)fiStBrush(c,[[150+k*8,40-k*6],[160+k*10,30-k*8]],2,'#fff',k)}
  if(t>7){fiStDraw(c,'sera','sera',fiStPose('sera','hurt'),60,FSH+20,1,1.6,0,Math.min(1,(t-7)/0.8))}},
 // il duello: le pennellate coprono tutta la pagina
 duel(c,t,d){c.fillStyle='#fff';c.fillRect(0,0,FSW,FSH);const n=Math.floor(t*4.2);
  for(let k=0;k<n;k++){const a=FSN(k*11)*Math.PI*2;const cx=FSN(k*7)*FSW,cy=FSN(k*13)*FSH;const L=60+FSN(k*3)*160;const w=6+k*0.55;fiStBrush(c,[[cx-Math.cos(a)*L/2,cy-Math.sin(a)*L/2],[cx,cy+FSN(k)*10-5],[cx+Math.cos(a)*L/2,cy+Math.sin(a)*L/2]],w,k%9===4?'#d01020':'#000',k)}
  const cyc=(t*1.6)%1,sw=Math.floor(t*1.6)%2;const ka=['sto','aff','mon','spz','con'][Math.floor(t*1.6)%5];
  if(t<15.5){fiStDraw(c,'sera','sera',sw?fiStPose('sera',ka,cyc*20):fiStPose('sera','guard'),130-cyc*8,160,1,1.5);fiStDraw(c,'sera','st_shadow',sw?fiStPose('sera','guard'):fiStPose('sera',ka,cyc*20),200+cyc*8,160,-1,1.5)}
  if(t>15.5){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH)}},
 black(c,t){c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);if(t>2.5&&t<7){c.fillStyle='#fff';c.fillRect(159,89,2,2)}},
 // Sera abbassa la spada; una goccia rossa sulla neve
 end(c,t){c.fillStyle='#000';c.fillRect(0,0,FSW,110);c.fillStyle='#fff';c.fillRect(0,110,FSW,70);fiStSnow(c,t,60,'#fff',10,4);
  const low=Math.min(1,t/3);const pz=fiPO('sera',{ax:FSL(8,7,low),ay:FSL(25,16,low),w:FSL(96,-70,low),cx:FSL(4,-4,low),cy:FSL(22,18,low),tl:FSL(-6,4,low)});
  fiStDraw(c,'sera','sera',pz,120,150,1,1.6);fiStDraw(c,'sera','st_shadow',fiStPose('sera','guard'),210,150,-1,1.6);
  if(t>3.6&&t<4.5){const y=FSL(96,150,(t-3.6)/0.9);c.fillStyle='#d01020';c.beginPath();c.ellipse(132,y,1.5,2.5,0,0,7);c.fill()}
  if(t>=4.5){const r=Math.min(6,(t-4.5)*12);c.fillStyle='#d01020';c.beginPath();c.ellipse(132,152,r*1.6,r*0.4,0,0,7);c.fill()}
  if(t>6){const u=Math.min(1,(t-6)/1.2);c.fillStyle='rgba(0,0,0,'+u+')';c.fillRect(0,0,FSW,FSH);if(t>7.2){fiTxt(c,'SERA',160-fiTW('SERA',7)/2,64,'#fff',7);if(t>8.2)fiTxt(c,'IL COLPO CHE NON DAI',160-fiTW('IL COLPO CHE NON DAI',1)/2,112,'#d01020',1)}}}
 }};
