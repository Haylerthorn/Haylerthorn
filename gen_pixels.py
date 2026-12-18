#!/usr/bin/env python3
"""Generates assets/pixel-sticker-strip.png (1100x180, transparent RGBA).
Uniform 6px pixels, single outline colour (#F5A9B8), white die-cut halo.
Run:  python gen_pixels.py   (writes next to this script's ./assets folder)"""
from PIL import Image
import os

PX = 6                      # one pixel-art pixel = 6x6 screen pixels (same for every sticker)
W, H = 1100, 180
BOX = 14                    # every sprite is centred in a 14x14 cell
OUT = "#F5A9B8"             # the one outline colour
PAL = {"y": "#FFF0A6", "p": "#F5A9B8", "l": "#FFD6E8", "w": "#FFFFFF", "b": "#5BCEFA",
       "c": "#FFF7DC", "m": "#D9EFCB", "v": "#DCCBF2", "o": OUT}

def mirror(rows):
    return ["".join(r + r[::-1]) for r in rows]

S = {}
S["pony"] = [
"..........y.y.",
"........ppyyyy",
"........ppybyy",
"........ppybyy",
".......pppyyyl",
"..www..pppyyy.",
".wwwwyyppyyy..",
"pyyyyyyyyyy...",
"ppyyylyyyyy...",
"ppyyllyyyyy...",
".pyyyyyyyyy...",
"..yy.yy.yy.yy.",
"..yy.yy.yy.yy.",
"..ll.ll.ll.ll.",
]
def bfly(A,D,B,S_):
    half=["....p..",
          ".....p.",
          f".{A}{A}{A}{A}.{B}",
          f"{A}{A}{A}{A}{A}{A}{B}",
          f"{A}{A}{S_}{S_}{A}{A}{B}",
          f"{A}{A}{A}{A}{A}{A}{B}",
          f".{A}{A}{A}{A}.{B}",
          f".{D}{D}{D}{D}.{B}",
          f"{D}{D}{S_}{D}{D}{D}{B}",
          f"{D}{D}{D}{D}{D}{D}{B}",
          f".{D}{D}{D}{D}.{B}",
          f"..{D}{D}..."]
    return mirror(half)
S["butterfly_pink"] = bfly("p","l","w","w")
S["butterfly_blue"] = bfly("b","v","w","w")
S["flower"] = mirror(["....pp","..pppp",".pppyy",".pppyy","..pppp","....pp",".....m",".....m","..mm.m","...m.m"])
S["bow"] = mirror([".llll..","lllllp.","lwlllpp","llllppp","lllllpp",".llllp.","..ll.pp",".ll...p"])
S["cloud"] = ["....www.......","...wwwwww.ww..","..wwwwwwwwwwww",".wwwwwwwwwwwww","wwwwwwwwwwwwww","wwwwwwwwwwwwww",".llllllllllll."]
S["heart"] = mirror(["..lll.",".lllll","lwllll","llllll","llllll",".lllll","..llll","...lll","....ll",".....l"])
S["star"] = mirror([".....y",".....y","....yy","yyyyyy",".yyyyw","..yyyy","..yyyy",".yyy..","yyy..."])
S["rainbow"] = mirror(["...pppp",".ppyyyy",".pyymmm","pyymbbb","pymbb..","pymb...","pymb...","www....","wwww..."])
S["diaper"] = mirror(["wwwwwww","lllllll","bbwwwww","wwwwwww","wwwwwwp","wwwwwpp","wwwwwwp",".wwwwww","..wwwww","...wwww","...wwww"])
ORDER = ["pony","butterfly_pink","butterfly_blue","flower","bow","cloud","heart","star","rainbow","diaper"]

def hexrgb(h): h=h.lstrip("#"); return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)

def build_sticker(rows):
    h=len(rows); w=max(len(r) for r in rows)
    rows=[r.ljust(w,".") for r in rows]
    g=BOX+4                                    # 1px outline + 1px halo each side
    grid=[[None]*g for _ in range(g)]
    ox=2+(BOX-w)//2; oy=2+(BOX-h)//2
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch!="." : grid[oy+y][ox+x]=PAL[ch]
    def nb(x,y):
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                if (dx or dy) and 0<=x+dx<g and 0<=y+dy<g: yield x+dx,y+dy
    fill=[[c is not None for c in row] for row in grid]
    # outline (8-neighbourhood, so diagonals are closed)
    ol=[[False]*g for _ in range(g)]
    for y in range(g):
        for x in range(g):
            if not fill[y][x] and any(fill[ny][nx] for nx,ny in nb(x,y)): ol[y][x]=True
    for y in range(g):
        for x in range(g):
            if ol[y][x]: grid[y][x]=OUT
    halo=[[False]*g for _ in range(g)]
    for y in range(g):
        for x in range(g):
            if grid[y][x] is None and any(ol[ny][nx] for nx,ny in nb(x,y)): halo[y][x]=True
    for y in range(g):
        for x in range(g):
            if halo[y][x]: grid[y][x]="#FFFFFF"
    return grid

def main(outdir=None):
    outdir=outdir or os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets")
    im=Image.new("RGBA",(W,H),(0,0,0,0))
    px=im.load()
    slot=W//len(ORDER)
    g=BOX+4
    for i,name in enumerate(ORDER):
        grid=build_sticker(S[name])
        x0=i*slot+(slot-g*PX)//2; y0=(H-g*PX)//2
        for y in range(g):
            for x in range(g):
                c=grid[y][x]
                if c is None: continue
                col=hexrgb(c)
                for dy in range(PX):
                    for dx in range(PX):
                        px[x0+x*PX+dx,y0+y*PX+dy]=col
    os.makedirs(outdir,exist_ok=True)
    im.save(os.path.join(outdir,"pixel-sticker-strip.png"),optimize=True)
    return im

if __name__=="__main__":
    main()
