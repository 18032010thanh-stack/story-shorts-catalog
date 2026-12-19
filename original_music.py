buf=np.zeros((math.ceil(t+2)*rate,2),np.float32);rng=np.random.default_rng(1341)
def sound(start,midi,dur,level,kind,pan=0):
    i=int(start*rate);n=int(rate*dur)
    if i<0 or i+n>len(buf):return
    a=np.arange(n)/rate
    theta=2*np.pi*440*2**((midi-69)/12)*a
    if kind=='pluck':y=(np.sin(theta)+.4*np.sin(theta*2.004)+.21*np.sin(theta*3))*np.exp(-a*9)
    if kind=='bass':y=(np.sin(theta)+.28*np.sin(theta*2))*np.exp(-a*5)
    if kind=='bell':y=(np.sin(theta)+.36*np.sin(theta*3.01)*np.exp(-a*6)+.18*np.sin(theta*4.15))*np.exp(-a*4.5)
    if kind=='reed':y=(np.sin(theta+.16*np.sin(31*a))+.23*np.sin(3*theta)+.09*np.sin(5*theta))*np.exp(-a*2.2)
    if kind=='tick':y=(rng.normal(size=n)*.44+np.sin(theta))*np.exp(-a*46)
    if kind=='brush':y=np.diff(rng.normal(size=n+1))*.28*np.exp(-a*21)
    if kind=='drum':y=np.sin(2*np.pi*(64*a+2.8*(1-np.exp(-a*42))))*np.exp(-a*17)
    y*=np.clip(a/(.029 if kind=='reed' else .004),0,1)*np.clip((dur-a)/.045,0,1)*level
    buf[i:i+n,0]+=y*np.sqrt(1-pan);buf[i:i+n,1]+=y*np.sqrt(1+pan)
def motif(at,count=3):
    for j,p in enumerate((74,81,77)[:count]):sound(at+j*.27,p,.81,.108,'bell',.14*(j-1))
for j,(begin,name) in enumerate(chapters):
    end=chapters[j+1][0] if j+1<len(chapters) else t
    beat=60/[88,104,112,124,132,98,116,128,145,93,106][j]
    if j==0:continue
    banks=[[(50,53,57),(43,50,58),(45,52,61),(50,53,57)],[(53,57,60),(48,52,55),(50,53,57),(46,53,62)],[(50,53,57),(49,52,57),(48,53,57),(47,50,55),(46,50,53),(43,50,58),(45,52,55),(45,52,61)]]
    bank=banks[[0,1,0,2,2,0,0,1,2,0,1][j]]
    for bar,at in enumerate(np.arange(begin+.19,end-1.25,4*beat)):
        root,third,fifth=bank[bar%len(bank)]
        def put(q,p,d,v,k,pan=0):
            when=at+beat*q
            if when+d<end-.16:sound(when,p,d,v,k,pan)
        put(0,root-12,.57,.105,'bass')
        put(2,root-5 if bar%4!=3 else root-12,.47,.081,'bass')
        for b in (1,3):
            put(b,third+12,.32,.044,'pluck',-.37)
            put(b+.02,fifth+12,.32,.038,'pluck',.32)
        if j in [3,4,7,8]:
            for b in (0,2):put(b,0,.22,.06,'drum')
            for b in (.56,1.56,2.56,3.56):put(b,0,.14,.052,'brush',.3)
        if j in (2,6,8,9):
            for b in range(4):put(b,74+5*(b%2),.11,.027,'tick',.3*(-1)**b)
        if bar%4==1:
            for k,p in enumerate([fifth+12,third+12,root+12,third+12]):
                put([0,.65,1.5,2.5][k],p,.44,.041,'reed',-.12)
        if bar%4==3:
            for k,p in enumerate([root+12,third+12,fifth+12]):put(2+k*.5,p,.35,.044,'pluck',.22)
for key in ['PACIFIC','twice.','colour yellow','took ownership','whole address','Poland. Put','Hold...']:
    idx=int((cues[key]-.16)*rate);length=int(rate*(1.24 if key!='Poland. Put' else 9))
    a=np.arange(len(buf[idx:idx+length]))/rate
    buf[idx:idx+length]*=(1-np.clip(np.minimum(a,length/rate-a)/.07,0,1))[:,None]
for i in [2,4,6,8,10]:motif(chapters[i][0]+.2)
motif(cues['Hold...']-.91,2)
motif(cues['still printing']+.02)
for delay,gain in [(.057,.13),(.113,.086),(.206,.065)]:
    lag=int(delay*rate);buf[lag:]+=gain*buf[:-lag,::-1]
