// ===== STORIE: cinematiche dei lottatori (si sbloccano finendo la Scalata) =====
const FSR={};   // per storia: {t:'titolo',st:'stile',pre(X),sc:{id:(c,t,d,X)=>{}}}
const FSW=320,FSH=180;
const FSN=(n)=>{const x=Math.sin(n*12.9898+78.233)*43758.5453;return x-Math.floor(x)};
const FSL=(a,b,t)=>a+(b-a)*Math.max(0,Math.min(1,t));
function fiStPal(name,base,o){if(!FIPAL[name]){FIPAL[name]=Object.assign({},FIPAL[base],o||{});FIPALQ[name]=Object.entries(FIPAL[name]).filter(([n,v])=>n!=='ol'&&typeof v==='string').map(([n,v])=>fiRGB(v))}return name}
// sprite di un personaggio in una posa (cache del gioco)
function fiStSpr(ch,pal,pose){return fiSprite(ch,pose,{pal:pal||ch,key:fiPoseKey(pose)})}
function fiStPose(ch,key,mf){if(key==='idle'||!key)return fiPO(ch,{});if(key==='walk')return fiWalk(ch,mf,1,mf|0);if(FIGEN[key]){const g=FIGEN[key];return fiPO(ch,g[ch]||(g.hx!==undefined||g.tl!==undefined?g:{}))}return fiAnimAt(ch,key,mf)||fiPO(ch,{})}
// disegna un lottatore: piedi in (x,y), f=1 guarda a destra, s=scala, r=rotazione
function fiStDraw(c,ch,pal,pose,x,y,f,s,r,a){const sp=fiStSpr(ch,pal,pose);if(!sp)return;s=s||1;c.save();if(a!==undefined)c.globalAlpha=a;c.translate(Math.round(x),Math.round(y));if(r)c.rotate(r);c.scale((f||1)*s,s);c.imageSmoothingEnabled=false;c.drawImage(sp,-FIOX,-FIOY);c.restore()}
// pennellata: una linea che si assottiglia, con bordo un po' sfrangiato
function fiStBrush(c,pts,w,col,seed){c.fillStyle=col;const n=pts.length;for(let i=0;i<n-1;i++){const[a,b]=[pts[i],pts[i+1]];const L=Math.hypot(b[0]-a[0],b[1]-a[1]);const st=Math.max(1,L/1.5|0);for(let k=0;k<st;k++){const u=(i+k/st)/(n-1);const ww=w*Math.sin(Math.PI*Math.min(1,u*1.15+0.05))*(0.8+0.4*FSN((seed||0)+i*31+k));const x=a[0]+(b[0]-a[0])*k/st,y=a[1]+(b[1]-a[1])*k/st;c.beginPath();c.arc(x,y,Math.max(0.5,ww/2),0,7);c.fill()}}}
// neve deterministica
function fiStSnow(c,t,n,col,sp,wind){c.fillStyle=col||'#ffffff';for(let k=0;k<n;k++){const v=0.4+FSN(k*3+1)*0.8;const x=((FSN(k)*FSW+t*(wind||8)*v+Math.sin(t*0.8+k)*4)%FSW+FSW)%FSW;const y=((FSN(k*7+2)*FSH+t*(sp||14)*v)%FSH);const r=FSN(k*5)<0.2?2:1;c.fillRect(x|0,y|0,r,r)}}
// sagome di tetti torinesi (con la Mole se capita nell'inquadratura)
function fiStRoofs(c,ox,base,col,seed,mole){c.fillStyle=col;let x=-((ox%40)+40)%40-40;let k=Math.floor(ox/40);while(x<FSW+40){const r=FSN(k*13+(seed||0));const w=26+r*24,h=18+FSN(k*7+(seed||0))*34;c.fillRect(x,base-h,w,FSH);c.beginPath();c.moveTo(x-2,base-h);c.lineTo(x+w/2,base-h-8-r*6);c.lineTo(x+w+2,base-h);c.fill();if(FSN(k*3)<0.5)c.fillRect(x+w*0.7,base-h-12,3,8);if(mole&&k%9===4){const mx=x+w/2;c.fillRect(mx-9,base-h-30,18,30);c.beginPath();c.moveTo(mx-11,base-h-30);c.lineTo(mx,base-h-70);c.lineTo(mx+11,base-h-30);c.fill();c.fillRect(mx-1,base-h-96,2,28)}x+=w;k++}}
// stili: post-produzione sull'immagine a bassa risoluzione
const FSPOST={
 ink(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data;for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;const r=d[o],g=d[o+1],b=d[o+2];const l=0.3*r+0.59*g+0.11*b;const gr=FSN(x*7+y*131)*14;
   if(r>110&&r>g*1.7&&r>b*1.5){d[o]=196;d[o+1]=22+gr|0;d[o+2]=38;continue}
   let ink=l<46?1:l>205?0:((l-46)/159*16<=FIBAY[(y&3)*4+(x&3)]+0.5?1:0);if(ink){d[o]=17+gr*0.3|0;d[o+1]=14;d[o+2]=20}else{d[o]=239-gr|0;d[o+1]=233-gr|0;d[o+2]=220-gr|0}}c.putImageData(im,0,0)}};
// ---------- player ----------
let FSP=null;
function fiStoryOpen(id,done){const S=FSR[id],T=FST[id];if(!S||!T){if(done)done();return}
 window.__fsOn=1;try{musStop();fiFileStop();fiAmbStop()}catch(e){}
 const o=document.createElement('div');o.id='fiStory';o.innerHTML='<canvas></canvas><button class="fi-b" id="fiStSk">Salta</button>';document.body.appendChild(o);
 const cv=o.querySelector('canvas');const L=document.createElement('canvas');L.width=FSW;L.height=FSH;
 const au=new Audio(FIMP.base.replace('huss-music/','')+'huss-storie/'+id+'.mp3');au.preload='auto';
 FSP={id,S,T,au,cv,L,c:L.getContext('2d',{willReadFrequently:true}),t0:performance.now(),done,o,raf:0,ok:0};
 au.play().then(()=>{FSP&&(FSP.ok=1)}).catch(()=>{});
 au.onended=()=>fiStoryClose();
 o.querySelector('#fiStSk').onclick=e=>{e.stopPropagation();fiStoryClose()};
 S.pre&&S.pre();const loop=()=>{if(!FSP)return;FSP.raf=requestAnimationFrame(loop);const t=FSP.ok&&!au.paused?au.currentTime:(performance.now()-FSP.t0)/1000;if(t>T.d+0.4){fiStoryClose();return}fiStoryDraw(FSP,t)};loop()}
function fiStoryClose(){const F=FSP;if(!F)return;FSP=null;window.__fsOn=0;cancelAnimationFrame(F.raf);try{F.au.pause()}catch(e){}F.o.remove();if(F.done)F.done()}
// disegna il fotogramma al tempo t (usato anche per l'anteprima video)
function fiStoryDraw(F,t,W,H){const S=F.S,T=F.T,c=F.c;let sc=T.sc[0];for(const s of T.sc)if(t>=s[1])sc=s;
 const X={t,id:sc[0],spk:null,ln:null};for(const l of T.ln)if(t>=l[0]&&t<=l[1]){X.spk=l[2];X.ln=l}
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);c.imageSmoothingEnabled=false;
 const f=S.sc[sc[0]];if(f)try{f(c,t-sc[1],sc[2]-sc[1],X)}catch(e){console.log('scena',sc[0],e)}
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;const pst=(S.scst&&S.scst[sc[0]])||S.st;if(FSPOST[pst])FSPOST[pst](c,t);if(S.over)S.over(c,t,X);
 const cv=F.cv;const dpr=Math.min(2,window.devicePixelRatio||1);W=W||Math.round(innerWidth*dpr);H=H||Math.round(innerHeight*dpr);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
 const g=cv.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,W,H);const k=Math.min(W/FSW,H/FSH);const dw=FSW*k,dh=FSH*k,dx=(W-dw)/2,dy=(H-dh)/2;g.imageSmoothingEnabled=false;g.drawImage(F.L,dx,dy,dw,dh);
 // sottotitoli in italiano
 let sub=null;for(const s of T.sub)if(t>=s[0]&&t<=s[1])sub=s[2];
 const below=(H-dh)/2>dpr*70;if(below&&!F.cap){g.font=`500 ${Math.round(13*dpr)}px system-ui,sans-serif`;g.textAlign='center';g.fillStyle='rgba(255,255,255,0.45)';g.fillText('Gira il telefono per vederla più grande',W/2,dy-14*dpr)}
 if(sub){const fs=below?Math.round(17*dpr):Math.max(14,Math.round(dh*0.052));g.font=`600 ${fs}px system-ui,-apple-system,Segoe UI,sans-serif`;g.textAlign='center';g.textBaseline='alphabetic';const maxw=below?W*0.9:dw*0.86;const words=sub.split(' ');const lines=[];let cur='';for(const w of words){const tt=cur?cur+' '+w:w;if(g.measureText(tt).width>maxw&&cur){lines.push(cur);cur=w}else cur=tt}lines.push(cur);
  const lh=fs*1.25;let y=below?dy+dh+fs*1.8:dy+dh-fs*0.9-(lines.length-1)*lh;g.lineJoin='round';for(const ln of lines){g.lineWidth=fs*0.28;g.strokeStyle='rgba(0,0,0,0.85)';g.strokeText(ln,W/2,y);g.fillStyle='#fff8e8';g.fillText(ln,W/2,y);y+=lh}}}
// anteprima: un fotogramma come immagine (per i test e il video di prova)
function fiStoryFrame(id,t,W,H){if(!FSP||FSP.id!==id){const L=document.createElement('canvas');L.width=FSW;L.height=FSH;FSP={id,S:FSR[id],T:FST[id],cv:document.createElement('canvas'),L,c:L.getContext('2d',{willReadFrequently:true}),cap:1};FSR[id].pre&&FSR[id].pre()}fiStoryDraw(FSP,t,W,H);return FSP.cv.toDataURL('image/jpeg',0.9)}
// ---------- galleria delle storie ----------
function fiStoUnl(ch){return ch==='huss'||!!(FIDATA.sto&&FIDATA.sto[ch])}
function fiStoScr(){fiMus('fiMenu');for(const k in FSR)if(FSR[k].pre)FSR[k].pre();const L0=FSR.huss?`<button class="fi-rung won fi-sto0" data-sto="huss"><canvas data-fic="sera" data-pal="st_shadow"></canvas><div><b>HUSS: ${FSR.huss.t}</b><small>Da qui comincia tutto · 5 minuti</small></div><i>▶</i></button>`:'';const L=L0+FIROS.map(ch=>{const ok=fiStoUnl(ch),has=!!FSR[ch];return`<button class="fi-rung ${ok&&has?'won':''}" data-sto="${ch}" ${ok&&has?'':'disabled'}><canvas data-fic="${ch}" data-pal="${fiLookKey(ch,fiMyLook(ch))}"></canvas><div><b>${FICH[ch].n}${has?': '+FSR[ch].t:''}</b><small>${!has?'In arrivo':ok?'Tocca per guardarla':'Finisci la Scalata con '+FICH[ch].n+' per sbloccarla'}</small></div>${ok&&has?'<i>▶</i>':'<i>🔒</i>'}</button>`}).join('');
 fiScreen(`<div class="fi-lad"><div class="fi-hd"><h2>Storie</h2></div><div class="fi-rungs fi-stol">${L}</div><div class="fi-row"><button class="fi-b" id="fiBk">Menu</button></div></div>`,'fi-scr');
 fiQ('#fiBk').onclick=()=>{fiSfx('sel');fiMenuScr()};document.querySelectorAll('#fiw [data-sto]').forEach(b=>b.onclick=()=>{if(b.disabled)return;fiSfx('ok');fiStoryOpen(b.dataset.sto,()=>fiStoScr())})}
// arena del gioco come sfondo: cx centro nel fondale (0..512), w larghezza inquadrata, yb pavimento a schermo
const FSAR={};function fiStArena(c,name,cx,w,yb){let L=FSAR[name];if(!L){const i=FISTAGE.findIndex(s=>s.n.indexOf(name)===0);L=FSAR[name]=fiStageLayers(i<0?0:i)}
 const h=w*FSH/FSW,top=FIFL-h*(yb/FSH),ox=Math.round(0.55*cx+0.45*FIWBW/2-FIBGW/2);c.imageSmoothingEnabled=false;c.drawImage(L.bg,cx-w/2-ox,top,w,h,0,0,FSW,FSH);c.drawImage(L.fg,cx-w/2,top,w,h,0,0,FSW,FSH);return{k:FSW/w,x:wx=>(wx+FIOXW-(cx-w/2))*FSW/w}}
FSPOST.vhs=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data,s=new Uint8ClampedArray(d);const band=(t*37%11)<1.2?((t*53)%FSH)|0:-99;
 for(let y=0;y<FSH;y++){const jit=(y>band&&y<band+6)?((FSN(y+((t*30)|0))*6)|0)-3:0;const sl=y%2?0.82:1;for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4,xr=Math.max(0,Math.min(FSW-1,x-2+jit)),xb=Math.max(0,Math.min(FSW-1,x+1+jit)),xs=Math.max(0,Math.min(FSW-1,x+jit));
  let r=s[(y*FSW+xr)*4],g=s[(y*FSW+xs)*4+1],b=s[(y*FSW+xb)*4+2];const l=(r+g+b)/3;r=l+(r-l)*1.35;g=l+(g-l)*1.35;b=l+(b-l)*1.35;const n=(FSN(x*3+y*977+((t*24)|0)*131)-0.5)*16+(y>band&&y<band+6?60:0);
  d[o]=(r+n)*sl;d[o+1]=(g+n)*sl;d[o+2]=(b+n+6)*sl}}c.putImageData(im,0,0)};
// piccione (Gennaro): f direzione, fl battito d'ali, sw panino nel becco
function fiStPigeon(c,x,y,s,f,fl,sw){c.save();c.translate(x,y);c.scale(f*s,s);c.fillStyle='#4a4a58';c.beginPath();c.ellipse(0,-6,8,5,0,0,7);c.fill();c.fillStyle='#8a8a9a';c.beginPath();c.ellipse(-1,-7,7,4,0,0,7);c.fill();
 c.fillStyle='#6a6a7a';if(fl){c.beginPath();c.moveTo(-2,-9);c.lineTo(-10,-20-fl*4);c.lineTo(4,-10);c.fill()}else{c.beginPath();c.ellipse(-3,-6,6,3,0.2,0,7);c.fill()}
 c.fillStyle='#5a9a7a';c.fillRect(4,-12,4,5);c.fillStyle='#8a5aa0';c.fillRect(4,-9,4,2);c.fillStyle='#8a8a9a';c.beginPath();c.arc(8,-13,3.2,0,7);c.fill();c.fillStyle='#ff8a20';c.fillRect(9,-14,1,1);c.fillStyle='#d8c8a8';c.fillRect(11,-13,3,1);
 c.fillStyle='#c84a3a';c.fillRect(-9,-6,4,1);c.fillStyle='#d86a3a';c.fillRect(-1,-1,1,3);c.fillRect(2,-1,1,3);
 if(sw){c.fillStyle='#e8c070';c.fillRect(11,-15,9,4);c.fillStyle='#c02838';c.fillRect(12,-13,7,1);c.fillStyle='#b88a40';c.fillRect(11,-12,9,1)}c.restore()}
// Game Boy: pixel doppi, quattro verdi
FSPOST.gb=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data;const P=[[15,56,15],[48,98,48],[139,172,15],[155,188,15]];
 for(let y=0;y<FSH;y+=2)for(let x=0;x<FSW;x+=2){let l=0;for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]]){const o=((y+b)*FSW+x+a)*4;l+=0.3*d[o]+0.59*d[o+1]+0.11*d[o+2]}l/=4;
  const v=l/255*3+(FIBAY[((y>>1)&3)*4+((x>>1)&3)]/16-0.5)*0.6;const q=P[Math.max(0,Math.min(3,Math.round(v)))];for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]]){const o=((y+b)*FSW+x+a)*4;const g=(a&&b)?0.92:1;d[o]=q[0]*g;d[o+1]=q[1]*g;d[o+2]=q[2]*g}}c.putImageData(im,0,0)};
// riquadro di dialogo da gioco di ruolo
function fiStStars(c,x,y,n,s,col){for(let k=0;k<5;k++){const cx=x+k*s*2.4,cy=y;c.beginPath();for(let i=0;i<10;i++){const r=i%2?s*0.45:s,a=-Math.PI/2+i*Math.PI/5;i?c.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r):c.moveTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r)}c.closePath();if(k<n){c.fillStyle=col||'#000';c.fill()}else{c.strokeStyle=col||'#000';c.lineWidth=1.5;c.stroke()}}}
function fiStBox(c,txt,y,col,sz){sz=sz||1;y=y||128;c.fillStyle='#fff';c.fillRect(8,y,FSW-16,FSH-y-8);c.fillStyle='#000';c.fillRect(10,y+2,FSW-20,FSH-y-12);c.fillStyle='#fff';c.fillRect(12,y+4,FSW-24,FSH-y-16);const L=txt.split('\n');L.forEach((s,i)=>fiTxt(c,s,20,y+9+i*(sz*6+4),col||'#000',sz))}
// pellicola da documentario: colori spenti e caldi, grana, vignetta, bande nere
FSPOST.doc=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data,fl=1+(FSN((t*24)|0)-0.5)*0.06;for(let y=0;y<FSH;y++){const bar=y<14||y>=FSH-14;for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;if(bar){d[o]=d[o+1]=d[o+2]=6;continue}
 let r=d[o],g=d[o+1],b=d[o+2];const l=0.3*r+0.59*g+0.11*b;r=l+(r-l)*0.55;g=l+(g-l)*0.55;b=l+(b-l)*0.55;const dx=(x-160)/160,dy=(y-90)/90,v=1-0.35*(dx*dx+dy*dy);const n=(FSN(x*13+y*7919+((t*24)|0)*1009)-0.5)*26;
 d[o]=(r*1.06+8+n)*v*fl;d[o+1]=(g*1.0+4+n)*v*fl;d[o+2]=(b*0.86+n)*v*fl}}c.putImageData(im,0,0)};
// sottopancia con nome e ruolo, come nelle interviste
function fiStLower(c,name,role,t){const a=Math.min(1,t*3);c.fillStyle='rgba(240,236,224,'+(0.92*a)+')';c.fillRect(14,128,8+Math.max(fiTW(name,1),fiTW(role,1))+8,22);c.fillStyle='#c02838';c.fillRect(14,128,3,22);fiTxt(c,name,24,131,'#101010',1);fiTxt(c,role,24,141,'#5a5a5a',1)}
// teatro delle ombre: sagome scure su carta di riso illuminata da una lanterna (FSG.lamp 0..1); i colori vivi restano
const FSG={lamp:1,real:0};
FSPOST.shadow=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data;const fl=FSG.lamp*(0.92+0.08*Math.sin(t*7)+0.04*Math.sin(t*13.7));
 for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;const r=d[o],g=d[o+1],b=d[o+2];const mx=Math.max(r,g,b),mn=Math.min(r,g,b),sat=mx?(mx-mn)/mx:0,l=0.3*r+0.59*g+0.11*b;
  const dx=(x-160)/190,dy=(y-80)/120,gl=Math.max(0,1-(dx*dx+dy*dy))*fl,tex=0.9+0.1*FSN(x*3+y*421)+0.04*Math.sin(x*0.7+y*0.11);
  const pr=(255*gl*0.95+40)*tex,pg=(200*gl*0.95+22)*tex,pb=(120*gl*0.95+10)*tex;
  if(FSG.real&&sat>0.28&&l>30){d[o]=r*(0.55+0.45*gl);d[o+1]=g*(0.55+0.45*gl);d[o+2]=b*(0.55+0.45*gl);continue}
  const ink=l<80?1:l>165?0:((l-80)/85*16<=FIBAY[(y&3)*4+(x&3)]+0.5?1:0);if(ink){d[o]=26*tex;d[o+1]=16*tex;d[o+2]=10*tex}else{d[o]=pr;d[o+1]=pg;d[o+2]=pb}}c.putImageData(im,0,0)};
// pellicola western: seppia contrastata, graffi, polvere, vignetta, sfarfallio
FSPOST.sepia=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data;const fr=(t*24)|0,fl=0.94+FSN(fr)*0.1;const sc=[];for(let k=0;k<3;k++)if(FSN(fr*3+k)<0.5)sc.push((FSN(fr*7+k)*FSW)|0);
 for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;let l=(0.3*d[o]+0.59*d[o+1]+0.11*d[o+2])/255;l=Math.max(0,Math.min(1,(l-0.5)*1.35+0.52));const dx=(x-160)/170,dy=(y-90)/110;const v=1-0.55*(dx*dx+dy*dy);
  let L=l*v*fl;if(sc.includes(x))L=Math.min(1,L+0.35);if(FSN(x*31+y*17+fr*13)>0.9993)L=0.05;L+=(FSN(x*7+y*131+fr)-0.5)*0.05;d[o]=255*Math.min(1,L*1.08+0.02);d[o+1]=255*Math.min(1,L*0.86+0.01);d[o+2]=255*Math.min(1,L*0.62)}c.putImageData(im,0,0)};
// arazzo: pochi colori di lana, trama e ordito
const FSWOOL=[[232,220,192],[200,176,138],[122,90,58],[58,42,32],[168,58,42],[58,90,138],[90,122,58],[200,160,64],[140,140,150],[30,22,20]];
FSPOST.tapestry=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data;for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;let b=0,bd=1e9;for(let k=0;k<FSWOOL.length;k++){const q=FSWOOL[k],e=(d[o]-q[0])**2+(d[o+1]-q[1])**2+(d[o+2]-q[2])**2;if(e<bd){bd=e;b=k}}
 const q=FSWOOL[b];const w=((x+y)&1?0.9:1.02)*(y%3===0?0.94:1)*(0.96+FSN(x*5+y*313)*0.08);d[o]=q[0]*w;d[o+1]=q[1]*w;d[o+2]=q[2]*w}c.putImageData(im,0,0)};
function fiStBorder(c){for(const y of[0,FSH-12]){c.fillStyle='#a83a2a';c.fillRect(0,y,FSW,12);c.fillStyle='#c8a040';for(let x=0;x<FSW;x+=12){c.beginPath();c.moveTo(x,y+6);c.lineTo(x+6,y+1);c.lineTo(x+12,y+6);c.lineTo(x+6,y+11);c.fill()}c.fillStyle='#3a2a20';c.fillRect(0,y+(y?0:11),FSW,1)}}
// acquerello: colori che si spandono in una scala di blu, il giallo resta caldo, bordi di pigmento, carta
FSPOST.water=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data,s=new Float32Array(FSW*FSH*3),b=new Float32Array(FSW*FSH*3);
 for(let i=0;i<FSW*FSH;i++){s[i*3]=d[i*4];s[i*3+1]=d[i*4+1];s[i*3+2]=d[i*4+2]}
 const R=2;for(let y=0;y<FSH;y++){let ar=0,ag=0,ab=0;for(let x=-R;x<=R;x++){const k=(y*FSW+Math.max(0,x))*3;ar+=s[k];ag+=s[k+1];ab+=s[k+2]}for(let x=0;x<FSW;x++){const o=(y*FSW+x)*3;b[o]=ar/(2*R+1);b[o+1]=ag/(2*R+1);b[o+2]=ab/(2*R+1);const a=(y*FSW+Math.max(0,x-R))*3,e=(y*FSW+Math.min(FSW-1,x+R+1))*3;ar+=s[e]-s[a];ag+=s[e+1]-s[a+1];ab+=s[e+2]-s[a+2]}}
 const dr=FSG.drip||0;
 for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const yy=dr?Math.max(0,y-((FSN(x*7)*dr*18)|0)):y;const o=(yy*FSW+x)*3,o4=(y*FSW+x)*4;const r=b[o],g=b[o+1],bl=b[o+2],l=(0.3*r+0.59*g+0.11*bl)/255;const ed=Math.min(1,Math.abs(0.3*s[o]+0.59*s[o+1]+0.11*s[o+2]-l*255)/60);
  const paper=0.93+0.07*FSN(x*13+y*7)+0.03*Math.sin(x*0.3+y*0.05);let R2,G2,B2;
  if(r>170&&g>130&&bl<110){R2=240;G2=196;B2=60}else{const v=Math.pow(l,0.9);R2=26+v*(244-26);G2=42+v*(240-42);B2=74+v*(230-74);if(v<0.85){R2-=18*(1-v);G2+=4*(1-v)}}
  const k=1-0.35*ed;d[o4]=R2*paper*k;d[o4+1]=G2*paper*k;d[o4+2]=B2*paper*k}c.putImageData(im,0,0)};
// vetrata: colori da gioiello e piombature nere sui bordi tra i colori
const FSJEW=[[20,10,30],[90,40,140],[150,80,210],[200,160,60],[250,220,120],[170,30,50],[40,60,140],[60,120,90],[230,225,240],[120,90,70]];
FSPOST.glass=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data,idx=new Uint8Array(FSW*FSH);for(let i=0;i<FSW*FSH;i++){const o=i*4;let b=0,bd=1e9;for(let k=0;k<FSJEW.length;k++){const q=FSJEW[k],e=(d[o]-q[0])**2*0.8+(d[o+1]-q[1])**2+(d[o+2]-q[2])**2*0.7;if(e<bd){bd=e;b=k}}idx[i]=b}
 for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const i=y*FSW+x,o=i*4,k=idx[i];const edge=(x<FSW-1&&idx[i+1]!==k)||(y<FSH-1&&idx[i+FSW]!==k);const q=FSJEW[k];const glow=0.85+0.15*Math.sin(x*0.15+y*0.1+t*0.8)+0.06*FSN(x*3+y*71);
  if(edge&&k!==0){d[o]=18;d[o+1]=10;d[o+2]=24}else{d[o]=q[0]*glow;d[o+1]=q[1]*glow;d[o+2]=q[2]*glow}}c.putImageData(im,0,0)};
// elemento pop-up: si alza dalla pagina (base sul y0) nei primi 0.6 secondi dopo t0
function fiStPop(c,t,t0,y0,fn){const u=Math.max(0,Math.min(1,(t-t0)/0.6));if(u<=0)return;const e=1-Math.pow(1-u,3)*Math.cos(u*4);c.save();c.translate(0,y0);c.scale(1,Math.max(0.02,e));c.translate(0,-y0);fn();c.restore()}
// film muto: bianco e nero, sfarfallio, graffi, angoli arrotondati
FSPOST.silent=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data;const fr=(t*18)|0,fl=0.88+FSN(fr*3)*0.2;const sc=FSN(fr)<0.6?(FSN(fr*5)*FSW)|0:-9;
 for(let y=0;y<FSH;y++)for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;let l=(0.3*d[o]+0.59*d[o+1]+0.11*d[o+2])/255;l=Math.max(0,Math.min(1,(l-0.5)*1.25+0.5));const dx=(x-160)/165,dy=(y-90)/96;const r=dx*dx*dx*dx+dy*dy*dy*dy;const v=r>1?0:1-0.5*r;
  let L=l*v*fl;if(x===sc||x===sc+1)L=Math.min(1,L+0.3);if(FSN(x*17+y*29+fr*7)>0.9992)L=FSN(fr+x)>0.5?1:0;L+=(FSN(x*3+y*7+fr*11)-0.5)*0.07;const g=255*Math.max(0,Math.min(1,L));d[o]=g;d[o+1]=g*0.98;d[o+2]=g*0.94}c.putImageData(im,0,0)};
function fiStCard(c,txt,a){c.fillStyle='rgba(10,10,10,'+(a===undefined?1:a)+')';c.fillRect(0,0,FSW,FSH);c.strokeStyle='#d8d8d8';c.lineWidth=2;c.strokeRect(24,20,272,140);c.lineWidth=1;c.strokeRect(30,26,260,128);for(const[x,y]of[[30,26],[290,26],[30,154],[290,154]]){c.beginPath();c.arc(x,y,6,0,7);c.stroke()}
 const L=txt.split('\n');L.forEach((s,i)=>fiTxt(c,s,160-fiTW(s,2)/2,90-L.length*9+i*18,'#e8e8e8',2))}

// grading da cinema: bande nere, verde acqua e arancio, grana
FSPOST.cine=function(c,t){const im=c.getImageData(0,0,FSW,FSH),d=im.data,fr=(t*24)|0;for(let y=0;y<FSH;y++){const bar=y<18||y>=FSH-18;for(let x=0;x<FSW;x++){const o=(y*FSW+x)*4;if(bar){d[o]=d[o+1]=d[o+2]=0;continue}
 const r=d[o],g=d[o+1],b=d[o+2],l=(0.3*r+0.59*g+0.11*b)/255;const sh=1-l;const dx=(x-160)/170,dy=(y-90)/100,v=1-0.4*(dx*dx+dy*dy);const n=(FSN(x*7+y*311+fr*17)-0.5)*14;
 d[o]=(r*1.05+l*18-sh*10+n)*v;d[o+1]=(g*1.0+l*6+sh*6+n)*v;d[o+2]=(b*0.95-l*14+sh*22+n)*v}}c.putImageData(im,0,0)};
