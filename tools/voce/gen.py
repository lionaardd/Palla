import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/mus')
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly, butter, sosfilt
import eng
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin')
CH=['sera','bronco','elio','zara','nebbia','dalia','rocca','ancora','vespro','ruggine']
NM={'sera':'Sera','bronco':'Bronco','elio':'Elio','zara':'Zara','nebbia':'Nebbia','dalia':'Dalia','rocca':'Rocca','ancora':'Àncora','vespro':'Vespro','ruggine':'Ruggine'}
L={'huss':'ˈasss!','m_lad':'Scalata!','m_bot':'Partita libera!','m_net':'Online!','m_shop':'Negozio!','m_chal':'Sfide!','m_look':'Personalizza!','m_tut':'Allenamento!','m_how':'Regole!','m_pro':'Profilo!',
   'c_rnd':'Casuale!','c_mir':'Specchio!','c_omb':"L'Ombra!",
   'r1':'Round uno!','r2':'Round due!','rf':'Round finale!','go':'Combattete!','ko':'Kappa o!','dko':'Doppio kappa o!','perf':'Perfetto!','draw':'Pareggio!','wall':'Muro sfondato!','w_omb':"Vince l'Ombra!"}
KO={'sera':'Taglio fatale!','bronco':'Frantumato!','elio':'Fulminato!','zara':'Kappa o tecnico!','nebbia':'Svanito!','dalia':'Mezzogiorno!','rocca':'Sentenza!','ancora':'Affondato!','vespro':'Incenerito!','ruggine':'Rottamato!'}
for c in CH: L['k_'+c]=KO[c]
for c in CH: L['c_'+c]=NM[c]+'!'; L['w_'+c]='Vince '+NM[c]+'!'
SR=44100
def proc(x,sr):
    x=resample_poly(x,SR,sr)                       # a 44.1 kHz
    x=resample_poly(x,10,9)                        # un po' più grave e posato (−1,8 semitoni)
    x=x/ (np.max(np.abs(x))+1e-9)
    # equalizzazione: corpo e presenza
    lo=sosfilt(butter(2,[120,400],'band',fs=SR,output='sos'),x); pr=sosfilt(butter(2,[2000,5000],'band',fs=SR,output='sos'),x)
    x=sosfilt(butter(2,90,'hp',fs=SR,output='sos'),x+lo*0.6+pr*0.5)
    # compressione e un filo di saturazione
    env=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'))+1e-6; g=np.minimum(1,(0.25/env)**0.5); x=x*g
    x=np.tanh(x*1.8)/np.tanh(1.8)
    x=x/np.max(np.abs(x))*0.9
    pad=np.zeros(int(1.1*SR)); x=np.concatenate([x,pad])
    st=np.stack([x,x])
    rv=eng.reverb(st,size=1.35,damp=0.35,wet=0.55,pre=0.03)
    ec=eng.delay(st,0.11,fb=0.25,mix=0.18,pingpong=True,lp=3000)
    out=st+rv+ec
    # taglia il silenzio finale
    e=np.max(np.abs(out),0); idx=np.where(e>0.004)[0]; out=out[:, :idx[-1]+1] if len(idx) else out
    return out/np.max(np.abs(out))*0.95

# ---------------- voci dei personaggi ----------------
from scipy.signal import lfilter
def st(n):return k.get_voice_style(n)
def mix(*a):
    v=0
    for n,w in a:v=v+st(n)*w
    return v/sum(w for _,w in a)
def say(txt,voice,semi=0.0,speed=1.0,lang='it',ph=False):
    r=2**(semi/12)                         # tono: genero più veloce/lento e ricampiono (anche il timbro si sposta)
    a,sr=k.create(txt,voice=voice,speed=speed/r,lang=lang,is_phonemes=ph)
    x=np.asarray(a,dtype=np.float64)
    x=resample_poly(x,int(round(SR/r)),sr) if r!=1 else resample_poly(x,SR,sr)
    return x/(np.max(np.abs(x))+1e-9)
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def hp(x,f):return sosfilt(butter(2,f,'hp',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'lp',fs=SR,output='sos'),x)
def comp(x,th=0.25,p=0.5):
    env=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'))+1e-6;return x*np.minimum(1,(th/env)**p)
def sat(x,d):return np.tanh(x*d)/np.tanh(d)
def comb(x,ms,fb):d=int(SR*ms/1000);return lfilter([1],np.r_[1,np.zeros(d-1),-fb],x)
def ring(x,f,m):t=np.arange(len(x))/SR;return x*(1-m+m*np.sin(2*np.pi*f*t))
def crush(x,bits):q=2**(bits-1);return np.round(x*q)/q
def finish(x,rv=(0.6,0.5,0.18),dl=None,body=0.4,pres=0.4):
    x=x/(np.max(np.abs(x))+1e-9)
    x=hp(x+bp(x,150,450)*body+bp(x,2200,5000)*pres,80)
    x=comp(x);x=x/np.max(np.abs(x))*0.9
    x=np.concatenate([x,np.zeros(int(0.7*SR))]);S2=np.stack([x,x])
    out=S2.copy()
    if rv:out=out+eng.reverb(S2,size=rv[0],damp=rv[1],wet=rv[2],pre=0.01)
    if dl:out=out+eng.delay(S2,dl[0],fb=dl[1],mix=dl[2],pingpong=True,lp=3500)
    e=np.max(np.abs(out),0);idx=np.where(e>0.004)[0];out=out[:,:idx[-1]+1]
    return out/np.max(np.abs(out))*0.95
VO={
 'sera':   dict(v=mix(('af_heart',0.7),('bf_emma',0.3)),lang='en-us',semi=0,sp=0.98, fx=lambda x:x, rv=(0.5,0.5,0.14)),
 'bronco': dict(v=mix(('am_onyx',0.6),('am_fenrir',0.4)),lang='en-us',semi=-3,sp=0.95, fx=lambda x:sat(x,2.4), body=0.9),
 'elio':   dict(v=st('am_puck'),lang='en-us',semi=1,sp=1.05, fx=lambda x:0.78*x+0.22*crush(ring(x,1400,1.0),6), dl=(0.07,0.2,0.15)),
 'zara':   dict(v=mix(('af_bella',0.75),('af_nova',0.25)),lang='en-us',semi=1,sp=1.08, fx=lambda x:sat(comp(x,0.2,0.7),1.7), rv=(0.35,0.6,0.1)),
 'nebbia': dict(v=st('af_nicole'),lang='en-us',semi=-1,sp=0.92, fx=lambda x:hp(x,200)+0.2*hp(np.random.default_rng(1).standard_normal(len(x))*np.convolve(np.abs(x),np.ones(400)/400,'same'),2500), dl=(0.18,0.35,0.28), rv=(0.9,0.4,0.22)),
 'dalia':  dict(v=mix(('af_sarah',0.6),('af_kore',0.4)),lang='en-us',semi=-1.5,sp=0.88, fx=lambda x:sat(x,1.3), dl=(0.09,0.15,0.22), rv=(0.3,0.6,0.08)),
 'rocca':  dict(v=st('bm_george'),lang='en-gb',semi=-3,sp=0.86, fx=lambda x:0.55*x+0.27*comb(x,2.2,0.55)+0.18*comb(x,3.7,0.5), body=0.7, rv=(0.7,0.3,0.2)),
 'ancora': dict(v=mix(('bm_lewis',0.5),('am_fenrir',0.5)),lang='en-gb',semi=-2,sp=0.92, fx=lambda x:sat(x,1.9), body=0.8),
 'vespro': dict(v=mix(('bf_isabella',0.6),('af_aoede',0.4)),lang='en-gb',semi=1.5,sp=0.86, fx=None, rv=(0.95,0.35,0.28), dl=(0.21,0.3,0.2)),
 'ruggine':dict(v=st('am_echo'),lang='en-us',semi=-1,sp=0.95, fx=lambda x:crush(0.55*ring(x,55,0.9)+0.45*comb(x,4.5,0.6),7), rv=(0.4,0.5,0.12), pres=0.8),
}
SUPN={'sera':'Thousand Cuts','bronco':'The Crane','elio':'Lightning Strike','zara':'Hundred Knees','nebbia':'Shadow Dance','dalia':'High Noon','rocca':'Judgment','ancora':'Tidal Wave','vespro':'Pyre','ruggine':'Overload'}
ULTN={'sera':'Thousand Cuts','bronco':'Final Earthquake','elio':'Tempest','zara':'Final Round','nebbia':'Moonless Night','dalia':'Last Shot','rocca':'Final Judgment','ancora':'Abyss','vespro':'Eternal Pyre','ruggine':'Meltdown'}
def char_clip(c,txt):
    P=VO[c];ph=txt.startswith('/')
    if ph:txt=txt[1:].replace('oʊ','əʊ' if P['lang']=='en-gb' else 'oʊ')
    if c=='vespro':   # strega: voce doppiata un'ottava sotto, appena accennata
        a=say(txt,P['v'],P['semi'],P['sp'],P['lang'],ph);b=say(txt,P['v'],P['semi']-12,P['sp'],P['lang'],ph);n=min(len(a),len(b))
        x=a[:n]+0.3*b[:n]
        dd=int(0.012*SR);x=x+0.35*np.r_[np.zeros(dd),x[:-dd]]
    else:
        x=P['fx'](say(txt,P['v'],P['semi'],P['sp'],P['lang'],ph))
    return finish(x,rv=P.get('rv',(0.6,0.5,0.15)),dl=P.get('dl'),body=P.get('body',0.4),pres=P.get('pres',0.4))
PHN={'sera':'sˈɛɹə','bronco':'bɹˈɑŋkoʊ','elio':'ˈɛlioʊ','zara':'zˈɑːɹə','nebbia':'nˈɛbbiə','dalia':'dˈɑːliə','rocca':'ɹˈɑkkə','ancora':'ˈɑŋkoʊɹə','vespro':'vˈɛspɹoʊ','ruggine':'ɹˈuddʒinɛ'}
CL={}
for c in CH:
    CL['v_'+c]=(c,'/'+PHN[c]+'!');CL['vs_'+c]=(c,SUPN[c]+'!');CL['vu_'+c]=(c,ULTN[c]+'!')
clips={};parts=[];pos=0.0;gap=np.zeros((2,int(0.3*SR)))
ALL=[(k_,('ann',t_)) for k_,t_ in L.items()]+list(CL.items())
for key,(who,txt) in ALL:
    voice='im_nicola'
    if who=='ann':
        a,sr=k.create(txt,voice=voice,speed=0.95,lang='it',is_phonemes=(key=='huss'));y=proc(np.asarray(a,dtype=np.float64),sr)
    else:
        y=char_clip(who,txt)
    parts.append(gap);pos+=gap.shape[1]/SR
    clips[key]=[round(pos,4),round(y.shape[1]/SR,4)]
    parts.append(y);pos+=y.shape[1]/SR
    sf.write(f'clips/{key}.wav',y.T,SR)
parts.append(gap)
full=np.concatenate(parts,axis=1)
sf.write('vox.wav',full.T.astype(np.float32),SR)
json.dump(clips,open('vox.json','w'))
print(len(clips),'clips',round(full.shape[1]/SR,1),'s')
