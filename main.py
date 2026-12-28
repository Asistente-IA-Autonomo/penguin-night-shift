import os, math, random
from PIL import Image, ImageDraw
W=H=1024
img=Image.new('RGB',(W,H),(10,18,48)); d=ImageDraw.Draw(img,'RGBA')
random.seed(7)
for _ in range(220):
    x,y=random.randint(0,W),random.randint(0,620); r=random.choice([2,2,3,4])
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,230,220))
d.ellipse([790,60,900,170],fill=(250,240,200))  # moon
d.ellipse([760,45,875,160],fill=(10,18,48))
# sea
d.rectangle([0,700,W,H],fill=(16,52,92))
for i in range(40):
    y=720+i*8; x=(i*97)%W
    d.arc([x,y,x+90,y+22],0,180,fill=(120,180,230),width=3)
# rocky island
d.polygon([(180,760),(330,600),(560,600),(700,760)],fill=(70,72,88))
d.polygon([(180,760),(330,600),(430,600),(380,760)],fill=(92,94,112))
# lighthouse tiny, leaning cute
for i,(y0,y1,c) in enumerate([(600,520,(245,245,240)),(520,450,(220,60,60)),(450,390,(245,245,240)),(390,340,(220,60,60))]):
    w0=120-i*14; w1=106-i*14
    d.polygon([(430-w0//2,y0),(430+w0//2,y0),(430+w1//2,y1),(430-w1//2,y1)],fill=c)
d.rectangle([395,300,465,345],fill=(40,40,55))
# lamp glow beams
d.polygon([(430,322),(1024,180),(1024,470)],fill=(255,220,120,70))
d.polygon([(430,322),(0,220),(0,430)],fill=(255,220,120,45))
d.ellipse([408,300,452,344],fill=(255,235,150))
d.polygon([(385,302),(475,302),(430,258)],fill=(180,40,50))
# sleepy boats with Zzz
for bx,by,s in [(760,760,1.0),(120,820,0.8),(880,860,0.7)]:
    d.polygon([(bx-70*s,by),(bx+70*s,by),(bx+45*s,by+34*s),(bx-45*s,by+34*s)],fill=(150,90,50))
    d.line([(bx,by),(bx,by-95*s)],fill=(240,230,210),width=int(5*s))
    d.polygon([(bx,by-95*s),(bx,by-8*s),(bx+52*s,by-8*s)],fill=(250,245,225))
    d.ellipse([bx-8*s,by-70*s,bx+2*s,by-60*s],fill=(60,60,80))  # closed eye dot
    for k in range(3):
        zx,zy=bx+60*s+k*22*s,by-90*s-k*26*s; zz=12*s+k*5*s
        d.line([(zx,zy),(zx+zz,zy),(zx,zy+zz),(zx+zz,zy+zz)],fill=(200,220,255),width=4)
# penguin keeper: big, sleepy, holding mug, scarf, one flipper on lamp crank
px,py=600,600
d.ellipse([px-95,py-190,px+95,py+90],fill=(28,30,45))       # body
d.ellipse([px-62,py-110,px+62,py+80],fill=(250,248,240))    # belly
d.ellipse([px-70,py-265,px+70,py-125],fill=(28,30,45))      # head
d.ellipse([px-48,py-235,px+48,py-140],fill=(250,248,240))   # face
# sleepy closed eyes (arcs) + blush
d.arc([px-38,py-215,px-8,py-190],15,165,fill=(30,30,40),width=6)
d.arc([px+8,py-215,px+38,py-190],15,165,fill=(30,30,40),width=6)
d.ellipse([px-52,py-190,px-28,py-172],fill=(255,170,170))
d.ellipse([px+28,py-190,px+52,py-172],fill=(255,170,170))
d.polygon([(px-16,py-185),(px+16,py-185),(px,py-162)],fill=(245,150,40))  # beak
# nightcap
d.polygon([(px-62,py-240),(px+62,py-240),(px+95,py-330),(px+30,py-315)],fill=(90,70,180))
d.ellipse([px+82,py-345,px+112,py-315],fill=(255,240,200))
d.rectangle([px-66,py-252,px+66,py-232],fill=(120,95,210))
# scarf
d.rectangle([px-58,py-140,px+58,py-112],fill=(220,60,70))
d.rectangle([px+30,py-115,px+58,py-40],fill=(200,45,60))
# flipper reaching to lighthouse crank + other holding mug
d.polygon([(px-80,py-90),(px-185,py-170),(px-165,py-195),(px-60,py-120)],fill=(28,30,45))
d.ellipse([px-200,py-205,px-160,py-165],outline=(200,200,210),width=8)  # crank wheel
d.polygon([(px+75,py-80),(px+150,py-30),(px+135,py-5),(px+60,py-50)],fill=(28,30,45))
d.rectangle([px+128,py-58,px+182,py-8],fill=(230,90,60))    # mug
d.arc([px+172,py-48,px+205,py-18],-80,80,fill=(230,90,60),width=7)
for sx in (px+140,px+160):
    d.arc([sx,py-95,sx+18,py-62],0,180,fill=(255,255,255),width=4)  # steam
# feet
d.ellipse([px-80,py+78,px-15,py+105],fill=(245,150,40))
d.ellipse([px+15,py+78,px+80,py+105],fill=(245,150,40))
# Zzz above penguin
for k in range(3):
    zx,zy=px+95+k*34,py-300-k*40; zz=20+k*9
    d.line([(zx,zy),(zx+zz,zy),(zx,zy+zz),(zx+zz,zy+zz)],fill=(190,215,255),width=6)
# warm vignette glow around lamp
for r in range(180,0,-30):
    d.ellipse([430-r,322-r,430+r,322+r],fill=(255,215,130,14))
os.makedirs('/output',exist_ok=True)
img.save('/output/entry.png')
print('wrote /output/entry.png')
