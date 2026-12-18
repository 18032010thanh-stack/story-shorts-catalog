import os
if os.getenv('GITHUB_ACTIONS')!='true' or os.getenv('RUNNER_ENVIRONMENT')!='github-hosted':
 raise SystemExit('GitHub-hosted Actions runner required')
"""Original instrumental underscore and synchronized cartoon Foley. No speech samples."""
from timeline import *
import numpy as np, scipy.signal as sig, soundfile as sf
from math import pi
R=48000
def tm(d):return np.arange(round(d*R))/R
def put(at,y,pan=0,music=False):
 track=band if music else foley
 i=round(at*R)
 if i<0:y=y[-i:];i=0
 if i>=len(track):return
 y=y[:len(track)-i]
 track[i:i+len(y)] += y[:,None]*np.sqrt([1-pan,1+pan])
def fizz(x,lo,hi):
 return sig.sosfilt(sig.butter(2,[lo,hi],fs=R,btype='bandpass',output='sos'),rng.normal(size=len(x)))
def note(at,n,amp=.06,d=.4,pan=0,inst='wood',music=True):
 x=tm(d);hz=440*2**((n-69)/12)
 a=2*pi*hz*x
 body=np.sin(a)+.28*np.sin(a*2.004)+.14*np.sin(a*3.018)
 env=(1-np.exp(-600*x))*np.exp(-5*x/d)
 if inst=='wood':body+=.44*np.sin(a*4.04)*np.exp(-39*x)
 if inst=='bell':body=np.sin(a+1.1*np.sin(2.01*a)*np.exp(-17*x))+.26*np.sin(a*2.006)
 if inst=='bass':body=np.sin(a+.31*np.sin(a)*np.exp(-10*x))+.3*np.sin(2*a)+.06*np.sin(3*a)
 if inst=='reed':
  body=(body+.24*np.sin(3*a)+.13*np.sin(4*a)+.1*np.sin(5*a))*.62
  env=(1-np.exp(-45*x))*np.sin(pi*x/d)**.62
 if inst=='pad':
  body=.45*(np.sin(a)+np.sin(a*.997));env=np.sin(pi*x/d)**1.3
 if inst=='string':body=.8*np.sin(a+.43*np.sin(29*x))+.17*np.sin(3*a)+.28*np.sin(a*2.02)
 y=body*env*amp
 put(at,y,pan,music);put(at+.112,y*.105,-pan,music)
def swoosh(at,d=.24,vol=.16,pan=0):
 x=tm(d);put(at,vol*fizz(x,190,2750)*np.sin(pi*x/d)**2.5,pan)
def pitch(at,f,h,d=.22,vol=.11,pan=0):
 x=tm(d);y=2*pi*(f*x+(h-f)*x*x/(2*d))
 put(at,vol*np.sin(pi*x/d)**1.5*(np.sin(y)+.17*np.sin(2*y)),pan)
def pop(at,f=400,vol=.13,pan=0):
 x=tm(.17);put(at,vol*np.sin(2*pi*f*(x+.055*np.exp(-16*x)))*np.sin(pi*x/.17)**.57*np.exp(-13*x),pan)
def whack(at,amp=.26):
 x=tm(.48);put(at,amp*(np.sin(2*pi*(51*x+3*(1-np.exp(-49*x))))+.54*fizz(x,80,2400))*np.exp(-11*x))
def sparkle(at,n=81):
 for j,v in enumerate([0,4,7,12]):note(at+j*.069,n+v,.051,.54,j*.2-.3,'bell',False)
def music(i):
 # Each location gets a new arrangement of the border's rising four-note theme.
 key=[2,7,4,0,5,2,-2,3,5,-1,7,2][i]
 inst=['wood','string','bell','wood','reed','bell','string','wood','pad','wood','bell','string'][i]
 step=[.5,.4,.625,.5,.5,.5,.4,.625,.625,.4,.5,.5][i]
 chords=[[48,52,55,59],[45,48,52,55],[41,45,48,52],[43,47,50,53],[50,53,57,60],[40,43,47,50]]
 prog=[[0,1,2,3],[1,4,3,0],[2,0,4,3],[0,5,4,3],[4,3,0,1],[1,5,2,3],[0,2,1,3],[2,0,3,1],[1,5,2,0],[1,2,4,3],[0,1,4,3],[2,3,1,0]][i]
 if config['slug']=='santa-offline':
  key+=3;inst='bell' if i%3!=1 else 'string'
  prog=prog[1:]+prog[:1]
 if config['slug']=='shark-alibi':
  key-=3;inst=['reed','wood','pad','string'][i%4]
  prog=prog[::-1]
 if config['slug']=='pizza-press':
  key+=1;inst=['wood','string','reed','bell'][(i+1)%4]
  prog=prog[2:]+prog[:2]
 if config['slug']=='mug-duty':
  key-=2;inst=['reed','bell','string','wood'][i%4]
  prog=[prog[2],prog[1],prog[3],prog[0]]
 if config['slug']=='lost-garage':
  key+=2;inst=['pad','bell','string','wood'][(i+2)%4]
  prog=[prog[3],prog[0],prog[2],prog[1]]
 if config['slug']=='tiny-chip':
  key-=1;inst=['bell','reed','wood','pad'][i%4]
  prog=prog[:1]+prog[1:][::-1]
 if config['slug']=='war-twice':
  key=[-3,-3,0,-2,-5,-2,-3,-5,0,-3,-2,2][i]
  inst=['string','reed','pad','wood','string','pad','wood','string','reed','pad','string','pad'][i]
  step=[.5,.5,.625,.4,.625,.5,.5,.625,.4,.625,.5,.625][i]
  if i<11:
   chords=[[45,48,52,59],[41,45,48,52],[38,45,50,53],[40,47,50,56],[43,46,50,53],[40,43,47,50]]
 bars=round(40/(4*step))
 for b in range(bars):
  base=b*4*step
  ix=prog[b%4] if b<bars-1 else 0
  ch=[n+key for n in chords[ix]]
  soft=i==8;last=b==bars-1;calm=soft or i in [2,7,11]
  for j in range(4):
   at=base+j*step
   if last and j>=2:continue
   if j%2==0:
    note(at,ch[0]-12+(7 if j and not last else 0),.059,.83 if calm else .62,-.07,'bass')
    if not soft:
     x=tm(.16);put(at,.066*np.sin(2*pi*(56*x+3*(1-np.exp(-39*x))))*np.exp(-26*x),0,True)
   if j%2 and not soft:
    x=tm(.12);put(at,.027*fizz(x,1450,7500)*np.exp(-36*x),-.21,True)
    for h,n in enumerate(ch[1:]):note(at+h*.011,n+12,.016,.27,.21*h-.28,'reed' if i in [3,4] else 'string')
   if not calm:
    for div in [0,.5]:
     x=tm(.07);put(at+step*div,.022*fizz(x,6700,14000)*np.exp(-61*x),.33,True)
   if j==0 and (calm or b%4==3):
    for h,n in enumerate(ch[1:]):note(at,n+12,.013,step*4-.02,h*.38-.44,'pad')
  motif=[[0,1,2,3,2],[2,1,0,2,1],[0,2,3,2,0],[3,2,1,0,2]][(b//2+i)%4]
  pattern=([0,.75,1.5,2.5,3.25] if not calm else [0,1,2,2.5,3]) if b%2==0 else [0,1.5,3]
  if b%5==3:pattern=[.5,2.5]
  if last:pattern=[0,.33,.67,1]
  for j,off in enumerate(pattern):
   pitch0=ch[motif[j]]+12+(12 if b%4 in [0,1] or last else 0)
   if last:pitch0=ch[[0,1,2,0][j]]+24+(12 if j==3 else 0)
   note(base+step*off,pitch0,.035 if inst!='pad' else .051,step*(1.6 if calm else .94),.22*np.sin(b+j),inst)
def sound(i,q):
 n=q['prop'];v=q['view'];m=q['mood'];a=q['start']/F-40*i;d=(q['stop']-q['start'])/F
 if v!='item' and m in ('!','+','?'):
  swoosh(a+.09,.27,.048)
  pop(a+.535,175,.066)
 if n=='standdown' or q.get('hand')=='lowergun':
  swoosh(a+.42*d,.34,.072);whack(a+.78*d,.064)
 if n in ('bell','chime'):
  for offset in ([.16,.38] if n=='chime' else [.27]):
   for h,vol in [(72,.102),(84,.043),(91,.026)]:note(a+d*offset,h,vol,1.2,.07,'bell',False)
  if n=='chime':pitch(a+.65*d,870,1360,.14,.054)
 if n in ('radar','ghost','sos','clear'):
  for j in range(1 if n=='clear' else 3):pitch(a+.24+.46*j,786,786,.118,.048)
 if n=='hotline':
  for j in range(2):
   for f in [425,480]:pitch(a+.18+.24*j,f,f,.21,.045)
 if n in ('dead','live','replay'):
  x=tm(.32);put(a+.2*d,.046*fizz(x,1400,4600)*np.sin(pi*x/.32)**2)
 if n in ('attack','war'):
  for j in range(3):
   whack(a+.18*d*j+.13,.22)
   x=tm(.89);put(a+.18*d*j+.09,.34*fizz(x,36,173)*np.exp(-3.5*x),.32*(-1)**j)
 if n=='siren':
  pitch(a+.04,333,650,.78,.054);pitch(a+.82,650,333,.75,.05)
 if n=='cello':
  note(a+.2,45,.105,1.29,.06,'string',False)
 if n in ('nighttrain','homeward'):
  for j in range(8):whack(a+.21+j*.1*d,.054)
  for h in [57,61]:note(a+.35*d,h,.075,.96,-.4,'reed',False)
 if n in ('rescue','safe','dove','agreed'):sparkle(a+.18*d,71)
 if n in ('paperbird','papers','signed','flagzoom'):swoosh(a+.38*d,.22,.108)
 if v=='item' or v=='chase':swoosh(a-.075,.22,.123)
 if m=='!':whack(a+.025,.17)
 if m=='?' and q['k']%2:pop(a+.13,620,.115)
 if m=='+' and q['k']%3==1:note(a+.16,79,.04,.4,.25,'wood',False)
 if n in ('chip','wafer','lens','badsquare','maskplate','diegrid'):
  for j in range(3):note(a+d*(.18+.21*j),78+j*4,.047,.25,.22*(j-1),'bell',False)
 if n in ('layers','shifted','crumb'):swoosh(a+.21*d,.24,.18)
 if n in ('misplaced','rightpin','savedpin','four','bounce'):
  for j in range(2):pitch(a+d*(.14+.35*j),710,450 if n=='misplaced' else 990,.15,.054)
 if n in ('duty','report'):whack(a+.5*d,.17)
 if n in ('nine','eleven','landed','math9','mug','nohandle'):
  note(a+.31*d,78,.09,.42,.1,'bell',False)
 if n in ('million','coupon','bid','bank','print','flat','twenty'):
  for j,h in enumerate((71,78)):note(a+d*(.21+.21*j),h,.07,.38,.22*(-1)**j,'bell',False)
 if n in ('oven','oven2'):sparkle(a+.6*d,83)
 if n in ('shark','jaw','wetwire','anchor','sandline'):
  for j in range(4):pop(a+d*(.16+.18*j),230+120*j,.095,.2*(-1)**j)
 if n=='buffer':
  for j in range(3):pitch(a+d*(.11+.23*j),400,510,.12,.05)
 if n in ('detour','routes','fiber','armor','satellite','beam'):pitch(a+.16*d,340,1100,.26,.071)
 if n in ('sleigh','shaking','flying','happy','starblue'):
  for j,h in enumerate((83,90,95)):note(a+d*(.21+.18*j),h,.06,.54,(-1)**j*.32,'bell',False)
 if n in ('pup','antlers','nibbled','tracks'):
  for j in range(3):pop(a+d*(.21+.16*j),410+125*j,.109)
 if n=='offline':pitch(a+.25*d,690,204,.42,.085)
 if n in ('torn','gift','reverse','envelope'):swoosh(a+.2*d,.34,.13)
 if n in ('toast','burnt','printer','bill','double'):
  pitch(a+.15*d,160,930,.36,.11);pop(a+.49*d,650,.14)
 if n in ('scan','paid','error','forms'):
  pitch(a+.45*d,830,210 if n=='error' else 1370,.14,.08)
 if n in ('fee','coins','cost','save','split','usgdp','cngdp','g20gdp','rub','rate','bots'):
  for j in (0,1):note(a+d*(.24+.25*j),76+j*5,.065,.27,.2*j,'wood',False)
 if n in ('stock','crate','factory'):whack(a+.43*d,.15)
 if n in ('tanker','fuel'):pitch(a+.24*d,138,81,.54,.095)
 if n in ['dust','wake','nod','whiskers','case','shift','dots','queue','loop','knot','curve','rope']:
  for j in range(3 if v=='item' else 1):pop(a+d*(.28+.18*j),260+125*j,.16,-.32+.3*j)
 if n in ['cheers','postcard','open','restore','wake','tag','picture','hug','doze']:sparkle(a+.31)
 if n in ['net','snag','escape','flip','rush','sail','elastic','run','train','ship','draw']:
  swoosh(a+.29*d,.42,.32,-.31);swoosh(a+.44*d,.32,.24,.37)
 if n in ['run','snag','whiskers','stretch','stretch2','elastic','tip','escape','knot','open'] and v in ['item','chase']:
  for j in range(3):pitch(a+d*(.27+.12*j),190+70*j,620-95*j,.15,.07,.1*j)
 if n in ['spin','alarm','clock','clockline','phone']:
  for j in range(round(d*2)):
   note(a+.1+j*.46,82+(j%2)*5,.06,.16,.32,'wood',False)
   if n in ['phone','alarm','spin']:note(a+.18+j*.46,90,.048,.21,-.3,'bell',False)
 if n in ['train','rush','rail']:
  for j in range(10):
   at=a+.16*d+j*.064*d
   x=tm(.125);put(at,.07*fizz(x,500,3400)*np.exp(-32*x),-.65+.13*j)
  if n!='rail':
   for j in [0,5]:pitch(a+.24*d,660*2**(j/12),490*2**(j/12),d*.39,.056)
 if n in ['surf','splash','wave','boat','sail','spray','ship']:
  x=tm(d);put(a,.091*fizz(x,300,5900)*np.sin(pi*x/d)**2)
  for j in range(6):pop(a+d*(.34+.053*j),470+86*j,.12,.57-.16*j)
 if n in ['bucket','tea','tape','ticket','blank','hat','pencil','spoon','shade','calendar']:
  note(a+.13,72,.052,.33,-.22,'wood',False);note(a+.22,79,.04,.26,.29,'wood',False)
 if n=='draw':
  for j in range(15):pop(a+.22+j*d*.05,400+j*24,.13,-.7+.09*j)
 if n in ['press','undo','remote','battery','stamps','gears']:
  pop(a+.24*d,350,.16);note(a+.36*d,78,.042,.24,.24,'bell',False)
 if n in ['stuck','overload','signal']:
  for j in range(3):pitch(a+.18+.22*j,640,305,.13,.068,.2*j-.2)
 if n in ['timer','watch','echo','half']:
  for j in range(3):note(a+.14+.26*d*j,78-j,.05,.19,-.18,'wood',False)
 if n in ['launch','drop','cable']:
  swoosh(a+.16*d,.63*d,.28);pitch(a+.26*d,200 if n=='launch' else 790,890 if n=='launch' else 170,.44*d,.072)
 if n in ['globe','lights','relay','party','dawn']:sparkle(a+.12,78 if i%2 else 81)
 if n in ['grapes','dumplings','noodles','slice']:
  for j in range(5):pop(a+.21*d+.12*d*j,310+98*j,.108,-.3+.15*j)
 if n=='gong':
  for j in [38,50,57,67,70]:note(a+.31,j,.065,d*.82,.12,'bell',False)
 if n in ['party','fireworks']:
  for j in range(5):
   x=tm(.62);put(a+.17*d*j+.13,.16*fizz(x,170,5300)*np.exp(-6*x),.28*(-1)**j)
   whack(a+.17*d*j+.13,.13)
def render(i):
 global band,foley,rng
 rng=np.random.default_rng(161+i)
 band=np.zeros((R*40,2),dtype='float32');foley=band.copy()
 music(i)
 for q in scenes[i]['shots']:sound(i,q)
 for start,end,c,e,msg in cues():
  a=start/F-40*i;d=(end-start)/F
  if 0<=a<40:
   band[round(a*R):round((a+d)*R)]*=.77
 for mix in [band,foley]:
  mix[:2400]*=np.linspace(0,1,2400)[:,None];mix[-9600:]*=np.linspace(1,0,9600)[:,None]
 return np.tanh(1.52*(band+foley))
if __name__=='__main__':
 Path('build').mkdir(exist_ok=True)
 with sf.SoundFile('build/bed.wav','w',R,2,subtype='PCM_16') as f:
  for i in range(len(scenes)):
   y=render(i);f.write(y);print('chapter',i,'peak',round(float(abs(y).max()),3),flush=True)
