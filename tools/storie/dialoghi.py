# Dialoghi di inizio e fine combattimento: voci inglesi (stesse delle storie), testo italiano.
import json, numpy as np, soundfile as sf, subprocess, hashlib
import voci
from voci import SR
OUT = '/home/claude/storie/out'
N = '…'
G = {  # per lottatore: i = frasi d'inizio, w = frasi di vittoria   (inglese, italiano); None = silenzio
 'sera': {'i': [('Strike first. Ask later.', 'Prima colpisco. Poi chiedo.'), ('Don\'t blink.', 'Non sbattere le palpebre.'), ('The wind is on my side.', 'Il vento è dalla mia parte.')],
          'w': [('Too slow. Like everyone else.', 'Troppo lento. Come tutti.'), ('One step closer to the end of that sentence.', 'Un passo più vicina alla fine di quella frase.'), ('You fought well. It wasn\'t enough.', 'Hai combattuto bene. Non bastava.')]},
 'bronco': {'i': [('Is this the belt match?', 'È questo l\'incontro per la cintura?'), ('Nonna is watching. Don\'t make me look bad.', 'Nonna sta guardando. Non farmi fare brutta figura.'), ('I\'m going to hug you. You won\'t like it.', 'Adesso ti abbraccio. Non ti piacerà.')],
            'w': [('Undefeated! Except by stairs.', 'Imbattuto! Tranne dalle scale.'), ('Somebody get me a sandwich.', 'Qualcuno mi porti un panino.'), ('Nonna! Did you see that?', 'Nonna! Hai visto?')]},
 'elio': {'i': [('Let\'s make this quick. I have a delivery.', 'Facciamo in fretta. Ho una consegna.'), ('Battery at two percent. Plenty.', 'Batteria al due per cento. Basta e avanza.'), ('Rate me after the fight.', 'Votami dopo l\'incontro.')],
          'w': [('Delivered. On time, for once.', 'Consegnato. In orario, per una volta.'), ('Five stars? No? Fine.', 'Cinque stelle? No? Va bene.'), ('Bit electric, huh?', 'Un po\' elettrico, eh?')]},
 'zara': {'i': [('Gloves up.', 'Su la guardia.'), ('I don\'t go down twice.', 'Non vado giù due volte.'), ('Last round. Every round.', 'Ultimo round. Ogni round.')],
          'w': [('Clean fight. That\'s all I wanted.', 'Incontro pulito. Volevo solo questo.'), ('Tonino would call that sloppy.', 'Tonino direbbe che è stato un pasticcio.'), ('Get up. I\'m not done.', 'Alzati. Non ho finito.')]},
 'nebbia': {'i': [(None, N), (None, '(ti fissa, senza un rumore)'), (None, '(il vento si ferma)')],
            'w': [(None, N), (None, '(un fruscio, ed è già sparita)'), (None, '(si inchina appena)')]},
 'dalia': {'i': [('Draw.', 'Estrai.'), ('I count to six. You count backwards.', 'Io conto fino a sei. Tu conta alla rovescia.'), ('It\'s high noon somewhere.', 'Da qualche parte è mezzogiorno.')],
           'w': [('Should have drawn faster.', 'Dovevi estrarre più in fretta.'), ('Keep the change, partner.', 'Tieni il resto, socio.'), ('Your name wasn\'t on that one. Lucky.', 'Su quello non c\'era il tuo nome. Fortunato.')]},
 'rocca': {'i': [('Halt! In the name of... the museum.', 'Alt! In nome del... museo.'), ('Stand back. I don\'t turn quickly.', 'State indietro. Non mi giro in fretta.'), ('My nose itches. Let\'s be quick.', 'Mi prude il naso. Facciamo presto.')],
           'w': [('Victory! Someone scratch my nose.', 'Vittoria! Qualcuno mi gratti il naso.'), ('Marisa will be proud. Breadsticks tonight.', 'Marisa sarà fiera. Stasera, grissini.'), ('The halberd always wins. Eventually.', 'L\'alabarda vince sempre. Prima o poi.')]},
 'ancora': {'i': [('The sea is calm tonight. I\'m not.', 'Il mare è calmo stanotte. Io no.'), ('Hold on to something.', 'Tieniti a qualcosa.'), ('I\'ll drag you to the bottom.', 'Ti trascino sul fondo.')],
            'w': [('Back to the pier.', 'Torno al molo.'), ('You should have let go.', 'Dovevi mollare la presa.'), ('The sea says no. So do I.', 'Il mare dice di no. Anch\'io.')]},
 'vespro': {'i': [('Have we met? I forget.', 'Ci siamo già visti? Non ricordo.'), ('Mind the runes, dear.', 'Attento alle rune, caro.'), ('I\'ve burned before. Your turn.', 'Io ho già bruciato. Tocca a te.')],
            'w': [('I\'ll forget this by morning.', 'Domattina me ne sarò dimenticata.'), ('Marked. And finished.', 'Marchiato. E finito.'), ('Four hundred years, and still the same mistakes.', 'Quattrocento anni, e sempre gli stessi errori.')]},
 'ruggine': {'i': [('Engaging. Politely.', 'Ingaggio. Con educazione.'), ('I was built to carry. Not to lose.', 'Sono stato costruito per portare. Non per perdere.'), ('Oil levels: sufficient.', 'Livello dell\'olio: sufficiente.')],
             'w': [('Combat concluded. Do you need assistance?', 'Combattimento concluso. Le serve aiuto?'), ('Lia taught me to laugh. Ha. Ha.', 'Lia mi ha insegnato a ridere. Ah. Ah.'), ('I will remember this. All of it.', 'Me lo ricorderò. Tutto quanto.')]},
}
# coppie con una storia in comune: due battute d'inizio (chi parla, inglese, italiano) e una di vittoria per ciascuno
P = {
 'bronco|rocca': {'i': [('bronco', 'Nice belt. Is that armour?', 'Bella cintura. È un\'armatura?'), ('rocca', 'Do you have any breadsticks?', 'Hai mica dei grissini?')],
                  'w': {'bronco': ('Even tin cans fall over.', 'Anche le lattine cadono.'), 'rocca': ('Stairs, salami, and now me.', 'Le scale, il salame, e adesso io.')}},
 'bronco|elio': {'i': [('elio', 'I deliver to Grugliasco too, you know.', 'Consegno anche a Grugliasco, sai.'), ('bronco', 'Don\'t say that word.', 'Non dire quella parola.')],
                 'w': {'elio': ('One star. For the hug.', 'Una stella. Per l\'abbraccio.'), 'bronco': ('Tell your app I hugged you.', 'Di\' alla tua app che ti ho abbracciato.')}},
 'ancora|nebbia': {'i': [('ancora', 'Your mother warned me about the bell.', 'Tua madre mi aveva avvertito della Campana.'), ('nebbia', None, '(abbassa lo sguardo)')],
                   'w': {'ancora': ('Tell her I listened. Too late.', 'Dille che l\'ho ascoltata. Troppo tardi.'), 'nebbia': (None, '(gli lascia il cappello di paglia accanto)')}},
 'ruggine|vespro': {'i': [('vespro', 'Iron that remembers. How rare.', 'Ferro che ricorda. Che rarità.'), ('ruggine', 'Rune detected. Please do not.', 'Runa rilevata. Per favore, no.')],
                    'w': {'vespro': ('You\'ll remember this. I won\'t.', 'Tu te lo ricorderai. Io no.'), 'ruggine': ('One of us will remember. That is enough.', 'Uno dei due se lo ricorderà. Basta così.')}},
 'dalia|elio': {'i': [('dalia', 'Corvo had a delivery boy too.', 'Anche Corvo aveva un fattorino.'), ('elio', 'Not me! I swear! I have one star!', 'Non io! Lo giuro! Ho una stella!')],
                'w': {'dalia': ('Relax. You\'re not on the list.', 'Rilassati. Non sei sulla lista.'), 'elio': ('Faster than a bullet. Write that down.', 'Più veloce di un proiettile. Scrivilo.')}},
 'sera|zara': {'i': [('sera', 'Strike from afar.', 'Colpisci da lontano.'), ('zara', 'I\'ll be close.', 'Io sarò vicina.')],
               'w': {'sera': ('Afar wins.', 'Vince la distanza.'), 'zara': ('Close wins.', 'Vince chi sta addosso.')}},
 'rocca|vespro': {'i': [('rocca', 'A witch! I have read about this.', 'Una strega! Ho letto di queste cose.'), ('vespro', 'And I have burned for it.', 'E io ci sono finita sul rogo.')],
                  'w': {'rocca': ('Sorry about the pyre, madam.', 'Mi spiace per il rogo, signora.'), 'vespro': ('Rust and runes. My favourite.', 'Ruggine e rune. I miei preferiti.')}},
 'bronco|ruggine': {'i': [('ruggine', 'Did your grandmother send you oil?', 'Tua nonna ti ha mandato l\'olio?'), ('bronco', 'Salami. Same thing.', 'Salame. È uguale.')],
                    'w': {'ruggine': ('Salami is not a lubricant.', 'Il salame non è un lubrificante.'), 'bronco': ('Tin man down!', 'Uomo di latta a terra!')}},
 'dalia|zara': {'i': [('zara', 'Put the gun down and fight.', 'Metti giù la pistola e combatti.'), ('dalia', 'This is fighting.', 'Questo è combattere.')],
                'w': {'zara': ('No bullets in the ring.', 'Sul ring niente proiettili.'), 'dalia': ('Bring gloves to a gunfight again.', 'Riporta i guantoni a una sparatoria.')}},
 'nebbia|sera': {'i': [('sera', 'Show me your face.', 'Fammi vedere la tua faccia.'), ('nebbia', None, '(non ne ha una)')],
                 'w': {'sera': ('Fast. But the wind is faster.', 'Veloce. Ma il vento lo è di più.'), 'nebbia': (None, '(ricompare dietro di lei, e se ne va)')}},
 'ancora|rocca': {'i': [('ancora', 'That armour would sink fast.', 'Quell\'armatura affonderebbe in fretta.'), ('rocca', 'Please, sir. Let\'s stay on land.', 'La prego, signore. Restiamo sulla terraferma.')],
                  'w': {'ancora': ('Down you go, knight.', 'Giù, cavaliere.'), 'rocca': ('Dry land wins. Today.', 'Vince la terraferma. Oggi.')}},
 'elio|ruggine': {'i': [('elio', 'Need a charge, old man?', 'Ti serve una ricarica, vecchio?'), ('ruggine', 'I run on memories. And oil.', 'Vado a ricordi. E olio.')],
                  'w': {'elio': ('Overcharged you. Sorry.', 'Ti ho sovraccaricato. Scusa.'), 'ruggine': ('Your battery: two percent. Mine: fine.', 'La tua batteria: due per cento. La mia: a posto.')}},
}
BOSS = {'i': ('ombra', 'Ten years ago, I stood where you stand.', 'Dieci anni fa ero dove sei tu.'), 'w': ('ombra', 'Ring it, and you stay. Like me.', 'Suonala, e resti. Come me.'),
        'sera_i': [('sera', 'Master.', 'Maestro.'), ('ombra', '...is the one you don\'t throw.', '...è quello che non dai.')]}
clips = {}
def key(who, en):
    if en is None: return None
    k = 'd' + hashlib.md5(f'{who}|{en}'.encode()).hexdigest()[:8]
    if k not in clips: clips[k] = (who, en)
    return k
D = {'g': {}, 'p': {}, 'b': {}}
for ch, v in G.items():
    D['g'][ch] = {'i': [[key(ch, en), it] for en, it in v['i']], 'w': [[key(ch, en), it] for en, it in v['w']]}
for pk, v in P.items():
    D['p'][pk] = {'i': [[w, key(w, en), it] for w, en, it in v['i']], 'w': {c: [key(c, en), it] for c, (en, it) in v['w'].items()}}
D['b'] = {'i': [key('ombra', BOSS['i'][1]), BOSS['i'][2]], 'w': [key('ombra', BOSS['w'][1]), BOSS['w'][2]], 'sera': [[w, key(w, en), it] for w, en, it in BOSS['sera_i']]}
parts = []; pos = 0.0; gap = np.zeros(int(0.25*SR)); off = {}
for k, (who, en) in clips.items():
    x = voci.say(who, en)
    parts.append(gap); pos += len(gap)/SR
    off[k] = [round(pos, 3), round(len(x)/SR, 3)]
    parts.append(x); pos += len(x)/SR
parts.append(gap)
y = np.concatenate(parts); y = y/np.max(np.abs(y))*0.9
sf.write(f'{OUT}/dialoghi.wav', y.astype(np.float32), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{OUT}/dialoghi.wav', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '64k', f'{OUT}/dialoghi.mp3'], check=True)
json.dump({'off': off, 'd': D}, open(f'{OUT}/dialoghi.data', 'w'), ensure_ascii=False, separators=(',', ':'))
print('battute', len(clips), 'durata', round(pos, 1))
