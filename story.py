import os, random, math, shutil, subprocess as sp, pathlib, textwrap, wave
from PIL import Image, ImageDraw, ImageFont
R=random.Random(os.getenv('GITHUB_RUN_ID') or None); OUT=pathlib.Path('output'); OUT.mkdir(exist_ok=True)
W,H=270,480; FPS=15
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(n): return ImageFont.truetype(font,n)
name=R.choice(['Malik','Noah','Sami','Léo','Idris','Hugo']); num=R.randint(4,39); jersey=R.choice(['#e34e55','#38a9be','#9168df']); skin=R.choice(['#b87950','#e4ae80','#86513d'])
plots=[('Le banc des oubliés', 'Le coach te laisse sur le banc depuis trois semaines. Pourtant, tu connais chaque mouvement de tes adversaires.', 'Tu découvres que ton équipe perd toujours le ballon au même endroit. Tu dessines une nouvelle stratégie dans ton carnet.', 'Le capitaine se blesse pendant la finale. Le coach te regarde enfin et te demande de prendre sa place.', 'Au lieu de tenter le tir décisif, tu passes le ballon au joueur oublié dans le coin. Il marque. Toute la salle explose.'),('Le terrain interdit','Le terrain de ton quartier doit fermer. Sans lui, les enfants ne pourront plus jouer après les cours.','Tu organises un tournoi avec tes amis. Chaque soir, tu répares les paniers et tu invites les voisins.','Le jour du tournoi, la pluie menace de tout annuler. Mais les habitants arrivent avec des balais et des serviettes.','Tu perds la finale, mais le quartier gagne son terrain. Le propriétaire accepte de le laisser ouvert grâce au projet collectif.'),('La passe impossible','Tu es le meilleur marqueur de ton équipe, mais personne ne veut jouer avec toi. Tu refuses toujours de passer le ballon.','Un ancien joueur te propose un défi. Pendant une semaine, tu dois créer des occasions sans jamais tirer au panier.','Lors du match suivant, tu repères un coéquipier libre. Pour la première fois, tu comprends ce que voit un meneur.','À la dernière seconde, tu fais une passe derrière le dos. Ton ami marque et te rend le ballon en souriant. Tu as enfin trouvé ton équipe.')]
title,a,b,c,e=R.choice(plots)
scenes=[('room',f'Tu incarnes {name}, numéro {num}. Ton rêve est de devenir un grand joueur de basket. Mais cette saison, tout va changer.'),('street',a),('court',b),('room','Chaque soir, tu repenses à tes erreurs. Tu pourrais abandonner, mais tu choisis de revenir demain. Personne ne peut faire ce travail à ta place.'),('arena',c),('arena',e),('court','Ce jour là, tu comprends que le basket ne se résume pas au score. Ce sont les décisions que tu prends avec les autres qui définissent ton histoire. Et toi, quel choix aurais tu fait ?')]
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
 return im

def player(d,x,y,t,action,col,face,number):
 x=int(x); y=int(y); bob=int(2*math.sin(t*9)); y+=bob; stride=int(7*math.sin(t*9)) if action!='idle' else 0
 d.ellipse((x-20,y-5,x+20,y+5),fill='#423c46'); dark='#222b40'
 for dx,s in [(-9,stride),(8,-stride)]:
  d.line((x+dx,y-28,x+dx+s,y-7),fill=dark,width=10); d.line((x+dx,y-27,x+dx+s,y-9),fill=face,width=6); d.rectangle((x+dx+s-5,y-8,x+dx+s+7,y-2),fill='#e8e3d5'); d.line((x+dx+s-5,y-2,x+dx+s+7,y-2),fill=dark,width=2)
 d.polygon([(x-17,y-62),(x+16,y-62),(x+13,y-32),(x-13,y-32)],fill=col,outline=dark,width=2); d.rectangle((x-13,y-34,x+13,y-23),fill=dark); d.line((x-10,y-33,x-10,y-24),fill=col,width=3); d.text((x,y-47),str(number),font=f(12),anchor='mm',fill='white')
 for dx in [-1,1]:
  end=(x+dx*25,y-50 if action=='shoot' else y-37+dx*stride); d.line((x+dx*15,y-59,*end),fill=dark,width=10); d.line((x+dx*15,y-59,*end),fill=face,width=6)
 d.rectangle((x-5,y-70,x+5,y-60),fill=face); d.rounded_rectangle((x-12,y-90,x+12,y-66),radius=4,fill=face,outline=dark,width=2); d.rectangle((x-12,y-90,x+12,y-83),fill=dark); d.rectangle((x-14,y-86,x-10,y-76),fill=dark); d.rectangle((x-7,y-79,x-4,y-76),fill=dark); d.rectangle((x+5,y-79,x+8,y-76),fill=dark); d.line((x-3,y-70,x+5,y-70),fill='#70463f',width=2)

def ball(d,x,y):
 x=int(x); y=int(y); d.ellipse((x-7,y-7,x+7,y+7),fill='#e88b36',outline='#55392f',width=2); d.line((x-6,y,x+6,y),fill='#55392f'); d.arc((x-4,y-7,x+4,y+7),0,360,fill='#55392f')

def render(kind,t,dur,words,idx):
 im=backs[kind].copy(); d=ImageDraw.Draw(im); p=t/dur; x=55+100*p; y=350
 if kind=='room': player(d,135,365,t,'idle',jersey,skin,num)
 else:
  player(d,195,325,t,'idle','#527caa','#d4a07c',12); player(d,x,y,t,'shoot' if kind=='arena' and p>.65 else 'run',jersey,skin,num)
  if kind=='arena' and p>.65:
   q=(p-.65)/.35; ball(d,x+20+(223-x-20)*q,y-60-145*q-65*math.sin(math.pi*q))
  else: ball(d,x+25,y-12-32*abs(math.sin(t*5)))
 d.rectangle((10,13,260,49),fill='#101a30',outline='#7185a3',width=1); d.text((18,19),f'{name.upper()}  /  #{num}',font=f(12),fill='#f8e6bd'); d.rectangle((18,36,251,41),fill='#34425b'); d.rectangle((18,36,18+int(233*(idx+p)/len(scenes)),41),fill='#6de0b2')
 d.rectangle((12,382,258,453),fill='#101a30',outline='#60718a',width=1)
 for j,line in enumerate(textwrap.wrap(words.upper(),width=22)[:3]): d.text((135,391+j*18),line,font=f(14),anchor='mt',fill='#ffd56c' if j==0 else '#ffffff',stroke_width=1,stroke_fill='#101a30')
 d.text((135,465),'FICTION ORIGINALE',font=f(8),anchor='mm',fill='#e5d6c0'); return im
backs={k:background(k) for k,_ in scenes}
voice=shutil.which('espeak-ng') or shutil.which('espeak')
assert voice
for i,(kind,script) in enumerate(scenes):
 wav=f'voice{i}.wav'; sp.run([voice,'-v','fr','-s','150','-w',wav,script],check=True)
 with wave.open(wav) as w: dur=w.getnframes()/w.getframerate()
 chunks=[' '.join(script.split()[j:j+5]) for j in range(0,len(script.split()),5)]
 proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i',wav,'-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-preset','ultrafast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest',f'clip{i}.mp4'],stdin=sp.PIPE)
 for n in range(math.ceil(dur*FPS)):
  t=n/FPS; proc.stdin.write(render(kind,t,dur,chunks[min(len(chunks)-1,int(t/dur*len(chunks)))],i).tobytes())
 proc.stdin.close(); assert proc.wait()==0
pathlib.Path('clips.txt').write_text(''.join(f"file 'clip{i}.mp4'\n" for i in range(len(scenes))))
sp.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','clips.txt','-c','copy','-movflags','+faststart',str(OUT/'story.mp4')],check=True)
(OUT/'caption.txt').write_text(title+' | Fiction originale\n#basket #pixelart #histoire #fiction\n\n'+'\n'.join(s for _,s in scenes),encoding='utf-8')
