"""town_sign: the big welcome sign at the edge of town (saved set; metadata in town_sign.json). Night by default.

Built for "population_212". Actors stand on the grass verge around the origin. Right behind them (y -6) stands a
big green road sign on two posts: "WELCOME TO MAPLE HOLLOW" on top, a population line, and a lower white panel full
of hand-written names. The population NUMBER is not built here: put it on the board with a plan "signs" entry at
pos [-4.0, -5.45, 6.2] (size 0.9; +x is screen-left) and swap it per beat (212 -> 211 -> 210 ...). Behind the sign runs the road
(y -16), with houses and lit windows beyond it, street lamps and pines all around.

Board face: x -8..8, z 3.2..10.6, front at y -5.7. Names panel: x -7.2..7.2, z 3.6..5.5.
"""
import math

import sets as S
import sets_school as K
import maze_kit as M
from sets import Batch, mat, emit_mat, plane


def build(rng, lk):
    night = lk.get("name") == "night" or bool(lk.get("night"))
    plane("ts_grass", -900, -900, 900, 900, 0.0, S.grass_mat("ts_grass"))
    G = Batch("ts_ground")
    G.box((0, -16.0, 0.03), (900.0, 12.0, 0.06), S.asphalt_mat("ts_road"))
    line = mat("ts_line", "#f5d142", 0.6)
    for k in range(-40, 41):
        G.box((k * 8.0, -16.0, 0.07), (4.0, 0.35, 0.02), line)
    G.box((0, -9.4, 0.05), (900.0, 1.2, 0.1), S.concrete_mat("ts_curb"))
    G.box((0, -23.4, 0.05), (900.0, 2.8, 0.1), S.concrete_mat("ts_walk2"))
    G.build()

    # the sign
    green, white = mat("ts_green", "#1f7a46", 0.45), mat("ts_white", "#f8fafc", 0.5)
    post = mat("ts_post", "#9aa3ad", 0.35)
    B = Batch("ts_sign")
    for x in (-6.0, 6.0):
        B.box((x, -6.4, 5.4), (0.6, 0.6, 10.8), post)
    B.box((0, -6.0, 6.9), (16.6, 0.5, 8.0), white)            # white border
    B.box((0, -5.95, 6.9), (16.0, 0.5, 7.4), green)
    B.box((0, -5.82, 4.55), (14.4, 0.2, 1.9), white)          # names panel
    B.build()
    face = -5.62
    K.text("WELCOME TO", (0, face, 9.75), 0.85, "#ffffff")
    K.text("MAPLE HOLLOW", (0, face, 8.45), 1.55, "#ffffff")
    K.text("POPULATION", (2.2, face, 6.25), 1.0, "#ffffff")       # screen-left (+x reads left from the camera)
    names = ["MIA  BEN  ZOE  DEX  IVY  MILO  NORA  THEO",
             "TESS  JAX  REMY  SKYE  ROSA  GARY  FOGG"]
    for k, row in enumerate(names):
        K.text(row, (0, -5.70, 5.0 - k * 0.8), 0.5, "#1e293b", extrude=0.02)

    # street lamps along the verge and the road
    for x in (-22.0, 22.0):
        K.place("lamp", (x, -8.2, 0.1), yaw=180, scale=1.0, occ=True)
    for x in (-48.0, 0.0, 48.0):
        K.place("lamp", (x, -22.4, 0.1), yaw=0, scale=1.0)

    # houses across the road, with lit windows
    H = Batch("ts_houses")
    m = M.materials(lk)
    spots = [(x, -36.0 - rng.uniform(0, 6), 0, rng.uniform(0.9, 1.15)) for x in (-54.0, -34.0, -14.0, 8.0, 30.0, 52.0)]
    spots += [(x, -64.0, 0, 1.1) for x in (-44.0, -4.0, 38.0)]
    M.houses(H, m, rng, spots, night=night)
    H.build()

    # low wooden fence on the verge, sides only (clear of the sign and the stage)
    F = Batch("ts_fence")
    wood = mat("ts_fence", "#a87443", 0.8)
    for side in (-1, 1):
        for k in range(10):
            F.box((side * (16.0 + k * 2.4), -8.0, 0.9), (0.35, 0.35, 1.8), wood)
        F.box((side * 26.8, -8.0, 1.3), (22.0, 0.25, 0.3), wood)
    F.build()

    # pines around, clear of the camera lane (+y) and the road
    T = Batch("ts_pines")
    leaf, trunk = mat("ts_pine", "#2f6b48", 0.85), mat("ts_trunk", "#6e4528", 0.9)
    for i in range(60):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(24, 120)
        x, y = math.cos(a) * r, math.sin(a) * r
        if -26 < y < -6 or (y > -6 and abs(x) < 22 + 0.4 * max(y, 0)):
            continue
        if any(abs(x - sx) < 9 and abs(y - sy) < 9 for (sx, sy, _, _) in spots):
            continue
        S.lowpoly_pine(T, x, y, rng.uniform(0.8, 1.3), leaf, trunk, rot=rng.uniform(0, 6.28))
    T.build()

    if night:
        try:
            import bpy
            for (x, y, z, e) in ((0.0, -2.5, 12.0, 1100.0),):            # light on the sign face
                L = bpy.data.lights.new("ts_signlight", "POINT")
                L.energy = e
                L.color = (1.0, 0.95, 0.85)
                L.shadow_soft_size = 2.0
                ob = bpy.data.objects.new("ts_signlight", L)
                bpy.context.scene.collection.objects.link(ob)
                ob.location = (x, y, z)
            for x in (-22.0, 22.0):
                L = bpy.data.lights.new("ts_lamp", "POINT")
                L.energy = 700.0
                L.color = (1.0, 0.85, 0.6)
                L.shadow_soft_size = 1.5
                ob = bpy.data.objects.new("ts_lamp", L)
                bpy.context.scene.collection.objects.link(ob)
                ob.location = (x, -7.0, 7.5)
        except Exception:
            pass
        M.fill_lights([(-7.0, 12.0, 7.0, 1400.0), (7.0, 12.0, 7.0, 1400.0), (0.0, 4.0, 9.0, 700.0),
                       (0.0, -3.0, 7.0, 900.0)])
