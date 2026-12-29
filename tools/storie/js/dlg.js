// ---- dialoghi di inizio e fine combattimento (voce inglese, testo italiano) ----
const FIDP={b:null,ld:0,src:null};
function fiDlgLoad(){if(FIDP.b||FIDP.ld||typeof FIDLG==='undefined')return;FIDP.ld=1;try{const A=ac();if(!A){FIDP.ld=0;return}fetch(FIMP.base+'dialoghi.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,n)=>A.decodeAudioData(a,y,n))).then(b=>{FIDP.b=b}).catch(()=>{FIDP.ld=0})}catch(e){FIDP.ld=0}}
function fiDlgPlay(k){if(!k||typeof FIDLG==='undefined')return 0;const o=FIDLG.off[k];if(!o)return 0;if((typeof muted!=='undefined'&&muted)||!FIDP.b){fiDlgLoad();return o[1]}
 try{const A=ac(),now=A.currentTime;if(FIDP.src)try{FIDP.src.stop()}catch(e){}const s=A.createBufferSource(),g=A.createGain();s.buffer=FIDP.b;g.gain.value=1.1;s.connect(g);g.connect(A.destination);s.start(now+0.02,o[0],o[1]+0.05);FIDP.src=s;
  if(FIMP.g){const mg=FIMP.g.gain;mg.cancelScheduledValues(now);mg.setTargetAtTime(FIMV*0.4,now,0.06);mg.setTargetAtTime(FIMV,now+o[1]+0.2,0.4)}}catch(e){}return o[1]}
function fiDlgR(G){return G.dr||(G.dr=(()=>{let s=((Date.now()*7)&0x7fff)+1;return()=>{s=(s*16807)%2147483647;return s/2147483647}})())}
function fiDlgName(G,i){return G.cfg.boss&&i===1?'Ombra':FICH[G.S.p[i].ch].n}
function fiDlgPick(G){if(typeof FIDLG==='undefined')return null;const D=FIDLG.d,r=fiDlgR(G),a=G.S.p[0].ch,b=G.S.p[1].ch,one=x=>x[Math.floor(r()*x.length)];if(!D.g[a]||!D.g[b])return null;
 if(G.cfg.boss){if(a==='sera'&&r()<0.8)return D.b.sera.map(([w,k,t])=>[w==='sera'?0:1,k,t]);return[[1,D.b.i[0],D.b.i[1]],[0,...one(D.g[a].i)]]}
 const pk=[a,b].sort().join('|');if(a!==b&&D.p[pk]&&r()<0.75)return D.p[pk].i.map(([w,k,t])=>[w===a?0:1,k,t]);
 return[[0,...one(D.g[a].i)],[1,...one(D.g[b].i)]]}
function fiDlgShow(G,i,txt){const P=fiQ('#fiP');G.tkH=`<div class="fi-talk ${i?'r':''}"><b>${esc(fiDlgName(G,i))}</b><span>${esc(txt)}</span><small>Tocca per continuare</small></div>`;if(P)P.innerHTML=G.tkH}
// durante l'intro: true finché i lottatori parlano
function fiTalk(G){if(G.mode==='tut'||G.les||FIDATA.dlg===0)return false;let T=G.tk;if(!T){const L=fiDlgPick(G);if(!L||!L.length){G.tk={done:1};return false}T=G.tk={L,i:-1,end:0}}if(T.done)return false;
 const now=performance.now();if(T.i<0||T.skip||now>T.end){T.skip=0;T.i++;if(T.i>=T.L.length){T.done=1;G.tkH=null;return false}const[w,k,t]=T.L[T.i];const d=fiDlgPlay(k);T.end=now+1000*(d?d+0.5:Math.max(1.7,t.length*0.05+1));fiDlgShow(G,w,t)}return true}
// a fine incontro: la frase del vincitore
function fiDlgWin(G){if(typeof FIDLG==='undefined'||G.mode==='tut'||FIDATA.dlg===0)return null;const w=G.S.win;if(w<0)return null;const D=FIDLG.d,r=fiDlgR(G),wc=G.S.p[w].ch,oc=G.S.p[1-w].ch;if(!D.g[wc])return null;
 if(G.cfg.boss&&w===1)return[D.b.w[0],D.b.w[1],'Ombra'];const pk=[wc,oc].sort().join('|');if(wc!==oc&&D.p[pk]&&D.p[pk].w[wc]&&r()<0.7)return[...D.p[pk].w[wc],FICH[wc].n];const L=D.g[wc].w;return[...L[Math.floor(r()*L.length)],FICH[wc].n]}
