"""Draws the grass: the everyday ground.png and one for each season."""
import math, random
from png import IMAGES, hx, save

W, H = 240, 34
PLAIN = ['86d156','6cbf49','58a942','4b983c','418936']
SEASONS = {'spring':['94dd5c','78cb4f','62b647','51a33f','469339'],'summer':['6cbf49','54a63f','439238','377f32','2d6d2d'],
   'fall':['ecca5e','d9b148','c49a3d','ad8535','96702e'],'winter':['ffffff','f6fbff','e9f3fb','dbeaf7','cde0f1']}


def ground(path, COL, SEASON=None):
    r=random.Random(9); px={}
    for x in range(W):
        a=x/W*2*math.pi
        h=25+round(1.8*math.sin(a*2)+1.3*math.sin(a*3+1)+.6*math.sin(a*7))
        for y in range(H-h,H):
            d=y-(H-h); b=0 if d<1 else 1 if d<4 else 2 if d<9 else 3 if d<16 else 4
            if b and r.random()<.10: b=max(1,min(4,b+r.choice((-1,1))))
            px[x,y]=hx(COL[b])
        if r.random()<(0 if SEASON=='winter' else .5):
            for i in range(1,r.choice((1,1,2,2,3))+1): px[x,H-h-i]=hx(COL[r.choice((0,1,1))])
    for _ in range(0 if SEASON=='winter' else 26):                                   # little tufts lower down
        x,y=r.randrange(2,W-3),r.randrange(H-17,H-3)
        for dx,dy in ((0,0),(-1,-1),(1,-1),(0,-1)): px[x+dx,y+dy]=hx(COL[1])
    def surf(x): return min(y for (a,y) in px if a==x)
    q=random.Random(17)
    def flower(x,up,c):
        x%=W; t=surf(x)-up
        for y in range(t,surf(x)+1): px.setdefault((x,y),hx(COL[3]))
        for a,b in ((0,-1),(-1,0),(1,0),(0,1)): px[(x+a)%W,t+b]=hx(c)
        px[x,t]=hx('ffd84a')
    if SEASON=='spring':
        for x in range(9,W,19): flower(x+q.randint(-4,4),q.choice((0,1)),q.choice(('ff8fc0','ffffff','c9a2ff')))
        for _ in range(16):
            x,y=q.randrange(2,W-3),q.randrange(H-18,H-4); px[x,y]=hx(q.choice(('ff8fc0','ffffff')))
    if SEASON=='summer':
        for x in range(W):
            if q.random()<.45:
                for i in range(1,q.randint(3,5)): px.setdefault((x,surf(x)-1),hx(COL[1]))
        for x in range(5,W,13): flower(x+q.randint(-3,3),q.choice((0,1,1)),q.choice(('ff6b57','ffffff','ffb02e','9a86ff')))
    if SEASON=='fall':
        for _ in range(95):
            x,y=q.randrange(W-1),0; y=min(H-2,surf(x)+int(q.random()**2*20)); c=hx(q.choice(('f08a2c','dd5a24','b8321f','ffd04a')))
            px[x,y]=c; px[x+1,y]=c
    save(path, px, W, H)


ground(IMAGES/'ground.png', PLAIN)
for s,c in SEASONS.items(): ground(IMAGES/'seasons'/f'ground-{s}.png', c, s)
