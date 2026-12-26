import cairocffi as C,math,numpy as np,cv2
W,H=640,552;pi=math.pi;SY=['7','x','cherry','bolt','bell','star','7','gem']   # 8 cells round the drum
F=C.ToyFontFace('Lilita One')
def rr(g,x,y,w,h,r):g.new_path();g.arc(x+r,y+r,r,pi,1.5*pi);g.arc(x+w-r,y+r,r,-.5*pi,0);g.arc(x+w-r,y+h-r,r,0,.5*pi);g.arc(x+r,y+h-r,r,.5*pi,pi);g.close_path()
def two(g,c,ink='#1a0b2a',w=26):
    p=g.copy_path();g.set_source_rgb(*h2(ink));g.set_line_width(w);g.set_line_join(1);g.stroke();g.append_path(p);g.set_source_rgb(*h2(c));g.fill()
h2=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def seven(g,c='#ffc928'):
    P=[(-150,-170),(160,-170),(160,-95),(30,190),(-85,190),(35,-65),(-70,-65),(-70,-25),(-150,-25)]
    g.move_to(*P[0]);[g.line_to(*p) for p in P[1:]];g.close_path();two(g,c,w=44)
    g.move_to(-130,-150);g.line_to(140,-150);g.set_source_rgb(1,.97,.7);g.set_line_width(20);g.set_line_cap(1);g.stroke()
def sym(g,k):
    if k=='7':seven(g)
    elif k=='cherry':
        for p in(((-60,60),(-40,-60),(60,-130)),((80,90),(90,-40),(60,-130))):g.move_to(*p[0]);g.curve_to(*p[0],*p[1],*p[2]);g.set_source_rgb(*h2('#1a0b2a'));g.set_line_width(40);g.stroke_preserve();g.set_source_rgb(*h2('#59d86a'));g.set_line_width(18);g.stroke()
        for x,y in((-70,90),(85,115)):g.new_path();g.arc(x,y,78,0,7);two(g,'#ff3b5c');g.new_path();g.arc(x-26,y-28,17,0,7);g.set_source_rgb(1,.8,.85);g.fill()
    elif k=='bolt':P=[(30,-190),(-120,30),(-15,30),(-50,190),(125,-50),(15,-50),(70,-190)];g.move_to(*P[0]);[g.line_to(*p) for p in P[1:]];g.close_path();two(g,'#4fe3ff')
    elif k=='bell':g.move_to(-150,110);g.curve_to(-80,60,-110,-160,0,-160);g.curve_to(110,-160,80,60,150,110);g.close_path();two(g,'#ff9d2e');g.new_path();g.arc(0,140,34,0,7);two(g,'#ffd75e')
    elif k=='x':
        for s in(1,-1):
            g.save();g.rotate(s*pi/4);rr(g,-185,-42,370,84,20);p=g.copy_path();g.set_source_rgb(*h2('#1a0b2a'));g.set_line_width(26);g.stroke();g.restore()
        for s in(1,-1):g.save();g.rotate(s*pi/4);rr(g,-185,-42,370,84,20);g.set_source_rgb(*h2('#e01b36'));g.fill();g.restore()
    elif k=='star':
        for i in range(10):r=180 if i%2==0 else 82;a=-pi/2+i*pi/5;(g.line_to if i else g.move_to)(r*math.cos(a),r*math.sin(a))
        g.close_path();two(g,'#ff63c1')
    elif k=='gem':g.move_to(-160,-40);[g.line_to(*p) for p in((-85,-130),(85,-130),(160,-40),(0,160))];g.close_path();two(g,'#4df0a0');g.move_to(-160,-40);g.line_to(160,-40);g.move_to(-60,-40);g.line_to(0,160);g.line_to(60,-40);g.set_source_rgb(*h2('#0c5a3c'));g.set_line_width(10);g.stroke()
s=C.ImageSurface(C.FORMAT_RGB24,W,H*8);g=C.Context(s)
for i,k in enumerate(SY):
    y=i*H;gr=C.LinearGradient(0,y,0,y+H)
    for p,c in((0,'#2a1463'),(.5,'#4c23a0'),(1,'#2a1463')):gr.add_color_stop_rgb(p,*h2(c))
    g.set_source(gr);g.rectangle(0,y,W,H);g.fill();g.set_source_rgb(*h2('#ff4fb4'));g.rectangle(0,y-5,W,10);g.fill()
    for x in(0,W):g.set_source_rgb(*h2('#ffb52e'));g.rectangle(x-14,y,28,H);g.fill()
    g.save();g.translate(W/2,y+H/2);g.scale(1.12,1.12);sym(g,k);g.restore()
s.write_to_png('tex/reel.png');I=cv2.imread('tex/reel.png');R=np.concatenate([I,I,I]).astype(np.float32)
for n,k in(('reel_blur1',90),('reel_blur2',420)):b=cv2.blur(R,(1,k));cv2.imwrite(f'tex/{n}.png',np.clip(b[H*8:H*16]*1.12,0,255).astype(np.uint8))
print(I.shape)
