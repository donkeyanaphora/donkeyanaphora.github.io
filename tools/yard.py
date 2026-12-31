"""Draws the maples and hammock, the arbor side, and the fence into assets/images/yard."""
import math, random
from png import IMAGES, hx, save

YARD = IMAGES / 'yard'
LEAF={'spring':['d3ee86','aede62','86c94c','64ab3f'],'summer':['8fd05a','62b347','43923a','2f7434'],
      'fall':['ffd257','f79a35','df6426','b03f22'],'winter':['ffffff','eef7fd','d8e8f4','c3d8e8']}
BASE=20   # rows of ground under everything
# ---------- maples + hammock ----------
def maples(s):
    W,H=210,160; g=H-BASE; px={}; wood=set(); tips=[]; r=random.Random(12)
    BK=['8d7a68','6d5b4c','4c3e35']
    def limb(x,y,a,L,w):
        for i in range(int(L)):
            x+=math.cos(a); y-=math.sin(a); a+=r.uniform(-.045,.045)
            X,Y=round(x),round(y); n=max(1,round(w*(1-.25*i/L)))
            for k in range(n):
                p=(X-n//2+k,Y); wood.add(p)
                px[p]=hx(BK[0 if k==0 and n>2 else 2 if k==n-1 and n>1 else 1])
            if w<1.6 and i%5==4: tips.append((X,Y))
        if w<.8 or L<6: tips.append((round(x),round(y))); return
        for d in ((-1,1) if w<3 else (-1,0,1)):
            limb(x,y,a+d*r.uniform(.2,.42),L*r.uniform(.62,.8),w*(.62 if d else .7))
    for bx,lean in ((75,.05),(135,-.05)):
        for i in range(24):                                  # trunk, flared at the foot
            n=6+(3 if i<1 else 2 if i<3 else 0); 
            for k in range(n):
                p=(bx-n//2+k,g-i); wood.add(p); px[p]=hx(BK[0 if k<2 else 1 if k<n-2 else 2])
        for a,L,w in ((2.05,30,3),(1.72,36,3.6),(1.38,35,3.4),(1.05,29,3)):
            limb(bx+(1.57-a)*3,g-22,a+lean,L,w)
    q=random.Random(5)
    if s=='winter':
        for (x,y) in wood:
            if (x,y-1) not in wood and y<g-2 and q.random()<.62: px[x,y]=hx('ffffff')
    else:
        C=LEAF[s]; tips.sort(key=lambda t:-t[1])
        for (x,y) in tips:
            if q.random()>{'spring':.62,'summer':.95,'fall':.68}[s]: continue
            R=q.uniform(2.2,3.4) if s=='spring' else q.uniform(3.2,5.2)
            for dy in range(-6,7):
                for dx in range(-6,7):
                    d=math.hypot(dx,dy*1.15)
                    if d>R or (d>R-1.2 and q.random()<.45): continue
                    v=(dx*.35+dy)/R+q.uniform(-.35,.35)
                    px[x+dx,y+dy]=hx(C[0 if v<-.55 else 1 if v<.05 else 2 if v<.6 else 3])
            if s=='spring' and q.random()<.6:
                for _ in range(3): px[x+q.randint(-2,2),y+q.randint(-3,1)]=hx(q.choice(('ff8fb0','f0648c')))
    # hammock
    x0,x1=79,132; yt=g-25
    for x in range(x0,x1):
        t=(x-x0)/(x1-1-x0); y=yt+round(13*(1-(2*t-1)**2)); 
        if 9<x-x0<x1-x0-10:
            c='fff3d6' if (x//4)%2 else 'e0604a'
            px[x,y-1]=hx('fffaf0' if (x//4)%2 else 'f28a72'); px[x,y]=hx(c); px[x,y+1]=hx(c); px[x,y+2]=hx('b9a98a' if (x//4)%2 else 'a83f30')
            if s=='winter': px[x,y-1]=px[x,y-2]=hx('ffffff')
            if s=='fall' and x%11==3: px[x,y-2]=px[x+1,y-2]=hx('df6426')
        else:
            px[x,y]=hx('f1e4c3')
            if 4<x-x0<x1-x0-5: px[x,y+2]=hx('f1e4c3')
    if s=='fall':
        for _ in range(110):
            x,y=q.randrange(45,165),g+int(q.triangular(-1,13,1)); c=hx(q.choice(LEAF['fall']))
            px[x,y]=c; px[x+1,y]=c
    if s!='winter':
        for bx in (75,135):
            for x in range(bx-6,bx+7):
                if q.random()<.6: px[x,g]=hx({'spring':'78cb4f','summer':'54a63f','fall':'d9b148'}[s])
    else:
        for bx in (75,135):
            for x in range(bx-6,bx+7): px[x,g]=hx('ffffff'); 
    save(YARD/f'maples-{s}.png',{p:c for p,c in px.items() if 0<=p[0]<W and 0<=p[1]<H},W,H)
# ---------- arbor, brick path, pots, shovel, hydrangeas ----------
def arbor(s):
    W,H=84,103; g=H-BASE-13; px={}; q=random.Random(8)
    def rect(x0,y0,x1,y1,c):
        for x in range(x0,x1+1):
            for y in range(y0,y1+1): px[x,y]=hx(c)
    G={'spring':('62b647','78cb4f'),'summer':('439238','54a63f'),'fall':('c49a3d','d9b148'),'winter':('e9f3fb','ffffff')}[s]
    # through the arch: lawn, then low bushes in front of the back fence
    z=random.Random(4)
    HB={'spring':['c4ec7e','8fd058','62ab44','447f38'],'summer':['7cc455','52a042','38813a','28632f'],
        'fall':['f7b84a','de7f33','b85428','863a22'],'winter':['ffffff','6f9c86','4c7a66','365c4d']}[s]
    for x in range(24,48):
        for y in range(g-10,g+1): px[x,y]=hx(G[1] if z.random()<.25 else G[0])
    for cx,cy,R in ((36,g-10,4.5),(31,g-11,5),(41,g-12,5),(26,g-13,6),(46,g-14,6.5)):
        for dx in range(-8,9):
            for dy in range(-8,9):
                x,y=cx+dx,cy+dy
                if 24<=x<=47 and y<=g-8 and math.hypot(dx,dy)<=R+z.uniform(-.5,.3):
                    v=(dx*.4+dy)/R+z.uniform(-.25,.25)
                    px[x,y]=hx(HB[0 if v<-.7 else 1 if v<-.1 else 2 if v<.5 else 3])
    if s in('spring','summer'):
        for x,y in ((26,g-16),(29,g-12),(32,g-14),(43,g-14),(46,g-17),(45,g-12)): px[x,y]=hx('ff9cc4' if s=='spring' else 'fff0f6')
    # brick path: narrow far away, wider near you, bending, with pale edging stones
    for y in range(g-7,H):
        d=y-(g-7); hw=2.6+d*.31; far=max(0,(g-y)/7)
        c=36+5*far**2-2.5*max(0,(y-g)/20)**1.5
        row=int(9*math.log(d+5)); new=int(9*math.log(d+4))!=row
        a,b=round(c-hw),round(c+hw)
        for x in range(a,b+1):
            u=(x-c)/hw*2.4+(row%2)*.5; col=math.floor(u); seam=math.floor(u-2.4/hw)!=col
            tone=('b27c67','a4705b','bd8871')[(col*2+row)%3]
            if d>12 and (new or seam): tone='8d5f4e'
            if x in(a,b) and d>2: tone='e6dfd0' if (y//2)%3 else 'bdb4a2'
            if s=='winter':
                # trodden snow: white at the sides, brick showing down the middle
                if abs(x-c)>hw*.55 or z.random()<.35: tone='ffffff' if z.random()<.7 else 'e6f1fa'
            px[x,y]=hx(tone)
        if s=='fall' and z.random()<.5:
            q0=z.randint(a,b); px[q0,y]=px[q0+1,y]=hx(z.choice(('f79a35','df6426','ffd257')))
    # posts and top
    for x in (21,48):
        rect(x,g-50,x,g+1,'b08a66'); rect(x+1,g-50,x+1,g+1,'94714f'); rect(x+2,g-50,x+2,g+1,'71543a')
    for y in range(g-42,g-2,5):                          # side slats
        for a in (17,52): rect(a,y,a+3,y,'94714f')
    rect(17,g-44,17,g,'7f6044'); rect(55,g-44,55,g,'7f6044')
    rect(11,g-49,61,g-49,'b08a66'); rect(11,g-48,61,g-47,'94714f'); rect(11,g-46,61,g-46,'71543a')
    for x in range(12,61,5): rect(x,g-53,x+1,g-50,'a17c59'); px[x+1,g-50]=hx('71543a'); px[x,g-53]=hx('c09a75')
    for i in range(6): px[24+i,g-40-i+0]=hx('94714f'); px[47-i,g-40-i]=hx('94714f')
    # climbing vine
    C=LEAF[s]
    if s!='winter':
        n={'spring':34,'summer':46,'fall':22}[s]
        spots=[(q.randint(10,62),g-51+q.randint(-3,3)) for _ in range(n)]+[(q.choice((19,20,51,52))+q.randint(-2,2),g-q.randint(8,46)) for _ in range(n)]
        for x,y in spots:
            for dx,dy in ((0,0),(1,0),(0,1),(-1,0),(0,-1)):
                if q.random()<.85: px[x+dx,y+dy]=hx(C[q.choice((1,1,2,3)) if dy>=0 else q.choice((0,1))])
        for x,y in spots[::{'spring':2,'summer':6,'fall':99}[s]]:
            a,b=('ffd9ea','ff8fc0') if s=='spring' else ('ffffff','ffb3cf')
            for dx,dy in ((0,-1),(1,0),(-1,0),(0,1)): px[x+dx,y+dy]=hx(b)
            px[x,y]=hx(a)
    else:
        rect(11,g-50,61,g-50,'ffffff')
        for x in range(12,61,5): rect(x,g-54,x+1,g-54,'ffffff')
    # hydrangea bush by the fence: stems, a leafy mound, then round flower heads
    z=random.Random(6)
    def mound(cx,by,rx,ry,C):
        for dx in range(-rx-1,rx+2):
            for y in range(by-ry-1,by+1):
                d=math.hypot(dx/rx,(by-y)/ry)
                if d<=1+z.uniform(-.13,.06):
                    v=dx/rx*.4-(by-y)/ry*1.2+.45+z.uniform(-.28,.28)
                    px[cx+dx,y]=hx(C[0 if v<-.5 else 1 if v<-.05 else 2 if v<.38 else 3])
    def head(cx,cy,C,R=3.1,cap=False):
        for dx in range(-3,4):
            for dy in range(-3,4):
                if math.hypot(dx,dy*1.12)<=R:
                    v=dx*.5+dy+z.uniform(-.9,.9)
                    px[cx+dx,cy+dy]=hx('ffffff' if cap and dy<=-2 else C[0 if v<-1.3 else 1 if v<1.2 else 2])
    bx=71
    HL={'spring':LEAF['spring'],'summer':['6fb84c','4c9a3c','37803a','28632f'],'fall':['c9b04e','a88f3e','84702f','655324']}
    HF={'spring':('eef7c4','cfe89a','a5cc6c'),'summer':('c9d4ff','9aa8f2','7480d6'),'fall':('e3b98c','c48f62','99663f'),'winter':('dcb48a','bb8a60','8f6442')}[s]
    HF2={'summer':('ecd0ff','c79bee','a072cf')}.get(s,HF)
    spots=[(-7,-10),(0,-15),(7,-11),(-3,-6),(5,-4)]
    for dx,dy in spots:
        for t in range(0,-dy+1): px[round(bx+dx*(t/-dy)**.8),g-t]=hx('7d5f43')
    if s!='winter': mound(bx,g+1,10,{'spring':12,'summer':14,'fall':11}[s],HL[s])
    else: rect(bx-6,g,bx+6,g,'ffffff')
    for n,(dx,dy) in enumerate(spots): head(bx+dx,g+dy,HF2 if n%2 else HF,2.4 if s=='spring' else 2.7 if s=='winter' else 3.1,s=='winter')
    # shovel leaning on the post
    for i in range(27): px[57+i//9,g-24+i]=hx('d9a45c' if i>6 else 'd8402f')
    rect(55,g-27,59,g-27,'d8402f'); px[55,g-26]=px[59,g-26]=hx('d8402f'); rect(56,g-25,58,g-25,'d8402f')
    rect(58,g+2,62,g+5,'5f7183'); rect(59,g+6,61,g+7,'4c5c6c'); rect(58,g+2,58,g+5,'8094a6')
    # pots on the left
    def pot(x,y,w,h,c,d,l):
        rect(x,y,x+w-1,y+1,l)
        for i in range(h): rect(x+1+(i>h//2),y+2+i,x+w-2-(i>h//2),y+2+i,c); px[x+w-2-(i>h//2),y+2+i]=hx(d)
    pot(1,g-2,8,6,'c8693f','9c4b2b','dd8154'); pot(9,g+2,9,6,'efb526','bd8615','ffd04f')
    # what grows in them: tulips, summer flowers, chrysanthemums, then bare twigs under snow
    for cx,by,c1,c2 in ((4,g-3,'ff5f6d','c93a4f'),(13,g+1,'b98cf5','8d5fd0')):
        if s=='spring':
            for dx,h in ((-3,5),(0,8),(3,6)):
                for t in range(h): px[cx+dx,by-t]=hx('4f9a3c')
                for a,b in ((-1,0),(0,0),(1,0),(-1,1),(0,1),(1,1),(-1,2),(1,2)): px[cx+dx+a,by-h-b]=hx(c1 if a<1 else c2)
            for dx in (-2,-1,1,2): px[cx+dx,by]=px[cx+dx,by-1]=hx('6cbf49')
        elif s=='winter':
            for dx,h in ((-2,3),(0,5),(2,4)):
                for t in range(1,h+1): px[cx+dx+(t//3)*(1 if dx>0 else -1 if dx<0 else 0),by-t]=hx('7d5f43')
            rect(cx-3,by,cx+3,by,'ffffff'); rect(cx-2,by-1,cx+1,by-1,'ffffff')
        else:
            F1=(c1,c2) if s=='summer' else (('ffc23d','e08a1e') if cx<9 else ('d9503a','a3302a'))
            mound(cx,by,4,6,['7cc455','52a042','38813a','28632f'] if s=='summer' else ['9aa04a','7b8238','5f682c','4a5224'])
            for dx,dy in ((-3,-2),(0,-5),(3,-3),(-1,-1),(2,0),(-2,-4)) if s=='fall' else ((-3,-3),(0,-6),(3,-3),(0,-2)):
                px[cx+dx,by+dy]=px[cx+dx,by+dy-1]=px[cx+dx-1,by+dy]=hx(F1[0]); px[cx+dx+1,by+dy]=px[cx+dx,by+dy+1]=hx(F1[1])
    if s=='fall':
        for _ in range(45):
            x,y=q.randrange(4,70),g+q.randrange(1,18); px[x,y]=px[x+1,y]=hx(q.choice(C))
    save(YARD/f'arbor-{s}.png',{p:c for p,c in px.items() if 0<=p[0]<W and 0<=p[1]<H},W,H)
def fence(name,snow):
    W,H=48,46; px={}; q=random.Random(3)
    for i in range(0,W,6):
        c=q.choice((('b59a7a','9d8365','7d674f'),('a98f70','927a5e','735e48'),('bda284','a58a6b','836c53')))
        t=1+q.choice((0,0,1))
        for y in range(t,H):
            for k in range(4):
                if y==t and k in(0,3): continue
                px[i+k,y]=hx(c[0] if k==0 else c[2] if k==3 else c[1])
        if snow: px[i+1,t-1]=px[i+2,t-1]=px[i,t]=px[i+3,t]=px[i+1,t]=px[i+2,t]=hx('ffffff')
    for y in (7,8):
        for x in range(W): px.setdefault((x,y),hx('ffffff' if snow and y==7 else '7d674f'))
    save(YARD/name,px,W,H)
for s in LEAF: maples(s); arbor(s)
fence('fence.png',0); fence('fence-winter.png',1)
