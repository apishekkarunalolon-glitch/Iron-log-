from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
base=Path('/mnt/data/iron-log/assets/exercises')
items={
'bench-press':('BENCH PRESS','barbell','lying'),
'lat-pulldown':('LAT PULLDOWN','pulldown','seated'),
'incline-dumbbell-press':('INCLINE DB PRESS','incline','lying'),
'seated-cable-row':('SEATED CABLE ROW','row','seated'),
'lateral-raises':('LATERAL RAISE','dumbbells','standing'),
'triceps-pushdown':('TRICEPS PUSHDOWN','cable','standing'),
'leg-press':('LEG PRESS','legpress','seated'),
'bulgarian-split-squat':('BULGARIAN SPLIT SQUAT','split','lunge'),
'seated-leg-curl':('SEATED LEG CURL','legcurl','seated'),
'leg-extension':('LEG EXTENSION','extension','seated'),
'standing-calf-raises':('CALF RAISE','calf','standing'),
'cable-crunch':('CABLE CRUNCH','crunch','kneeling'),
'incline-bench-press':('INCLINE BENCH PRESS','inclinebar','lying'),
'chest-supported-row':('CHEST SUPPORTED ROW','chestrow','leaning'),
'shoulder-press':('SHOULDER PRESS','shoulder','seated'),
'hack-squat':('HACK SQUAT','hack','squat'),
'dumbbell-biceps-curl':('BICEPS CURL','curl','standing'),
'triceps-overhead-extension':('OVERHEAD TRICEPS','overhead','standing')}
for slug,(title,kind,pose) in items.items():
    # Equipment is deliberately different for every movement; a clean, offline SVG exercise illustration.
    equip=''
    if kind=='barbell': equip='<path d="M65 76H420" stroke="#c5ff4a" stroke-width="8" stroke-linecap="round"/><path d="M78 53v46m-12-39v32m330-39v46m12-39v32" stroke="#d7d9d2" stroke-width="9" stroke-linecap="round"/><path d="M120 210h250l-18 17H138z" fill="#3b4149"/>'
    elif kind=='pulldown': equip='<path d="M360 38v210M360 38h-125v18m0 0h-30" stroke="#737b87" stroke-width="9" fill="none"/><path d="M195 55h72m-36 0v15" stroke="#c5ff4a" stroke-width="6"/><path d="M210 230v-22h95v22m-83-22v-40h70v40" fill="#3b4149" stroke="#737b87" stroke-width="5"/>'
    elif kind in ('incline','inclinebar'): equip='<path d="M95 218l115-92 115 92" stroke="#7c8591" stroke-width="12" fill="none"/><path d="M116 206l107-84 50 0" stroke="#454c56" stroke-width="17"/><path d="M210 104h160" stroke="#c5ff4a" stroke-width="7"/><path d="M220 88v32m130-32v32" stroke="#c5ff4a" stroke-width="7"/>'
    elif kind=='row': equip='<path d="M365 48v160m0-160h-75" stroke="#7b8490" stroke-width="9" fill="none"/><path d="M290 48l-15 17m15-17l15 17" stroke="#c5ff4a" stroke-width="5"/><path d="M110 230h220m-190-8v-45h90v45" stroke="#69727e" stroke-width="10" fill="none"/><path d="M275 65L250 130" stroke="#c5ff4a" stroke-width="3"/>'
    elif kind=='dumbbells': equip='<path d="M105 128h100m-90-18v36m-12-30v24m104-30v36m12-30v24" stroke="#c5ff4a" stroke-width="8" stroke-linecap="round"/><path d="M275 128h100m-90-18v36m-12-30v24m104-30v36m12-30v24" stroke="#c5ff4a" stroke-width="8" stroke-linecap="round"/>'
    elif kind in ('cable','overhead','crunch'): equip='<path d="M370 34v210m0-210h-80" stroke="#737b87" stroke-width="9" fill="none"/><path d="M290 34l-22 60" stroke="#c5ff4a" stroke-width="3"/><circle cx="268" cy="94" r="6" fill="#c5ff4a"/><path d="M245 94h46" stroke="#c5ff4a" stroke-width="5"/>'
    elif kind=='legpress': equip='<path d="M280 42l95 170M300 30l95 170" stroke="#7c8591" stroke-width="10"/><path d="M355 178l-65 38-15-24 65-38z" fill="#c5ff4a"/><path d="M90 228h240" stroke="#707985" stroke-width="12"/>'
    elif kind=='split': equip='<path d="M80 220h350" stroke="#59616c" stroke-width="8"/><path d="M310 184v-65h90v65" fill="#353b44" stroke="#7b8490" stroke-width="7"/><path d="M110 210h90" stroke="#c5ff4a" stroke-width="7"/>'
    elif kind in ('legcurl','extension'): equip='<path d="M300 65v155m-10-155h65" stroke="#737b87" stroke-width="10" fill="none"/><path d="M150 200h180v20H150z" fill="#424953"/><path d="M305 195l55 25" stroke="#c5ff4a" stroke-width="12" stroke-linecap="round"/><circle cx="360" cy="220" r="13" fill="#c5ff4a"/>'
    elif kind=='calf': equip='<path d="M290 45v175m-40-175h80" stroke="#737b87" stroke-width="10"/><path d="M220 218h150" stroke="#c5ff4a" stroke-width="12"/><path d="M250 65h90" stroke="#737b87" stroke-width="12"/>'
    elif kind=='chestrow': equip='<path d="M105 225h260" stroke="#7b8490" stroke-width="9"/><path d="M170 220l35-100 100 0 30 100" fill="#353b44" stroke="#737b87" stroke-width="8"/><path d="M155 95h185" stroke="#c5ff4a" stroke-width="8"/>'
    elif kind=='shoulder': equip='<path d="M100 222h250v15H100z" fill="#444b55"/><path d="M130 222v-85h190v85" fill="#333943" stroke="#737b87" stroke-width="7"/><path d="M145 70h160" stroke="#c5ff4a" stroke-width="7"/><circle cx="145" cy="70" r="12" fill="#c5ff4a"/><circle cx="305" cy="70" r="12" fill="#c5ff4a"/>'
    elif kind=='hack': equip='<path d="M90 35l75 190m-30-190l75 190" stroke="#737b87" stroke-width="12"/><path d="M95 55h125" stroke="#c5ff4a" stroke-width="10"/><path d="M155 220h180" stroke="#737b87" stroke-width="10"/>'
    elif kind=='curl': equip='<path d="M105 125h75m-65-18v36m-12-29v22m82-29v36m12-29v22" stroke="#c5ff4a" stroke-width="8" stroke-linecap="round"/><path d="M280 125h75m-65-18v36m-12-29v22m82-29v36m12-29v22" stroke="#c5ff4a" stroke-width="8" stroke-linecap="round"/>'
    # Pose: simplified athletic figure, with joint positions changing to indicate the movement.
    poses={
      'lying':(205,145,205,185,155,190,255,190,145,112,265,112),
      'seated':(205,105,205,150,170,155,245,155,150,110,260,110),
      'standing':(205,85,205,145,180,205,230,205,150,120,260,120),
      'lunge':(205,85,205,145,155,205,265,185,160,120,250,120),
      'kneeling':(205,105,205,155,170,205,240,205,160,120,250,120),
      'leaning':(205,100,225,150,175,205,275,205,150,125,280,125),
      'squat':(205,90,220,145,170,190,270,190,150,120,260,120)}
    hx,hy,sx,sy,lx,ly,rx,ry,alx,aly,arx,ary=poses[pose]
    # limbs as rounded strokes
    figure=f'''<circle cx="{hx}" cy="{hy-22}" r="16" fill="#e5b994"/><path d="M{sx} {sy-8} L{sx} {sy+38} M{sx} {sy+8} L{alx} {aly} M{sx} {sy+8} L{arx} {ary} M{sx} {sy+38} L{lx} {ly} M{sx} {sy+38} L{rx} {ry}" stroke="#d7ddd4" stroke-width="15" stroke-linecap="round" fill="none"/><path d="M{sx-10} {sy-10}q10-15 20 0l8 48h-36z" fill="#c5ff4a"/><path d="M{lx} {ly}l-15 15m{rx} {ry}l15 15" stroke="#d7ddd4" stroke-width="11" stroke-linecap="round"/>'''
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 280"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#252d1e"/><stop offset="1" stop-color="#15181b"/></linearGradient><pattern id="p" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#8b9b6b" opacity=".17"/></pattern></defs><rect width="480" height="280" rx="24" fill="url(#g)"/><rect width="480" height="280" rx="24" fill="url(#p)"/><path d="M35 244H445" stroke="#485044" stroke-width="2"/><g opacity=".95">{equip}</g><g>{figure}</g><path d="M35 35h42" stroke="#c5ff4a" stroke-width="5" stroke-linecap="round"/><text x="35" y="267" fill="#dfe5d6" font-family="Arial,sans-serif" font-size="13" font-weight="700" letter-spacing="2">{title}</text><text x="445" y="267" text-anchor="end" fill="#8d9980" font-family="Arial,sans-serif" font-size="9" letter-spacing="2">IRON LOG / FORM GUIDE</text></svg>'''
    (base/f'{slug}.svg').write_text(svg)
# App icons
for size in (192,512):
    im=Image.new('RGB',(size,size),'#101114'); d=ImageDraw.Draw(im)
    d.rounded_rectangle((size*.08,size*.08,size*.92,size*.92),radius=int(size*.2),fill='#c5ff4a')
    try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(size*.32))
    except: font=ImageFont.load_default()
    text='IL'; box=d.textbbox((0,0),text,font=font); d.text(((size-(box[2]-box[0]))/2,(size-(box[3]-box[1]))/2-box[1]),text,font=font,fill='#101114')
    im.save(Path('/mnt/data/iron-log/assets')/f'icon-{size}.png')
