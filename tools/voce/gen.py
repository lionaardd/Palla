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
clips={};parts=[];pos=0.0;gap=np.zeros((2,int(0.3*SR)))
for key,txt in L.items():
    voice='im_nicola'
    a,sr=k.create(txt,voice=voice,speed=0.95,lang='it',is_phonemes=(key=='huss'))
    y=proc(np.asarray(a,dtype=np.float64),sr)
    parts.append(gap);pos+=gap.shape[1]/SR
    clips[key]=[round(pos,4),round(y.shape[1]/SR,4)]
    parts.append(y);pos+=y.shape[1]/SR
    sf.write(f'clips/{key}.wav',y.T,SR)
parts.append(gap)
full=np.concatenate(parts,axis=1)
sf.write('vox.wav',full.T.astype(np.float32),SR)
json.dump(clips,open('vox.json','w'))
print(len(clips),'clips',round(full.shape[1]/SR,1),'s')
