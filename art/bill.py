import cairocffi as c, math, random
W,H=1200,1700
s=c.ImageSurface(c.FORMAT_RGB24,W,H);g=c.Context(s)
g.set_source_rgb(.97,.955,.915);g.paint()
random.seed(3)
def t(x,y,z,txt,al='c',col=(.13,.12,.16),b=True):
    g.select_font_face('DejaVu Sans Mono',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD if b else c.FONT_WEIGHT_NORMAL);g.set_font_size(z);e=g.text_extents(txt)
    g.set_source_rgb(*col);g.move_to(x-e[4]/2 if al=='c' else x-e[4] if al=='r' else x,y);g.show_text(txt)
t(600,245,190,'ΤΑΒΕΡΝΑ')
def dash(y):
    g.set_source_rgb(.2,.2,.24);g.set_line_width(9);g.set_dash([34,22]);g.move_to(90,y);g.line_to(W-90,y);g.stroke();g.set_dash([])
dash(360)
for i,(a,b) in enumerate([('4 ΣΟΥΒΛΑΚΙΑ','14,00'),('1 ΧΤΑΠΟΔΙ','16,50'),('3 ΚΡΑΣΙ','18,00'),('9 ΠΙΑΤΑ','61,50')]):
    y=510+i*128;t(80,y,84,a,'l');t(W-80,y,84,b,'r')
dash(985);t(80,1135,112,'ΣΥΝΟΛΟ','l');t(95,1400,250,'110€','l',(.72,.05,.05))
g.set_source_rgba(.75,.04,.05,.95);g.set_line_width(24);g.set_line_cap(c.LINE_CAP_ROUND)
for k in range(2):
    g.new_path()
    for i in range(0,75):
        a=i/70*2*math.pi+.4+k*.3;g.line_to(395+(345+k*18)*math.cos(a),1312+(165+k*15)*math.sin(a)+6*math.sin(a*3))
    g.stroke()
for x,y,r,a in [(980,140,95,.10),(200,1520,130,.10),(1040,900,50,.09)]:
    p=c.RadialGradient(x,y,0,x,y,r)
    p.add_color_stop_rgba(0,.75,.55,.12,a);p.add_color_stop_rgba(.85,.75,.5,.1,a*1.3);p.add_color_stop_rgba(1,.7,.45,.1,0);g.set_source(p);g.arc(x,y,r,0,7);g.fill()
s.write_to_png('bill.png')
