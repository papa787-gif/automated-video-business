 for dx in [-1,1]:
  end=(x+dx*25,y-50 if action=='shoot' else y-37+dx*stride); d.line((x+dx*15,y-59,*end),fill=dark,width=10); d.line((x+dx*15,y-59,*end),fill=face,width=6)
 d.rectangle((x-5,y-70,x+5,y-60),fill=face); d.rounded_rectangle((x-12,y-90,x+12,y-66),radius=4,fill=face,outline=dark,width=2); d.rectangle((x-12,y-90,x+12,y-83),fill=dark); d.line((x-9,y-88,x+8,y-88),fill='#495067',width=2); d.line((x-11,y-74,x-11,y-68),fill='#70463f',width=2); d.rectangle((x-14,y-86,x-10,y-76),fill=dark); d.rectangle((x-7,y-79,x-4,y-76),fill=dark); d.rectangle((x+5,y-79,x+8,y-76),fill=dark); d.line((x-3,y-70,x+5,y-70),fill='#70463f',width=2)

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
 for j,line in enumerate(textwrap.wrap(words.upper(),width=25)[:3]): d.text((135,391+j*18),line,font=f(13),anchor='mt',fill='#ffd56c' if j==0 else '#ffffff',stroke_width=1,stroke_fill='#101a30')
 d.text((135,465),'FICTION ORIGINALE',font=f(8),anchor='mm',fill='#e5d6c0'); return im
backs={k:background(k) for k,_ in scenes}
voice=shutil.which('espeak-ng') or shutil.which('espeak')
def run(args): sp.run(args,check=True)
def duration(path): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
def phrases(text):
 words=text.split(); groups=[]
 while words:
  n=min(6,len(words));
  if len(words)==n+1: n+=1
  group=words[:n]; words=words[n:]; groups.append(' '.join(group))
 return groups
async def neural(text,path):
 import edge_tts
 await edge_tts.Communicate(text,'fr-FR-HenriNeural',rate='-5%').save(str(path))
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
