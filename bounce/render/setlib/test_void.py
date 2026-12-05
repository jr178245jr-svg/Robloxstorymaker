"""test_void: the empty grey world under the town (saved set; metadata in test_void.json). Look "void" (grey fog).

Built for "end_the_test". A flat grey floor with a darker grid that fades into fog in every direction. Behind the
stage stands a giant white sign on black posts: "TEST TOWN" / "EXPERIMENT #42" (board x -11..11, z 5..14, face at
y -15.6). In front of it, at (0, -9), a grey pedestal with a big red button and an "END TEST" plate on its front
(button top z ~3.1, plate face y -8.15). Press it from the side: stand at (1.9, -9) facing -x (yaw 90).
"""
import sets as S
import sets_school as K
from sets import Batch, mat, plane


def build(rng, lk):
    plane("tv_floor", -900, -900, 900, 900, 0.0, mat("tv_floor", "#9a9ea6", 0.75))
    G = Batch("tv_grid")
    line = mat("tv_line", "#6b7079", 0.8)
    for k in range(-50, 51):
        G.box((k * 4.0, 0, 0.012), (0.12, 400.0, 0.02), line)
        G.box((0, k * 4.0, 0.012), (400.0, 0.12, 0.02), line)
    G.build()

    B = Batch("tv_sign")
    black, white = mat("tv_black", "#15171c", 0.4), mat("tv_white", "#f4f5f7", 0.5)
    for x in (-8.0, 8.0):
        B.box((x, -16.2, 7.0), (0.8, 0.8, 14.0), black)
    B.box((0, -16.0, 9.5), (23.0, 0.5, 9.6), black)
    B.box((0, -15.85, 9.5), (22.0, 0.5, 8.8), white)
    B.build()
    face = -15.55
    K.text("TEST TOWN", (0, face, 11.0), 2.6, "#111318")
    K.text("EXPERIMENT #42", (0, face, 7.3), 1.5, "#dc2626")

    P = Batch("tv_button")
    grey, red = mat("tv_ped", "#5b6069", 0.5), mat("tv_red", "#ef1b1b", 0.3)
    P.box((0, -9.0, 1.3), (1.7, 1.7, 2.6), grey)
    P.box((0, -9.0, 2.68), (2.0, 2.0, 0.16), mat("tv_rim", "#2a2d33", 0.4))
    P.box((0, -9.0, 0.25), (1.8, 1.8, 0.3), mat("tv_haz", "#facc15", 0.5))     # yellow base band
    P.box((0, -8.14, 1.7), (1.3, 0.04, 0.6), black)
    P.build()
    import proplib
    proplib.Kit("tv_btn").sphere(0.62, (0, -9.0, 2.78), "#ef1b1b", scale=(1, 1, 0.55), rough=0.3, emit=0.8)
    K.text("END TEST", (0, -8.1, 1.58), 0.34, "#ffffff", emit=2.0)
