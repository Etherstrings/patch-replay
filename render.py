"""Optional reconstruction of the silent teaching clip. Requires Pillow, FFmpeg and DejaVu or macOS fonts."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import subprocess
import math
root=Path(__file__).parent
@lru_cache(None)
def font(size,which=0):
 names=[['/System/Library/Fonts/Supplemental/Arial Bold.ttf','DejaVuSans-Bold.ttf'],['/System/Library/Fonts/Supplemental/Arial.ttf','DejaVuSans.ttf'],['/System/Library/Fonts/Menlo.ttc','DejaVuSansMono.ttf']]
 for name in names[which]:
  try:return ImageFont.truetype(name,size)
  except OSError:pass
 raise ValueError('Install DejaVu Sans and DejaVu Sans Mono')
scenes=[
('A real zero disappeared.','A response used zero output tokens. The call log showed a blank.','output_tokens = 0','0 out','—'),
('Reproduce the mismatch.','The same formatting rule passes for 40 and fails for 0.','if (count)  →  show(count)','40 out','—'),
('Separate zero from missing.','A numeric zero is a measurement. Missing usage is unknown.','typeof count === "number"','0 out','no count'),
('Test the fallback, too.','A measured zero must win over a 99 ms fallback.','measured = 0    fallback = 99','0 ms','99 ms'),
('Keep all three cases.','Check a positive value, a zero and a missing field before merging.','40 → 40 out     0 → 0 out     missing → —','3 checks','passed')]
fps=24
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','3','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(root/'zero.mp4')],stdin=subprocess.PIPE)
ink='#103b34';white='#f5f6ef';mint='#bdf98e';muted='#acd3bf'
labels=[('EXPECTED','OLD LOG'),('INPUT 40','INPUT 0'),('INPUT 0','NO FIELD'),('SELECTED','FALLBACK'),('REGRESSION','RESULT')]
for frame in range(fps*25):
 s=frame//(fps*5);p=frame%(fps*5)/(fps*5)
 im=Image.new('RGB',(1280,720),ink);d=ImageDraw.Draw(im)
 def draw(x,y,text,size,color=white,f=0):
  face=font(size,f)
  assert d.textlength(text,font=face)+x<1260
  d.text((x,y),text,fill=color,font=face)
 a,b,c,x,y=scenes[s]
 draw(70,47,'ETH ERSTRINGS'.replace(' ', '')+'    /    PATCH REPLAY',21,mint,2)
 draw(1110,47,'0%d / 05'%(s+1),20,muted,2)
 d.line((70,100,1210,100),fill='#396256',width=2)
 draw(70,130+int(13*(1-min(p*6,1))**3),a,58)
 draw(72,228,b,28,white,1)
 d.rounded_rectangle((70,310,1210,402),radius=12,fill='#092b26')
 disp=c[:int(min(1,p*3)*len(c))]
 draw(96,335,disp+('▌' if disp!=c else ''),29,mint,2)
 for j,(lab,value) in enumerate(zip(labels[s],[x,y])):
  left=70+j*580;top=433+int(10*(1-min(1,p*5))**2)
  d.rounded_rectangle((left,top,left+560,top+150),radius=14,fill='#1d5147')
  draw(left+26,top+21,lab,19,muted,2)
  if p>.15+j*.1:draw(left+26,top+61,value,46,'#ffbc90' if j and s<2 else white)
 draw(70,620,'AgentBus Cockpit  #121' if s<3 else 'Obyflow  #253' if s==3 else 'AgentBus Cockpit  #121    /    Obyflow  #253',20,muted,2)
 draw(942,620,'Illustrative replay',20,muted,2)
 d.rectangle((70,676,1210,682),fill='#396256')
 d.rectangle((70,676,70+1140*(s+p)/5,682),fill=mint)
 proc.stdin.write(im.tobytes())
proc.stdin.close();assert proc.wait()==0
