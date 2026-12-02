import asyncio, tempfile, os, random, math, shutil, subprocess as sp, pathlib, textwrap, wave
from PIL import Image, ImageDraw, ImageFont
R=random.Random(os.getenv('GITHUB_RUN_ID') or None); OUT=pathlib.Path('output'); OUT.mkdir(exist_ok=True)
W,H=270,480; FPS=30
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
from functools import lru_cache
@lru_cache(maxsize=32)
def f(n): return ImageFont.truetype(font,n)
name=R.choice(['Malik','Noah','Sami','Léo','Idris','Hugo']); num=R.randint(4,39); jersey=R.choice(['#e34e55','#38a9be','#9168df']); skin=R.choice(['#b87950','#e4ae80','#86513d'])
plots=[
('Le carnet oublié', 'Tu découvres un carnet sous les gradins. Il contient les tactiques de ton équipe, mais aussi une liste de joueurs que personne ne remarque.', 'Tu observes les entraînements et comprends que le plus jeune joueur connaît parfaitement les déplacements de chacun. Tu lui proposes de préparer le prochain match avec toi.', 'À la mi-temps, ton équipe perd de douze points. Tu montres le carnet au coach et proposes une défense différente. Il accepte de tenter le pari.', 'Dans les dernières secondes, le jeune joueur intercepte une passe. Tu pourrais tirer, mais tu lui rends le ballon. Il marque son premier panier décisif.'),
('Le panier sans filet', 'Le panier de ton quartier est cassé. Un promoteur veut transformer le terrain en parking. Les enfants te demandent de trouver une solution.', 'Tu rencontres une ancienne joueuse qui accepte de vous entraîner. Ensemble, vous organisez un tournoi pour montrer que le terrain appartient à toute une communauté.', 'Le matin du tournoi, personne ne semble venir. Puis une famille arrive, suivie de dizaines de voisins. Même les anciens rivaux apportent des ballons.', 'Vous perdez la finale, mais les habitants obtiennent un rendez-vous avec la mairie. Quelques mois plus tard, le terrain rénové accueille son premier entraînement.'),
('Le numéro effacé', 'Ton maillot disparaît avant la sélection régionale. Tu crois que ton rival te joue un mauvais tour. Pourtant, il te propose immédiatement son maillot de secours.', 'Tu découvres que le responsable du matériel a simplement mélangé les sacs. Tu réalises que tu as accusé ton rival sans aucune preuve.', 'Pendant la sélection, ton rival se retrouve coincé entre deux défenseurs. Tu changes de direction et lui offres une solution de passe. Le jeu devient soudain plus simple.', 'Le recruteur vous choisit tous les deux. Dans le vestiaire, tu présentes tes excuses. Ton rival sourit et te propose de revenir vous entraîner ensemble demain.'),
('La finale sous la pluie', 'Ton équipe doit jouer une finale en extérieur. La pluie commence et le ballon devient difficile à contrôler. Ton capitaine veut absolument continuer comme prévu.', 'Tu proposes de ralentir le jeu et de privilégier les passes courtes. Le coach te demande de montrer aux autres comment vous déplacer sans perdre vos appuis.', 'À deux minutes de la fin, vous êtes toujours derrière. Un coéquipier rate un tir facile et baisse la tête. Tu lui rappelles que le match continue.', 'Sur la dernière possession, ce même joueur trouve un partenaire démarqué. Le panier vous donne la victoire. Tu comprends que la confiance vaut parfois plus que le talent.')]
title,a,b,c,e=R.choice(plots)
scenes=[('room',f'{title}. Tu incarnes {name}, numéro {num}. Ce soir, tu vas devoir choisir entre ta propre gloire et le destin de ton équipe.'),('street',a),('court',b),('room','Le soir, tu notes trois objectifs dans ton carnet. Écouter les autres, garder ton calme et ne jamais abandonner un coéquipier. Demain, tu veux transformer ces mots en actes.'),('arena',c),('arena',e),('court','Après le match, tu restes quelques minutes sur le terrain. Les gradins se vident et tu repenses à tout ce que tu as appris. Le score ne raconte pas toute ton histoire.'),('street',f'Le lendemain, {name} revient sur le terrain. Rien ne ressemble plus à la veille. Et toi, quel choix aurais-tu fait à sa place ?')]
def background(kind):
 im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im); rng=random.Random(42)
 for y in range(H):
  k=y/H; d.line((0,y,W,y),fill=(int(19+30*k),int(28+30*k),int(53+25*k)))
 if kind=='room':
  d.rectangle((0,285,W,H),fill='#694b50'); d.rectangle((15,105,110,245),fill='#172a46',outline='#9b8794',width=5)
  for i in range(22):
   x=rng.randrange(22,103); y=rng.randrange(112,238); d.point((x,y),fill='#f8d9a0')
  d.line((62,108,62,242),fill='#9b8794',width=4); d.line((18,175,107,175),fill='#9b8794',width=4)
  d.rectangle((155,220,255,325),fill='#302a42'); d.rectangle((155,220,255,280),fill='#8b779d'); d.rectangle((160,224,190,245),fill='#e1d5c5'); d.rectangle((155,280,255,290),fill='#c0a4a2')
  d.rectangle((18,265,98,272),fill='#d4a67a'); d.rectangle((22,272,28,340),fill='#493b43'); d.rectangle((86,272,92,340),fill='#493b43'); d.rectangle((40,246,75,265),fill='#dfd5b8'); d.line((57,247,57,265),fill='#8a7772')
  for y in range(300,H,17): d.line((0,y,W,y),fill='#503b48')
 else:
  if kind=='street':
   for x in range(-5,W,39):
    h=rng.randrange(85,165); d.rectangle((x,250-h,x+35,250),fill=rng.choice(['#39465c','#4c4d68','#35374e']));
    for yy in range(260-h,240,18):
     for xx in range(x+5,x+30,10): d.rectangle((xx,yy,xx+4,yy+7),fill=rng.choice(['#f4c87c','#202c45']))
  else:
   for y in range(120,250,20):
    d.rectangle((0,y,W,y+18),fill='#35435d');
    for x in range(5,W,12):
     col=rng.choice(['#b7a08d','#527b96','#a65f68','#27364e']); d.rectangle((x,y+2,x+5,y+7),fill=col); d.rectangle((x-2,y+8,x+7,y+15),fill=col)
   d.rectangle((86,72,184,115),fill='#10182c',outline='#647b98',width=2); d.text((135,92),'48 : 49',font=f(16),anchor='mm',fill='#ffca65')
  d.rectangle((0,265,W,H),fill='#b98151' if kind!='street' else '#566775')
  for y in range(275,H,14):
   d.line((0,y,W,y),fill='#926344' if kind!='street' else '#455563');
   for x in range((y%3)*15,W,48): d.line((x,y,x,y+14),fill='#926344' if kind!='street' else '#455563')
  d.line((0,310,W,310),fill='#f3d7a0',width=2); d.ellipse((62,290,208,405),outline='#f3d7a0',width=2); d.rectangle((170,265,269,350),outline='#f3d7a0',width=2)
  d.rectangle((239,170,245,300),fill='#62758a'); d.rectangle((195,163,253,200),fill='#c9d9d9',outline='#f5eee1',width=3); d.rectangle((210,178,237,196),outline='#c76550',width=2); d.ellipse((207,198,239,205),outline='#f77b40',width=3)
  for x in range(209,240,6): d.line((x,204,222+(x-222)//2,219),fill='#e3d9c6')
 # Fine surface details, lighting and foreground props.
 for i in range(420):
  x=rng.randrange(W); y=rng.randrange(290,H); d.point((x,y),fill=rng.choice(['#927052','#735c51','#b69a78']) if kind!='room' else '#77595b')
 if kind=='room':
  d.rectangle((120,100,164,155),fill='#292c42',outline='#c4a17c',width=3); d.ellipse((130,110,154,134),fill='#d88b45',outline='#704832',width=2); d.line((130,122,154,122),fill='#704832'); d.rectangle((126,141,158,145),fill='#d9c4a0')
  for x in range(170,250,12): d.line((x,250,x,278),fill='#75668e')
 else:
  for x in range(8,W,44):
   d.rectangle((x,58,x+28,62),fill='#e5d5a4'); d.rectangle((x+3,63,x+25,65),fill='#8a8790')
 return im

def player(d,x,y,t,action,col,face,number):
 x=int(x); y=int(y); bob=int(2*math.sin(t*9)); y+=bob; stride=int(7*math.sin(t*9)) if action!='idle' else 0
 d.ellipse((x-20,y-5,x+20,y+5),fill='#423c46'); dark='#222b40'
 for dx,s in [(-9,stride),(8,-stride)]:
  d.line((x+dx,y-28,x+dx+s,y-7),fill=dark,width=10); d.line((x+dx,y-27,x+dx+s,y-9),fill=face,width=6); d.rectangle((x+dx+s-5,y-8,x+dx+s+7,y-2),fill='#e8e3d5'); d.line((x+dx+s-5,y-2,x+dx+s+7,y-2),fill=dark,width=2)
 d.polygon([(x-17,y-62),(x+16,y-62),(x+13,y-32),(x-13,y-32)],fill=col,outline=dark,width=2); d.rectangle((x-13,y-34,x+13,y-23),fill=dark); d.line((x-10,y-33,x-10,y-24),fill=col,width=3); d.line((x-15,y-59,x-12,y-35),fill='#f2d9b5',width=2); d.line((x+13,y-59,x+10,y-35),fill='#30394d',width=2); d.text((x,y-47),str(number),font=f(12),anchor='mm',fill='white')
 for dx in [-1,1]:
  end=(x+dx*25,y-50 if action=='shoot' else y-37+dx*stride); d.line((x+dx*15,y-59,*end),fill=dark,width=10); d.line((x+dx*15,y-59,*end),fill=face,width=6)
 d.rectangle((x-5,y-70,x+5,y-60),fill=face); d.rounded_rectangle((x-12,y-90,x+12,y-66),radius=4,fill=face,outline=dark,width=2); d.rectangle((x-12,y-90,x+12,y-83),fill=dark); d.line((x-9,y-88,x+8,y-88),fill='#495067',width=2); d.line((x-11,y-74,x-11,y-68),fill='#70463f',width=2); d.rectangle((x-14,y-86,x-10,y-76),fill=dark); d.rectangle((x-7,y-79,x-4,y-76),fill=dark); d.rectangle((x+5,y-79,x+8,y-76),fill=dark); d.line((x-3,y-70,x+5,y-70),fill='#70463f',width=2)

def ball(d,x,y):
 x=int(x); y=int(y); d.ellipse((x-7,y-7,x+7,y+7),fill='#e88b36',outline='#55392f',width=2); d.line((x-6,y,x+6,y),fill='#55392f'); d.arc((x-4,y-7,x+4,y+7),0,360,fill='#55392f')

def render(kind,t,dur,words,idx):
 im=backs[kind].copy(); d=ImageDraw.Draw(im); p=t/dur
 # Change framing within each scene, keeping the same character identity.
 shot=min(2,int(p*3)); q=(p*3)%1
 x=55+100*p; y=350
 if kind=='room':
  player(d,135,365,t,'idle',jersey,skin,num)
  d.rectangle((25,300,65,324),fill='#263349',outline='#b9a17e'); d.text((45,312),'PLAN',font=f(9),anchor='mm',fill='#e8d6ae')
 else:
  player(d,195,325,t,'run' if idx%2 else 'idle','#527caa','#d4a07c',12)
  player(d,x,y,t,'shoot' if kind=='arena' and p>.65 else 'run',jersey,skin,num)
  if kind=='arena' and p>.65:
   u=(p-.65)/.35; ball(d,x+20+(223-x-20)*u,y-60-145*u-65*math.sin(math.pi*u))
  else: ball(d,x+25,y-12-32*abs(math.sin(t*5)))
  if kind=='street':
   for j in range(24):
    xx=(j*37+int(t*23))%W; yy=(j*53+int(t*70))%H; d.line((xx,yy,xx-2,yy+5),fill='#8796ac')
 # Close-up, medium and wide shots; preserve crisp pixels.
 zoom=[1.05,1.65,1.22][shot]+0.08*q
 cw=int(W/zoom); ch=int(H/zoom); cx=135 if kind=='room' else int(x+20)
 left=max(0,min(W-cw,cx-cw//2)); top=max(0,min(H-ch,285-ch//2))
 im=im.crop((left,top,left+cw,top+ch)).resize((W,H),Image.Resampling.NEAREST)
 d=ImageDraw.Draw(im)
 # Cinematic letterbox and game HUD, with captions outside the action.
 d.rectangle((0,0,W,65),fill='#101522'); d.rectangle((0,365,W,H),fill='#101522')
 d.text((14,10),'BASKET STORIES',font=f(10),fill='#f4b85a'); d.text((256,10),f'CH. {idx+1:02d}',font=f(10),anchor='ra',fill='#a4b6cb')
 d.text((14,26),f'{name.upper()}  /  #{num}',font=f(17),fill='#ffffff')
 d.rectangle((14,52,256,55),fill='#34425b'); d.rectangle((14,52,14+int(242*(idx+p)/len(scenes)),55),fill='#f4b85a')
 lines=[]; line=''
 for word in words.upper().split():
  trial=(line+' '+word).strip()
  if f(16).getlength(trial)>238 and line: lines.append(line); line=word
  else: line=trial
 if line: lines.append(line)
 for j,line in enumerate(lines): d.text((135,380+j*20),line,font=f(16),anchor='mt',fill='#ffd56c' if j==0 else '#ffffff',stroke_width=1,stroke_fill='#101522')
 d.text((135,467),'FICTION ORIGINALE',font=f(8),anchor='mm',fill='#a4b6cb')
 return im
backs={k:background(k) for k,_ in scenes}
if os.getenv('PREVIEW_ONLY')=='1':
 for i,(kind,script) in enumerate(scenes):
  render(kind,4,10,'Une décision change tout.',i).resize((540,960),Image.Resampling.NEAREST).save(OUT/f'preview-{i}.png')
 raise SystemExit(0)
voice=shutil.which('espeak-ng') or shutil.which('espeak')
def run(args): sp.run(args,check=True)
def duration(path): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
def phrases(text):
 words=text.replace(" ?","?").replace(" !","!").replace(" :",":").split(); groups=[]
 while words:
  n=min(6,len(words));
  if len(words)==n+1: n+=1
  group=words[:n]; words=words[n:]; groups.append(' '.join(group))
 return groups
async def neural(text,path):
 import edge_tts
 await edge_tts.Communicate(text,'fr-FR-HenriNeural',rate='+0%').save(str(path))
# Each phrase is synthesized separately, giving measured caption boundaries.
with tempfile.TemporaryDirectory() as tmp:
 tmp=pathlib.Path(tmp); tracks=[]; timings=[]; mode='neural' if os.getenv('OFFLINE_VOICE')!='1' else 'offline'
 for i,(kind,script) in enumerate(scenes):
  chunks=phrases(script); paths=[]; times=[]
  for j,chunk in enumerate(chunks):
   wav=tmp/f'{i}_{j}.wav'; mp3=wav.with_suffix('.mp3')
   if mode=='neural':
    try:
     asyncio.run(asyncio.wait_for(neural(chunk,mp3),timeout=15))
     run(['ffmpeg','-loglevel','error','-y','-i',str(mp3),'-ar','24000','-ac','1',str(wav)])
    except Exception as exc:
     print('Neural voice unavailable; using offline voice:',exc); mode='offline'
   if mode=='offline':
    run([voice,'-v','fr','-s','155','-w',str(wav),chunk]); run(['ffmpeg','-loglevel','error','-y','-i',str(wav),'-ar','24000','-ac','1',str(tmp/'convert.wav')]); (tmp/'convert.wav').replace(wav)
   paths.append(wav); times.append(duration(wav))
  tracks.append(paths); timings.append(times)
 total=sum(map(sum,timings)); target=max(67,min(87,total)); speed=total/target
 clips=[]
 for i,(kind,script) in enumerate(scenes):
  lst=tmp/'audio.txt'; lst.write_text(''.join(f"file '{x}'\n" for x in tracks[i])); wav=tmp/f'scene{i}.wav'
  run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(lst),'-af',f'atempo={speed:.8f}','-ar','24000',str(wav)])
  dur=duration(wav); chunks=phrases(script); ends=[]; accum=0
  for v in timings[i]: accum+=v; ends.append(accum/sum(timings[i])*dur)
  clip=tmp/f'clip{i}.mp4'; clips.append(clip)
  proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i',str(wav),'-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest',str(clip)],stdin=sp.PIPE)
  import bisect
  for n in range(math.ceil(dur*FPS)):
   t=n/FPS; idx=min(len(chunks)-1,bisect.bisect_right(ends,t)); proc.stdin.write(render(kind,t,dur,chunks[idx],i).tobytes())
  proc.stdin.close()
  if proc.wait(): raise RuntimeError('Video encoding failed')
 lst=tmp/'clips.txt'; lst.write_text(''.join(f"file '{x}'\n" for x in clips)); run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy','-movflags','+faststart',str(OUT/'story.mp4')])
 actual=duration(OUT/'story.mp4'); assert 65<=actual<=90, actual
 (OUT/'caption.txt').write_text(title+' | Fiction originale\n#basket #pixelart #histoire #fiction\n\n'+'\n'.join(s for _,s in scenes),encoding='utf-8')
 print(f'Finished: {actual:.2f}s, 30 FPS, voice mode at end: {mode}')
