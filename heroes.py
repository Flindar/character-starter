"""Two simple heroes, a hit and a turn, all in code: --hero viking or --hero doctor.
  blender -b -P heroes.py -- --hero viking --out test --still 0,16,24,34,100      look at a few frames
make.ps1 runs this file and makes the finished video. Change the numbers in viking() and doctor() to get your own hero.
"""
import sys, os, math, json, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Vector
import shapes as S, hand as H, fx as X
from shapes import mat, lathe, tube, ball, ring, slab, strip, folds, empty, rnd, Bag
ap = argparse.ArgumentParser(); ap.add_argument('--hero', default='viking', choices=('viking', 'doctor')); ap.add_argument('--out', required=True); ap.add_argument('--still', default='')
ap.add_argument('--start', type=int, default=0); ap.add_argument('--step', type=int, default=1); ap.add_argument('--samples', type=int, default=24); ap.add_argument('--info', default='')
A = ap.parse_args(sys.argv[sys.argv.index('--') + 1:]); A.out = os.path.abspath(A.out)
FPS, HIT, TURN, TOTAL = 30, 24, 70, 180            # hit frame, first frame of the turn, length
MOVES = ((3, 24, 80, 3), (28, 46, 90, 8), (49, 55, -6, 0), (59, 82, 108, -12), (86, 108, 88, 1))   # mouse pulls: start, end, degrees, tilt
R = math.radians
def drag(f, moves):                                # view turned by hand: quick start, soft stop, pauses, slips, small tremor
    az = p = 0
    for a, b, da, dp in moves:
        u = min(max((f - a) / (b - a), 0), 1); s = min(u / .18, 1); e = (1 - (1 - u) ** 2.1) * (s * s * (3 - 2 * s)) ** .8; az += da * e; p += dp * (1 - (1 - u) ** 1.6) * (s * s * (3 - 2 * s))
        if 0 < u < 1: g = math.sin(math.pi * u); az += g * (.8 * math.sin(f * .9 + a) + .5 * math.sin(f * 1.7 + b)); p += g * (.45 * math.sin(f * 1.1 + b) + .25 * math.sin(f * 2.1))
    return az, p

sc = S.start(); H.sc = sc
Body = empty('Hero'); Head = empty('Head', (0, -.02, 1.72), Body); Swing = empty('Swing', (-.36, .02, 1.36), Body); Off = empty('Off', (.36, .02, 1.36), Body)
def common():
    mat('leather', (.16, .065, .028), .55, grain='leather', bump=.3); mat('wood', (.17, .080, .036), .62, grain='wood', bump=.4); mat('iron', (.30, .31, .34), .35, metal=1, grain='metal', bump=.2)
    mat('brass', (.42, .24, .07), .34, metal=1, grain='metal', bump=.2); mat('dark', (.012, .012, .015), .6)
def boots():
    for s in (-1, 1):
        tube('Leg', 'dark', Body, [(s * .17, .02, .75), (s * .18, .01, .42), (s * .18, .03, .12)], (.15, .125, .10), 20)
        tube('Boot', 'leather', Body, [(s * .18, .05, .30), (s * .18, .04, .12), (s * .185, -.05, .075), (s * .195, -.17, .066)], (.125, .115, .105, .078), 20); ball('Boot', 'leather', Body, (s * .195, -.17, .066), .079, (1, 1.15, .84))
def arm(p, s, sleeve, skin=None, off=0):           # bent arm; the hand joins at (s * .12, -.40, -.32) of the shoulder
    tube('Arm', sleeve, p, [(0, 0, .02), (s * .10, .06, -.16), (s * .13, .02, -.32), (s * .13, -.12, -.335)], (.145, .125, .108, .095), 22, 6, .04)
    e = empty('Grip', (s * .12, -.30, -.32), p); H.hand(e, side=s, size=(1.15, 1.1, 1.15)); return e

def viking():
    common(); mat('red', (.38, .030, .022), .7, grain='cloth'); mat('cream', (.62, .50, .33), .7, grain='wood', bump=.3); mat('tunic', (.17, .13, .085), .8, grain='cloth', bump=.4)
    mat('fur', (.30, .27, .24), .85); mat('beard', (.45, .20, .065), .5, sheen=.2); mat('skin', (.46, .22, .13), .5); mat('eye', (.10, .42, 1.0), .2, glow=4); H.materials(); boots()
    lathe('Tunic', 'tunic', Body, [(.40, .52), (.37, .72), (.335, .95), (.365, 1.18), (.33, 1.38), (.17, 1.52)], fn=folds(9, .02, 2)); lathe('Hem', 'red', Body, [(.405, .50), (.418, .53), (.405, .57)], fn=folds(9, .02, 2))
    lathe('Belt', 'leather', Body, [(.340, .90), (.358, .92), (.358, 1.0), (.345, 1.02)]); ring('Buckle', 'brass', Body, (0, -.365, .96), .055, .013, (90, 0, 0))
    b = Bag()                                      # fur collar
    for i in range(300): a = 2 * math.pi * rnd(i); q = rnd(i + 400); p = Vector(((.20 + .24 * q) * math.cos(a), (.17 + .19 * q) * math.sin(a), 1.55 - .17 * q)); d = Vector((math.cos(a), math.sin(a), 0)); b.tuft([p, p + d * .05 + Vector((0, 0, -.02)), p + d * .08 + Vector((0, 0, -.08)), p + d * .09 + Vector((0, 0, -.15))], .024)
    b.done('Fur', 'fur', Body)
    ball('Face', 'skin', Head, (0, 0, 0), .21, (1, .95, 1.08)); ball('Nose', 'skin', Head, (0, -.215, -.01), .042, (.8, 1, 1.1))
    for s in (-1, 1):
        ball('Eye', 'dark', Head, (s * .078, -.178, .035), .040, (1, .6, .75)); ball('Eye', 'eye', Head, (s * .078, -.203, .035), .014); tube('Brow', 'beard', Head, [(s * .025, -.215, .075), (s * .08, -.213, .092), (s * .14, -.175, .078)], (.012, .020, .008), 10)
        tube('Moustache', 'beard', Head, [(0, -.225, -.055), (s * .07, -.225, -.085), (s * .14, -.19, -.15), (s * .16, -.18, -.23)], (.028, .034, .024, .004), 12)
    b = Bag()                                      # beard: thick locks that hang from the jaw
    for i in range(110):
        a = R(-90 + 150 * (rnd(i) - .5)); q = rnd(i + 200); c, d = math.cos(a), math.sin(a); p = Vector((.185 * c, .19 * d, -.06 - .10 * q)); L = (.24 + .20 * rnd(i + 90)) * (1 - .45 * abs(c))
        b.tuft([p, p + Vector((c * .035, d * .05, -L * .3)), p + Vector((c * .02, d * .065, -L * .7)), p + Vector((-c * .02, d * .05, -L))], .034, 7)
    b.done('Beard', 'beard', Head)
    lathe('Helmet', 'iron', Head, [(.232, .075), (.240, .13), (.222, .22), (.155, .31), (.05, .355), (.001, .36)]); lathe('Rim', 'brass', Head, [(.236, .065), (.254, .08), (.254, .12), (.240, .135)]); tube('Crest', 'brass', Head, [(0, -.248, .10), (0, -.225, .23), (0, -.10, .345), (0, .10, .345), (0, .225, .23), (0, .248, .10)], (.016,) * 6, 10)
    tube('Guard', 'iron', Head, [(0, -.25, .09), (0, -.262, .02), (0, -.262, -.03)], (.022, .020, .012), 10)
    for i in range(12): a = 2 * math.pi * i / 12; ball('Rivet', 'brass', Head, (.256 * math.cos(a), .256 * math.sin(a), .10), .012, seg=10)
    e = arm(Swing, -1, 'tunic'); tube('Handle', 'wood', e, [(0, 0, -.24), (0, 0, .2), (0, 0, .62), (0, 0, .92)], (.026, .024, .025, .027), 18, 6, .04)
    top = [(.03, .87), (-.10, .88), (-.24, .93), (-.36, 1.02)]; edge = [(-.40, .90), (-.415, .77), (-.40, .64), (-.35, .52)]; low = [(-.22, .64), (-.10, .70), (.03, .71)]; P = S.curve(top, 5)[:-1] + S.curve([top[-1]] + edge, 5)[:-1] + S.curve([edge[-1]] + low, 5)   # blade outline, turned to the front
    mid = (-.17, .79); V = [(sx * (.028 if q[0] > -.30 else .003), q[0], q[1]) for sx in (-1, 1) for q in P] + [(-.03, *mid), (.03, *mid)]; m = len(P)
    me = bpy.data.meshes.new('Axe'); me.from_pydata(V, [], [(j, (j + 1) % m, 2 * m) for j in range(m)] + [(m + (j + 1) % m, m + j, 2 * m + 1) for j in range(m)] + [(j, m + j, m + (j + 1) % m, (j + 1) % m) for j in range(m)]); me.materials.append(S.M['iron']); o = bpy.data.objects.new('Axe', me); sc.collection.objects.link(o); o.parent = e; o.rotation_euler[2] = R(-48); lathe('Socket', 'iron', e, [(.036, .69), (.044, .71), (.044, .87), (.036, .89)])
    f = arm(Off, 1, 'tunic'); f.rotation_euler = (0, 0, 0); G = empty('Shield', (0, -.10, .02), f); G.rotation_euler = (R(-4), 0, R(14)); SR = .43; n, m = 12, 96
    V = [(SR * j / n * math.cos(2 * math.pi * (i / m - .12 * j / n)), -.05 + .05 * (j / n) ** 2, SR * j / n * math.sin(2 * math.pi * (i / m - .12 * j / n))) for j in range(n + 1) for i in range(m)]
    me = bpy.data.meshes.new('Shield'); F = [(j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m) for j in range(n) for i in range(m)]; me.from_pydata(V, [], F); [me.materials.append(S.M[q]) for q in ('red', 'cream')]; me.polygons.foreach_set('material_index', [(k % m) // 12 % 2 for k in range(len(F))]); o = bpy.data.objects.new('Shield', me); sc.collection.objects.link(o); o.parent = G; o.modifiers.new('s', 'SOLIDIFY').thickness = .025
    ring('ShieldRim', 'leather', G, (0, .004, 0), SR, .024, (90, 0, 0), seg=96); lathe('Boss', 'iron', G, [(.13, 0), (.125, .012), (.09, .02), (.075, .06), (.04, .09), (.001, .10)], (0, -.05, 0), (90, 0, 0))
    for i in range(8): a = 2 * math.pi * (i + .5) / 8; ball('Rivet', 'brass', G, (.107 * math.cos(a), -.068, .107 * math.sin(a)), .011, seg=10)
    X.setup((.10, .42, 1.0)); at = (-.46, -.98, 0); return [X.Crystals(at, HIT, 22, 1.0, .55, 42), X.Ring(at, HIT, 2.2), X.Sparks((*at[:2], .05), HIT), X.Flash(at, HIT, 160)]

def doctor():
    common(); mat('coat', (.035, .040, .048), .75, grain='cloth', bump=.45); mat('cape', (.055, .040, .032), .6, grain='leather', bump=.35); mat('mask', (.56, .46, .33), .5, grain='leather', bump=.25); mat('glass', (1.0, .42, .08), .2, glow=5); mat('scarf', (.30, .035, .030), .8, grain='cloth'); H.materials((.045, .030, .024)); boots()
    lathe('Coat', 'coat', Body, [(.47, .22), (.42, .45), (.35, .80), (.30, 1.02), (.335, 1.25), (.30, 1.42), (.15, 1.54)], n=8, seg=120, fn=folds(11, .055, 4)); lathe('Belt', 'leather', Body, [(.315, .97), (.335, .985), (.335, 1.05), (.318, 1.065)]); ring('Buckle', 'brass', Body, (0, -.342, 1.018), .046, .011, (90, 0, 0))
    lathe('Cape', 'cape', Body, [(.50, 1.10), (.475, 1.24), (.40, 1.40), (.25, 1.53), (.13, 1.58)], n=7, seg=110, fn=folds(10, .035, 7)); lathe('Scarf', 'scarf', Body, [(.15, 1.50), (.205, 1.53), (.20, 1.59), (.15, 1.62)], fn=folds(7, .012, 3))
    for i in range(5): ball('Button', 'brass', Body, (0, -.345 - .012 * i, .90 - .10 * i), .016, (1, .6, 1), seg=12)
    ball('Hood', 'coat', Head, (0, .03, .0), .215, (1, .98, 1.10)); ball('Mask', 'mask', Head, (0, -.035, .0), .195, (.95, .95, 1.05)); tube('Beak', 'mask', Head, [(0, -.17, .0), (0, -.27, -.012), (0, -.41, -.075), (0, -.52, -.175)], (.112, .085, .048, .008), 24, 8)
    tube('Seam', 'leather', Head, [(0, -.175, .113), (0, -.27, .075), (0, -.41, -.026), (0, -.52, -.166)], (.007,) * 4, 8)
    for i in range(5): ball('Stitch', 'brass', Head, (.036, -.24 - .045 * i, .068 - .026 * i), .008, seg=8); ball('Stitch', 'brass', Head, (-.036, -.24 - .045 * i, .068 - .026 * i), .008, seg=8)
    for s in (-1, 1): q = empty('Eye', (s * .108, -.182, .058), Head); q.rotation_euler = (R(90), 0, R(s * 26)); lathe('Goggle', 'brass', q, [(.066, -.03), (.070, .02), (.062, .034), (.050, .030)]); ball('Lens', 'glass', q, (0, 0, .012), .050, (1, 1, .35))
    lathe('Hat', 'cape', Head, [(.215, .11), (.36, .10), (.415, .118), (.36, .128), (.225, .145), (.205, .20), (.19, .36), (.16, .40), (.001, .405)], n=6); lathe('HatBand', 'scarf', Head, [(.222, .15), (.232, .165), (.222, .205), (.206, .21)])
    e = arm(Swing, -1, 'coat'); g = .06 - 1.04; tube('Staff', 'wood', e, [(0, 0, g), (.008, 0, -.4), (-.006, 0, .1), (0, 0, .55)], (.022, .025, .024, .027), 16, 8, .10); lathe('Tip', 'iron', e, [(.012, g - .03), (.030, g), (.030, g + .08), (.024, g + .10)], cap=True); ball('Knob', 'brass', e, (0, 0, .59), .050); ring('Collar', 'brass', e, (0, 0, .535), .034, .010)
    f = arm(Off, 1, 'coat'); f.rotation_euler = (R(90), 0, R(90)); f.rotation_euler = (0, 0, 0); L = empty('Lantern', (0, 0, -.44), f); tube('Hook', 'iron', f, [(0, 0, .05), (0, 0, -.06), (0, 0, -.17)], (.014, .014, .010), 10)   # lantern hangs under the fist
    lathe('Base', 'brass', L, [(.09, 0), (.10, .012), (.085, .035), (.07, .045)], cap=True); lathe('Top', 'brass', L, [(.075, .20), (.095, .205), (.075, .235), (.030, .265), (.012, .275)]); lathe('Flame', 'glass', L, [(.001, .05), (.036, .08), (.030, .13), (.001, .19)])
    for i in range(6): a = 2 * math.pi * i / 6; tube('Bar', 'iron', L, [(.074 * math.cos(a), .074 * math.sin(a), .03), (.084 * math.cos(a), .084 * math.sin(a), .12), (.074 * math.cos(a), .074 * math.sin(a), .21)], (.006,) * 3, 8)
    d = bpy.data.lights.new('Lantern', 'POINT'); d.energy = 14; d.color = (1, .5, .16); d.shadow_soft_size = .06; q = bpy.data.objects.new('LanternLight', d); sc.collection.objects.link(q); q.parent = L; q.location = (0, 0, .12)
    X.setup((1.0, .30, .05)); at = (-.48, -.28, 0); return [X.Ring(at, HIT, 2.2), X.Sparks((*at[:2], .05), HIT, 110, 2.8, 40), X.Flash(at, HIT, 170)]

effects = viking() if A.hero == 'viking' else doctor(); Grip = next(o for o in Swing.children if o.name.startswith('Grip')); Lamp = bpy.data.objects.get('Lantern')
def pose(f):                                       # every pose comes from the frame number; it returns to the start, so the video loops
    k = X.key; b = math.sin(2 * math.pi * f / 60); lift = (0, 0), (15, -62), (19, -64), (HIT, 24), (40, 22), (62, 0)
    if A.hero == 'viking':
        bpy.data.objects['Axe'].rotation_euler[2] = R(k(f, (0, -48), (19, -48), (HIT, -4), (40, -4), (62, -48)));
        Swing.rotation_euler = (R(k(f, *lift)), 0, 0); Grip.rotation_euler = (R(k(f, (0, 0), (15, -20), (19, -24), (HIT, 66), (40, 64), (62, 0))), 0, 0); lean = k(f, (0, 0), (15, -7), (19, -8), (HIT, 20), (40, 18), (62, 0)); sink = k(f, (0, 0), (15, .01), (HIT, -.01), (40, -.01), (62, 0))
    else:
        w = k(f, (0, 0), (14, -34), (19, -37), (HIT, 0), (62, 0)); Swing.rotation_euler = (R(w), 0, 0); Grip.rotation_euler = (R(-w), 0, 0); lean = k(f, (0, 0), (14, -4), (19, -5), (HIT, 0), (28, 2), (50, 0)); sink = 0
        Lamp.rotation_euler = (R(4 * b + k(f, (HIT, 0), (HIT + 4, 16), (HIT + 11, -10), (HIT + 19, 5), (HIT + 27, 0))), 0, 0)
    Body.rotation_euler = (R(lean), 0, 0); Body.location = (0, 0, sink); Head.rotation_euler = (R(-lean * .4 + 1.2 * b), 0, R(1.5 * b)); Off.rotation_euler = (R(1.4 * b), 0, 0)
    for e in effects: e.update(f)

mat('floor', (.045, .052, .068), .75, grain='stone', scale=2.5, bump=.3)   # studio: round floor and backdrop, lamps follow the view
lathe('Floor', 'floor', None, [(.001, 0), (6, 0), (11, 0), (14.5, 1.2), (16, 5), (16, 16)], seg=96, n=6)
w = bpy.data.worlds.new('World'); sc.world = w; w.use_nodes = True; next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND').inputs[0].default_value = (.012, .017, .029, 1); Rig = empty('Rig')
AT = Vector((0, -.12, 1.10)); Rig.location = AT
for name, loc, e, size, col in (('Key', (3.4, -4.6, 3.4), 860, 1.6, (1, .80, .60)), ('Rim', (-3.0, 3.2, 2.4), 1000, 1.6, (.45, .68, 1)), ('Fill', (-3.8, -5.0, 1.0), 230, 4, (.60, .75, 1)), ('Back', (2.8, 3.0, 3.2), 620, 2.2, (.60, .78, 1))):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = e; d.size = size; d.color = col; o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.parent = Rig; o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
c = bpy.data.cameras.new('Cam'); c.lens = 84; Cam = bpy.data.objects.new('Cam', c); sc.collection.objects.link(Cam); sc.camera = Cam
sc.render.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = A.samples; sc.render.resolution_x, sc.render.resolution_y = 806, 956; sc.view_settings.look = 'AgX - Punchy'
def shoot(f, path):
    pose(f); az, tilt = drag(f - TURN, MOVES) if f >= TURN else (0, 0); q = f - HIT; j = .035 * math.exp(-q / 5) if q >= 0 and q < 30 else 0
    a, e = R(az - 90), R(7 + tilt); v = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))) * 6.9; Cam.location = AT + v + Vector((j * math.sin(q * 2.9), 0, j * math.cos(q * 3.7))); Cam.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); Rig.rotation_euler[2] = R(az)
    r = sc.render; r.image_settings.file_format = 'PNG'; r.filepath = path + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(path + '.part.png', path)

if A.info:                                         # real numbers and labels for the panel
    ms = [o for o in sc.objects if o.type == 'MESH' and o.name.split('.')[0] not in ('Floor', 'Crystal', 'Spark', 'Wave')]; v = sum(len(o.data.vertices) for o in ms); t = sum(len(p.vertices) - 2 for o in ms for p in o.data.polygons)
    use = {}; [use.setdefault(m.name, o.name.split('.')[0]) for o in ms for m in o.data.materials]; srgb = lambda x: round(255 * (12.92 * x if x <= .0031308 else 1.055 * min(x, 1) ** (1 / 2.4) - .055)); L = []
    names = [q for q in (('red', 'beard', 'fur', 'iron', 'tunic', 'wood') if A.hero == 'viking' else ('mask', 'coat', 'cape', 'brass', 'glass', 'scarf')) if q in use]
    for q in names: i = next(z for z in S.M[q].node_tree.nodes if z.type == 'BSDF_PRINCIPLED').inputs; g = lambda z: round(i[z].default_value, 3); L.append({'name': q, 'color': '#%02x%02x%02x' % tuple(srgb(z) for z in i['Base Color'].default_value[:3]), 'metallic': g('Metallic'), 'roughness': g('Roughness'), 'ior': g('IOR'), 'alpha': g('Alpha'), 'glow': g('Emission Strength') if A.hero == 'doctor' and q == 'glass' else 0})
    open(os.path.join(A.info, 'stats.js'), 'w').write('window.STATS = ' + json.dumps({'objects': len(ms), 'vertices': f'{v:,}', 'triangles': f'{t:,}', 'lens': 84, 'samples': A.samples, 'effects': len(effects), 'blender': bpy.app.version_string, 'materials': L}, indent=1) + ';\n')
    title = 'Viking' if A.hero == 'viking' else 'Plague Doctor'; parts = list(dict.fromkeys(o.name.split('.')[0] for o in ms if o.name.split('.')[0] in use.values() or o.name in ('Head', 'Shield', 'Lantern', 'Hat', 'Staff')))[:9]; sec = TURN / FPS
    scene = {'name': title, 'app': 'My Studio', 'label': 'Python + Blender', 'handle': '@yourname', 'duration': TOTAL / FPS, 'fps': FPS, 'ext': '.png', 'agent': 'console', 'codeFile': 'heroes.py',
        'clips': [{'name': 'Hit', 'dir': 'frames', 'at': 0, 'from': 0, 'count': TURN, 'tracks': [{'name': 'Arm', 'keys': [0, 15, 19, HIT, 40, 62]}, {'name': 'Body', 'keys': [0, 15, HIT, 40, 62]}, {'name': 'FX', 'keys': [HIT, HIT + 9, HIT + 40]}]}, {'name': 'Turn', 'dir': 'frames', 'at': sec, 'from': TURN, 'count': TOTAL - TURN, 'tracks': [{'name': 'Cam', 'keys': [3, 24, 28, 46, 49, 55, 59, 82, 86, 108]}]}],
        'camera': [[0, 1, 50, 50]], 'captions': [[0, ''], [HIT / FPS, 'hit'], [1.9, ''], [sec + .2, 'every side'], [TOTAL / FPS - .3, '']],
        'tree': [[0, 'col', 'Scene Collection'], [1, 'cam', 'Cam'], [1, 'group', title]] + [[2, 'mesh', q] for q in parts], 'materialOrder': [[q, use[q], round(TOTAL / FPS * i / len(names), 2)] for i, q in enumerate(names)],
        'refs': [{'name': 'motion', 'dir': 'frames'}, {'name': 'hit', 'src': 'frames/%04d.png' % (HIT + 4)}, {'name': 'back', 'src': 'frames/%04d.png' % (TURN + 48)}],
        'code': [[0, 'Swing.rotation_euler = key(f, *lift)'], [HIT / FPS, 'effect.update(f)  # frame %d' % HIT], [sec, 'az, tilt = drag(f, MOVES)'], [sec + 2, f'{len(ms)} objects, {t:,} triangles']]}
    open(os.path.join(A.info, 'scene.js'), 'w').write('window.SCENE = ' + json.dumps(scene, indent=1) + ';\n'); print('INFO', len(ms), t)
os.makedirs(A.out, exist_ok=True)
for f in ([int(q) for q in A.still.split(',')] if A.still else range(A.start, TOTAL, A.step)):
    p = os.path.join(A.out, f'{f:04d}.png')
    if A.still or not os.path.exists(p): shoot(f, p)
print('DONE')