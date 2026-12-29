# Inserisce il motore delle storie, le scene e i tempi nell'index.html del gioco.
import json, glob, os, re, shutil
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..'))
OUT = '/home/claude/storie/out'
s = open(f'{ROOT}/index.html').read()
times = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(f'{OUT}/*.json'))}
dl = OUT+'/dialoghi.data'
code = ('const FIDLG='+open(dl).read()+';\n' if os.path.exists(dl) else '') + 'const FST=' + json.dumps(times, ensure_ascii=False, separators=(',', ':')) + ';\n' + open(f'{H}/player.js').read()
for f in sorted(glob.glob(f'{H}/js/*.js')): code += '\n' + open(f).read()
block = '/*@@STORIE*/\n' + code + '\n/*@@/STORIE*/\n'
if '/*@@STORIE*/' in s: s = re.sub(r'/\*@@STORIE\*/.*?/\*@@/STORIE\*/\n', lambda m: block, s, flags=re.S)
else: s = s.replace('const FIMF=', block + 'const FIMF=', 1)
open(f'{ROOT}/index.html', 'w').write(s)
os.makedirs(f'{ROOT}/huss-storie', exist_ok=True)
for k in times: shutil.copy(f'{OUT}/{k}.mp3', f'{ROOT}/huss-storie/{k}.mp3')
if os.path.exists(f'{OUT}/dialoghi.mp3'): shutil.copy(f'{OUT}/dialoghi.mp3', f'{ROOT}/huss-music/dialoghi.mp3')
print('storie:', list(times))
