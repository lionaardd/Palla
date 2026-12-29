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
 try{musStop()}catch(e){}
 const o=document.createElement('div');o.id='fiStory';o.innerHTML='<canvas></canvas><button class="fi-b" id="fiStSk">Salta</button>';document.body.appendChild(o);
 const cv=o.querySelector('canvas');const L=document.createElement('canvas');L.width=FSW;L.height=FSH;
 const au=new Audio(FIMP.base.replace('huss-music/','')+'huss-storie/'+id+'.mp3');au.preload='auto';
 FSP={id,S,T,au,cv,L,c:L.getContext('2d',{willReadFrequently:true}),t0:performance.now(),done,o,raf:0,ok:0};
 au.play().then(()=>{FSP&&(FSP.ok=1)}).catch(()=>{});
 au.onended=()=>fiStoryClose();
 o.querySelector('#fiStSk').onclick=e=>{e.stopPropagation();fiStoryClose()};
 S.pre&&S.pre();const loop=()=>{if(!FSP)return;FSP.raf=requestAnimationFrame(loop);const t=FSP.ok&&!au.paused?au.currentTime:(performance.now()-FSP.t0)/1000;if(t>T.d+0.4){fiStoryClose();return}fiStoryDraw(FSP,t)};loop()}
function fiStoryClose(){const F=FSP;if(!F)return;FSP=null;cancelAnimationFrame(F.raf);try{F.au.pause()}catch(e){}F.o.remove();if(F.done)F.done()}
// disegna il fotogramma al tempo t (usato anche per l'anteprima video)
function fiStoryDraw(F,t,W,H){const S=F.S,T=F.T,c=F.c;let sc=T.sc[0];for(const s of T.sc)if(t>=s[1])sc=s;
 const X={t,id:sc[0],spk:null,ln:null};for(const l of T.ln)if(t>=l[0]&&t<=l[1]){X.spk=l[2];X.ln=l}
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle='#000';c.fillRect(0,0,FSW,FSH);c.imageSmoothingEnabled=false;
 const f=S.sc[sc[0]];if(f)try{f(c,t-sc[1],sc[2]-sc[1],X)}catch(e){console.log('scena',sc[0],e)}
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;if(FSPOST[S.st])FSPOST[S.st](c,t);if(S.over)S.over(c,t,X);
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
function fiStoUnl(ch){return !!(FIDATA.sto&&FIDATA.sto[ch])}
function fiStoScr(){fiMus('fiMenu');const L=FIROS.map(ch=>{const ok=fiStoUnl(ch),has=!!FSR[ch];return`<button class="fi-rung ${ok&&has?'won':''}" data-sto="${ch}" ${ok&&has?'':'disabled'}><canvas data-fic="${ch}" data-pal="${fiLookKey(ch,fiMyLook(ch))}"></canvas><div><b>${FICH[ch].n}${has?': '+FSR[ch].t:''}</b><small>${!has?'In arrivo':ok?'Tocca per guardarla':'Finisci la Scalata con '+FICH[ch].n+' per sbloccarla'}</small></div>${ok&&has?'<i>▶</i>':'<i>🔒</i>'}</button>`}).join('');
 fiScreen(`<div class="fi-lad"><div class="fi-hd"><h2>Storie</h2></div><div class="fi-rungs fi-stol">${L}</div><div class="fi-row"><button class="fi-b" id="fiBk">Menu</button></div></div>`,'fi-scr');
 fiQ('#fiBk').onclick=()=>{fiSfx('sel');fiMenuScr()};document.querySelectorAll('#fiw [data-sto]').forEach(b=>b.onclick=()=>{if(b.disabled)return;fiSfx('ok');fiStoryOpen(b.dataset.sto,()=>fiStoScr())})}
