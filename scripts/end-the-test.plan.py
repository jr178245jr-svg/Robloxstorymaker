"""Writes bounce/clips/end_the_test/plan.json for "End the Test"."""
import json, math, os

CLIP = "/home/user/Robloxstorymaker/bounce/clips/end_the_test"
words = open(os.path.join(CLIP, "script.txt")).read().split()
YEL = "#facc15"


def sign(text, show=0, hide=None, pos=None, over=None, color=YEL, size=1.0, sfx="none", z=None):
    s = {"text": text, "show": show, "color": color, "size": size, "sfx": sfx}
    if over:
        s["over"] = over
        if z:
            s["z"] = z
    else:
        s["pos"] = pos
    if hide is not None:
        s["hide"] = hide
    return s


def mayor(i="mh", at=(0, -45, 0), scale=9.0, glitch=False, **kw):
    d = {"id": i, "style": "mayorhead:glitch" if glitch else "mayorhead", "at": list(at), "scale": scale}
    d.update(kw)
    return d


def mframe(at=(0, -45), z=8.0, scale=9.0):
    """invisible box around the floating head, for "prop:mayor" shots"""
    return {"name": "mayor", "pos": [at[0], at[1], z], "size": [4.2 * scale, 4.2 * scale, 5.6 * scale]}


ME = "me"
B = []
# 0 hook: In this town, everyone gets a superpower at ten, or gets deleted.
B.append(dict(n=12, set="school_front",
    place={"jax": [-6, 1, 20], "june": [6, 1, -20], "theo": [0, -1, 0]},
    do=[{"who": "jax", "do": "fly", "h": 6, "at": 0, "dur": 0.8},
        {"who": "june", "do": "fly", "h": 4, "at": "w2", "dur": 0.6},
        {"who": "june", "do": "face", "face": "joy", "at": 0}, {"who": "jax", "do": "face", "face": "smug", "at": 0},
        {"who": "theo", "do": "face", "face": "terror", "at": "w9"},
        {"who": "theo", "do": "sink", "to": 7, "dur": 0.7, "at": "w10", "slam": True},
        {"who": "jax", "do": "sparkle", "on": "jax", "z": 8, "at": "w6", "pose": False}],
    shots=[{"at": 0, "on": "jax", "size": "medium", "height": "ground", "az": 10},
           {"at": "w4", "on": ["jax", "june", "theo"], "size": "medium", "az": 0, "world_az": True},
           ],
    life=[0, 0]))
# 1 Jax flies to school every morning.
B.append(dict(n=6, set="school_front",
    place={"jax": [-12, 6, -90]},
    flying={"jax": 5},
    do=[{"who": "jax", "do": "walk", "to": [10, 2], "at": 0}, {"who": "jax", "do": "face", "face": "joy", "at": 0}],
    shots=[{"at": 0, "on": "jax", "size": "medium", "az": 0, "follow": True}],
    bus="w3", life=[3, 1]))
# 2 Mia turns into a ladybug when she sneezes.
B.append(dict(n=8, set="school_hall",
    place={"mia": [0, 0, 0]},
    turkeys=[{"id": "lb", "style": "ladybug", "at": "mia", "show": "w7", "scale": 0.9}],
    do=[{"who": "mia", "do": "face", "face": "sus", "at": "w4"},
        {"who": "mia", "do": "turkey", "id": "lb", "at": "w7"},
        {"who": "mia", "do": "sfx", "name": "boing", "gain": 0.6, "at": "w7"}],
    shots=[{"at": 0, "on": "mia", "size": "close", "az": 10}, {"at": "w6", "on": {"x": 0, "y": 0}, "size": "medium", "height": "chest"}],
    life=[0, 0]))
# 3 Grandma sinks through the floor whenever she wants.
B.append(dict(n=8, set="dining_room",
    place={"grandma": [0, 0, 0]},
    do=[{"who": "grandma", "do": "face", "face": "smug", "at": 0},
        {"who": "grandma", "do": "sink", "to": 2.5, "at": "w1", "dur": 0.5},
        {"who": "grandma", "do": "sink", "to": 7.5, "at": "w5", "dur": 0.6}],
    shots=[{"at": 0, "on": "grandma", "size": "medium", "az": 0}],
    life=[0, 0]))
# 4 Coach Gary can jump over the whole school.
B.append(dict(n=8, set="school_front",
    place={"gary": [-4, 4, 0]},
    do=[{"who": "gary", "do": "face", "face": "smug", "at": 0},
        {"who": "gary", "do": "jump", "dx": 0, "dy": -26, "height": 18, "at": "w3"}],
    shots=[{"at": 0, "on": "gary", "size": "medium", "az": 0},
           {"at": "w3", "on": {"x": -4, "y": -6}, "size": "wide", "height": "ground"}],
    life=[0, 0]))
# 5 My dad shoots sparkles out of his hands, which is mostly useless.
B.append(dict(n=12, set="driveway",
    place={"dad": [-2, 0, 20], ME: [3, 1, -20]},
    do=[{"who": "dad", "do": "sparkle", "at": "w3", "face": "joy"},
        {"who": "dad", "do": "sparkle", "at": "w6", "face": "joy", "pose": False},
        {"who": ME, "do": "pose", "pose": "shrug", "face": "sus", "at": "w9"}],
    not_shown={"hands": "the sparkles burst from his hands (arms out)"},
    shots=[{"at": 0, "on": "dad", "size": "medium", "az": 0}, {"at": "w8", "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
# 6 But if you turn ten with no power, the floor eats you.
B.append(dict(n=12, set="school_front",
    place={"theo": [0, 0, 0], "mia": [-5, 2, -40], "jax": [5, 2, 40]},
    do=[{"who": "theo", "do": "pose", "pose": "shrug", "face": "sad", "at": "w3"},
        {"who": "theo", "do": "face", "face": "terror", "at": "w9"},
        {"who": "theo", "do": "sink", "to": 7, "dur": 0.6, "at": "w10", "slam": True},
        {"who": "mia", "do": "shock", "face": "shock", "at": "w11"},
        {"who": "jax", "do": "shock", "face": "shock", "at": "w11"}],
    shots=[{"at": 0, "on": "theo", "size": "medium", "az": 0},
           {"at": "w9", "on": ["theo", "mia", "jax"], "size": "wide", "az": 0, "world_az": True}],
    life=[0, 0]))
# 7 Nobody has ever come back.
B.append(dict(n=5, set="school_front",
    place={"mia": [-3, 2, -30], "jax": [3, 2, 30]},
    do=[{"who": "mia", "do": "face", "face": "sad", "at": 0}, {"who": "jax", "do": "face", "face": "sad", "at": 0},
        {"who": "mia", "do": "look", "turn": 0, "nod": 20, "at": 0}],
    shots=[{"at": 0, "on": ["mia", "jax"], "size": "medium", "az": 0, "world_az": True}],
    life=[0, 0]))
# 8 I turned ten yesterday.
B.append(dict(n=4, set="dining_room",
    place={ME: [0, 0, 0]},
    do=[{"who": ME, "do": "pose", "pose": "both_arms_up", "face": "joy", "at": "w1"}],
    shots=[{"at": 0, "on": ME, "size": "medium", "az": 0}],
    life=[0, 0]))
# 9 Nothing happened.  10 Not one sparkle.
B.append(dict(n=2, set="dining_room",
    place={ME: [0, 0, 0]},
    do=[{"who": ME, "do": "face", "face": "sus", "at": 0}],
    shots=[{"at": 0, "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
B.append(dict(n=3, set="dining_room",
    place={ME: [0, 0, 0]},
    do=[{"who": ME, "do": "pose", "pose": "shrug", "face": "sad", "at": 0}],
    not_shown={"sparkle": "no sparkle: that is the joke"},
    shots=[{"at": 0, "on": ME, "size": "medium", "az": 15}],
    life=[0, 0]))
# 11 Jax laughed at me all week.
B.append(dict(n=6, set="school_hall",
    place={"jax": [-2.5, 0, -60], ME: [2.5, 0, 60]},
    do=[{"who": "jax", "do": "point", "xy": [2.5, 0], "face": "grin", "at": "w0"},
        {"who": ME, "do": "face", "face": "sad", "at": "w1"}],
    shots=[{"at": 0, "on": "jax", "size": "medium", "az": 0}, {"at": "w4", "on": ME, "size": "close", "az": -35}],
    life=[0, 0]))
# 12 I tried flying off my bed.  13 Face first.
B.append(dict(n=8, set="bedroom",
    place={ME: [-4.5, 3, -20]},
    do=[{"who": ME, "do": "face", "face": "smug", "at": 0},
        {"who": ME, "do": "pose", "pose": "both_arms_up", "at": "w1"},
        {"who": ME, "do": "fly", "h": 2.5, "at": "w2", "dur": 0.4},
        {"who": ME, "do": "land", "at": "w4", "dur": 0.3},
        {"who": ME, "do": "fall", "at": "w6", "face": "dizzy"}],
    shots=[{"at": 0, "on": ME, "size": "wide", "az": 0}],
    life=[0, 0]))
# 14 I tried sinking through the floor.  15 Just a bump.
B.append(dict(n=9, set="bedroom",
    place={ME: [0, 1, 0]},
    do=[{"who": ME, "do": "pose", "pose": "think", "face": "sus", "at": 0},
        {"who": ME, "do": "hop", "at": "w3"},
        {"who": ME, "do": "sink", "to": 0.25, "at": "w4", "slam": True},
        {"who": ME, "do": "sink", "to": 0.0, "at": "w7", "dur": 0.3},
        {"who": ME, "do": "face", "face": "dizzy", "at": "w6"}],
    shots=[{"at": 0, "on": ME, "size": "medium", "az": 0}, {"at": "w6", "on": ME, "size": "close", "az": 15}],
    life=[0, 0]))
# 16 Dad tried sparkling a power into me.
B.append(dict(n=7, set="bedroom",
    place={"dad": [-2.6, 1, -60], ME: [2.6, 1, 60]},
    do=[{"who": "dad", "do": "sparkle", "on": ME, "at": "w2", "face": "joy"},
        {"who": "dad", "do": "sparkle", "on": ME, "at": "w5", "pose": False},
        {"who": ME, "do": "face", "face": "sus", "at": 0}],
    shots=[{"at": 0, "on": ["dad", ME], "size": "medium", "az": 0, "world_az": True}],
    life=[0, 0]))
# 17 Now I'm just sparkly.
B.append(dict(n=4, set="bedroom",
    place={ME: [0, 1, 0]},
    do=[{"who": ME, "do": "sparkle", "on": ME, "at": 0.1, "z": 3.0, "n": 8, "pose": False},
        {"who": ME, "do": "sparkle", "on": ME, "at": "w2", "z": 2.0, "n": 6, "pose": False},
        {"who": ME, "do": "pose", "pose": "arms_crossed", "face": "angry", "at": "w1", "keep": True}],
    shots=[{"at": 0, "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
# 18 My best friend Lily got flying on her birthday.
B.append(dict(n=9, set="park",
    place={"lily": [0, 0, 0], ME: [5, 2, -40]},
    do=[{"who": "lily", "do": "face", "face": "joy", "at": 0},
        {"who": "lily", "do": "fly", "h": 4, "at": "w4", "dur": 0.7},
        {"who": "lily", "do": "pose", "pose": "both_arms_up", "at": "w5"},
        {"who": ME, "do": "face", "face": "joy", "at": "w6"}],
    not_shown={"birthday": "no cake: her flying is the birthday gift"},
    shots=[{"at": 0, "on": "lily", "size": "medium", "az": 0}, {"at": "w5", "on": ["lily", ME], "size": "wide", "az": 0, "world_az": True}],
    life=[0, 0]))
# 19 "You'll get one," she said.  20 "Everyone does."
B.append(dict(n=7, set="park",
    place={"lily": [-2.4, 0, -60], ME: [2.4, 0, 60]},
    do=[{"who": "lily", "do": "face", "face": "happy", "at": 0},
        {"who": "lily", "do": "nod", "at": "w5"}, {"who": ME, "do": "face", "face": "sad", "at": 0}],
    shots=[{"at": 0, "on": "lily", "size": "close", "az": 0}, {"at": "w5", "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
# 21 Then Grandma whispered something weird.
B.append(dict(n=5, set="dining_room",
    place={"grandma": [-2.4, 0, -60], ME: [2.4, 0, 60]},
    do=[{"who": "grandma", "do": "face", "face": "sus", "at": 0}, {"who": ME, "do": "face", "face": "sus", "at": "w3"},
        {"who": "grandma", "do": "look", "turn": 0, "nod": 12, "at": "w1"}],
    shots=[{"at": 0, "on": ["grandma", ME], "size": "medium", "az": 0, "world_az": True}],
    life=[0, 0]))
# 22 "If you ever sink too deep, you'll see what's under the town."
B.append(dict(n=12, set="dining_room",
    place={"grandma": [-2.4, 0, -60], ME: [2.4, 0, 60]},
    do=[{"who": "grandma", "do": "point", "xy": [0, 2], "face": "sus", "at": "w3"},
        {"who": ME, "do": "face", "face": "shock", "at": "w9"}],
    not_shown={"sink": "Grandma only says it here"},
    shots=[{"at": 0, "on": "grandma", "size": "close", "az": 0}, {"at": "w8", "on": ME, "size": "close", "az": -35}],
    life=[0, 0]))
# 23 That night, the Mayor's giant face rose over the houses.
TS = {ME: [0, 3, 0], "mom": [-4, 4, 15], "dad": [4, 4, -15]}
B.append(dict(n=10, set="town_sign",
    place=dict(TS),
    turkeys=[mayor(z_keys=[[0, -60], ["w4", -60], ["w8", 8]])],
    frames=[mframe()],
    do=[{"who": k, "do": "face", "face": "terror", "at": "w7"} for k in TS]
       + [{"who": ME, "do": "sfx", "name": "rise", "gain": 0.8, "at": "w4"}],
    shots=[{"at": 0, "on": ME, "size": "wide", "height": "ground", "az": 0},
           {"at": "w8", "on": list(TS), "size": "medium", "az": 0, "world_az": True}],
    life=[0, 0]))
# 24 "No power," it boomed. 25 "Midnight. 26 Or you're deleted."
B.append(dict(n=8, set="town_sign",
    place=dict(TS),
    turkeys=[mayor(z=8)],
    frames=[mframe(z=8)],
    do=[{"who": ME, "do": "face", "face": "terror", "at": 0},
        {"who": ME, "do": "sfx", "name": "thud", "gain": 0.7, "at": "w2"}],
    shots=[{"at": 0, "on": ME, "size": "wide", "height": "ground", "az": 0},
           {"at": "w5", "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
# 27 A huge number lit up the sky. Three hours.
B.append(dict(n=9, set="town_sign",
    place=dict(TS),
    turkeys=[mayor(z=8)],
    frames=[mframe(z=8)],
    signs=[sign("3 HOURS", "w1", pos=[0, -20, 40], size=4.0, sfx="ding")],
    do=[{"who": ME, "do": "face", "face": "shock", "at": "w2"}],
    shots=[{"at": 0, "on": ME, "size": "wide", "height": "ground", "az": 0}],
    life=[0, 0]))
# 29 Mom hid me in my bedroom.
B.append(dict(n=6, set="bedroom", look="night",
    place={"mom": [6.5, -2, 0], ME: [2, -4, 0]},
    do=[{"who": ME, "do": "walk", "to": [-3, 1], "at": 0},
        {"who": "mom", "do": "walk", "to": [2.5, 4], "at": 0},
        {"who": "mom", "do": "face", "face": "worried", "at": 0}, {"who": ME, "do": "face", "face": "worried", "at": 0}],
    shots=[{"at": 0, "on": [ME, "mom"], "size": "wide", "az": 0, "world_az": True}],
    life=[0, 0]))
# 30 Dad guarded the door, sparkling at nothing.
B.append(dict(n=7, set="bedroom", look="night",
    place={"dad": [-3, 6, 0]},
    do=[{"who": "dad", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0},
        {"who": "dad", "do": "sparkle", "at": "w4", "face": "sus"}],
    shots=[{"at": 0, "on": "dad", "size": "medium", "az": 0}],
    life=[0, 0]))
# 31 Grandma baked cookies, because that's what she does when she's scared.
B.append(dict(n=11, set="dining_room", look="interior",
    place={"grandma": [0, 0, 0]},
    props=[{"prop": "cookie_jar", "on": "dining_table"}],
    do=[{"who": "grandma", "do": "hold", "item": "cookie", "at": "w1", "until": "w10"},
        {"who": "grandma", "do": "face", "face": "worried", "at": "w6"}],
    not_shown={"baked": "the cookies are done: jar on the table, one in her hand"},
    shots=[{"at": 0, "on": "grandma", "size": "medium", "az": 0}, {"at": "w5", "on": "grandma", "size": "close", "az": 10}],
    life=[0, 0]))
# 32 Two hours.
B.append(dict(n=2, set="town_sign",
    place={ME: [0, 3, 0]},
    turkeys=[mayor(z=8)],
    frames=[mframe(z=8)],
    signs=[sign("2 HOURS", 0, pos=[0, -20, 40], size=4.0, sfx="ding")],
    shots=[{"at": 0, "on": ME, "size": "wide", "height": "ground", "az": 0}],
    life=[0, 0]))
# 33 Lily flew in through the window.
B.append(dict(n=6, set="bedroom", look="night",
    place={"lily": [9, -6, 60], ME: [-3, 0, -40]},
    flying={"lily": 4},
    do=[{"who": "lily", "do": "walk", "to": [2, 0], "at": 0},
        {"who": "lily", "do": "land", "at": "w4"},
        {"who": ME, "do": "face", "face": "shock", "at": "w2"}],
    shots=[{"at": 0, "on": "lily", "size": "wide", "az": 0, "follow": True}],
    life=[0, 0]))
# 34 "I'm not leaving," she said.
B.append(dict(n=5, set="bedroom", look="night",
    place={"lily": [2, 0, 30], ME: [-3, 0, -40]},
    do=[{"who": "lily", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0, "keep": True}],
    shots=[{"at": 0, "on": "lily", "size": "close", "az": 0}],
    life=[0, 0]))
# 35 One hour.
B.append(dict(n=2, set="town_sign",
    place={ME: [0, 3, 0]},
    turkeys=[mayor(z=8)],
    frames=[mframe(z=8)],
    signs=[sign("1 HOUR", 0, pos=[0, -20, 40], size=4.0, color="#ef4444", sfx="ding")],
    shots=[{"at": 0, "on": ME, "size": "wide", "height": "ground", "az": 0}],
    life=[0, 0]))
# 36 At midnight, the floor started swallowing me.
BR = {ME: [0, 1, 0], "mom": [-4, 2, -50], "dad": [4, 2, 50], "lily": [2.6, -1.5, 40]}
B.append(dict(n=7, set="bedroom", look="night",
    place=dict(BR),
    do=[{"who": ME, "do": "sink", "to": 1.4, "at": "w4", "dur": 0.8, "slam": True},
        {"who": ME, "do": "face", "face": "terror", "at": "w4"},
        {"who": "mom", "do": "shock", "face": "terror", "at": "w5"},
        {"who": "dad", "do": "shock", "face": "terror", "at": "w5"}],
    shots=[{"at": 0, "on": ME, "size": "medium", "az": 0}, {"at": "w4", "on": ME, "size": "wide", "height": "high", "az": 0}],
    life=[0, 0]))
# 37 Mom pulled.  38 Dad pulled.
B.append(dict(n=4, set="bedroom", look="night",
    place={ME: [0, 1, 0], "mom": [-2.5, 1.6, -70], "dad": [2.5, 1.6, 70]},
    sink={ME: 1.4},
    do=[{"who": "mom", "do": "pose", "pose": "hold_forward", "face": "worried", "at": 0, "keep": True},
        {"who": "dad", "do": "pose", "pose": "hold_forward", "face": "worried", "at": "w2", "keep": True},
        {"who": ME, "do": "face", "face": "terror", "at": 0},
        {"who": ME, "do": "sink", "to": 2.2, "at": "w3", "dur": 0.6}],
    contacts=[[ME, "mom", 0, "end"], [ME, "dad", 0, "end"]],
    shots=[{"at": 0, "on": [ME, "mom", "dad"], "size": "wide", "height": "high", "az": 0, "world_az": True}],
    life=[0, 0]))
# 39 Lily grabbed my hand, and she sank with me.
B.append(dict(n=9, set="bedroom", look="night",
    place={ME: [0, 1, 0], "lily": [2.6, 1.2, 70]},
    sink={ME: 2.2},
    do=[{"who": "lily", "do": "pose", "pose": "hold_forward", "face": "angry", "at": "w1", "keep": True},
        {"who": ME, "do": "face", "face": "terror", "at": 0},
        {"who": ME, "do": "sink", "to": 8, "at": "w6", "dur": 0.9},
        {"who": "lily", "do": "sink", "to": 8, "at": "w6", "dur": 0.9}],
    contacts=[[ME, "lily", "w1", "end"]],
    shots=[{"at": 0, "on": [ME, "lily"], "size": "medium", "az": 0, "world_az": True},
           {"at": "w5", "on": [ME, "lily"], "size": "wide", "height": "high", "az": 0, "world_az": True}],
    life=[0, 0]))
# 40 We dropped through the ground and landed somewhere grey.
TV = {ME: [-4, 2, -20], "lily": [4, 2, 20]}
B.append(dict(n=9, set="test_void",
    place=dict(TV),
    do=[{"who": ME, "do": "drop", "height": 14, "at": "w6"}, {"who": "lily", "do": "drop", "height": 14, "at": "w6"},
        {"who": ME, "do": "face", "face": "dizzy", "at": "w6"}, {"who": "lily", "do": "face", "face": "dizzy", "at": "w6"}],
    not_shown={"landed": "they drop out of the sky and slam into the floor"},
    shots=[{"at": 0, "on": {"x": 0, "y": 2}, "size": "wide", "height": "high"},
           {"at": "w7", "on": [ME, "lily"], "size": "wide", "az": 0, "world_az": True}],
    life=[0, 0]))
# 41 Flat. 42 Empty. 43 No houses. 44 No trees.
B.append(dict(n=2, set="test_void", place=dict(TV),
    do=[{"who": ME, "do": "get_up", "at": 0}, {"who": "lily", "do": "get_up", "at": 0}],
    shots=[{"at": 0, "on": {"x": 0, "y": 20}, "size": "wide", "height": "high"}], life=[0, 0]))
B.append(dict(n=4, set="test_void", place=dict(TV),
    do=[{"who": ME, "do": "look", "turn": 40, "at": 0}, {"who": "lily", "do": "look", "turn": -40, "at": 0},
        {"who": ME, "do": "face", "face": "shock", "at": 0}, {"who": "lily", "do": "face", "face": "worried", "at": 0}],
    not_shown={"houses": "the point: there are none", "trees": "the point: there are none"},
    shots=[{"at": 0, "on": [ME, "lily"], "size": "medium", "az": 30, "world_az": True},
           {"at": "w2", "on": [ME, "lily"], "size": "wide", "height": "high", "az": -40, "world_az": True}],
    life=[0, 0]))
# 45 Just a giant sign. 46 Test Town. 47 Experiment number forty two.
B.append(dict(n=4, set="test_void", place=dict(TV, me=[-2, 2, 170], lily=[2, 2, -170]),
    do=[{"who": ME, "do": "face", "face": "shock", "at": 0}],
    shots=[{"at": 0, "on": {"x": 0, "y": -15}, "size": "wide", "height": "high"}], life=[0, 0]))
B.append(dict(n=6, set="test_void", place=dict(TV),
    shots=[{"at": 0, "on": {"x": 0, "y": -15}, "size": "medium", "height": "high"}], life=[0, 0]))
# 48 Lily looked around and whispered, "Where are we?"
B.append(dict(n=8, set="test_void", place=dict(TV),
    do=[{"who": "lily", "do": "look", "turn": -45, "at": 0}, {"who": "lily", "do": "look", "turn": 30, "at": "w2"},
        {"who": "lily", "do": "face", "face": "worried", "at": 0}],
    shots=[{"at": 0, "on": "lily", "size": "close", "az": 0}],
    life=[0, 0]))
# 49 That's when I realized our town wasn't real. 50 It was a simulation.
B.append(dict(n=12, set="test_void", place=dict(TV),
    do=[{"who": ME, "do": "pose", "pose": "think", "face": "sus", "at": 0},
        {"who": ME, "do": "shock", "face": "shock", "at": "w8"}],
    shots=[{"at": 0, "on": ME, "size": "close", "az": 0}, {"at": "w8", "on": [ME, "lily"], "size": "wide", "height": "high", "az": 0, "world_az": True}],
    life=[0, 0]))
# 51 Every power, every rule, every person was a test.
B.append(dict(n=9, set="test_void", place=dict(TV),
    do=[{"who": ME, "do": "pose", "pose": "hands_on_head", "face": "terror", "at": "w2"}],
    shots=[{"at": 0, "on": {"x": 0, "y": -15}, "size": "medium", "height": "high"}, {"at": "w5", "on": ME, "size": "medium", "az": 0}],
    life=[0, 0]))
# 52 And the Mayor was the one running it.
B.append(dict(n=8, set="test_void", place=dict(TV),
    do=[{"who": ME, "do": "face", "face": "angry", "at": "w2"}],
    not_shown={"running": "running = in charge of the town, not a run"},
    shots=[{"at": 0, "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
# 53 His giant face rose up over the grey.
VM = dict(at=(0, -40, 0))
B.append(dict(n=8, set="test_void", place=dict(TV),
    turkeys=[mayor(**VM, scale=6.0, z_keys=[[0, -40], ["w2", -40], ["w6", 12]])],
    frames=[mframe(at=(0, -40), z=12, scale=6.0)],
    do=[{"who": ME, "do": "face", "face": "terror", "at": "w5"}, {"who": "lily", "do": "face", "face": "terror", "at": "w5"},
        {"who": ME, "do": "sfx", "name": "rise", "gain": 0.8, "at": "w2"}],
    shots=[{"at": 0, "on": [ME, "lily"], "size": "wide", "height": "ground", "az": 0, "world_az": True}],
    life=[0, 0]))
# 54 "You were never supposed to see this," it boomed.
B.append(dict(n=9, set="test_void", place=dict(TV),
    turkeys=[mayor(**VM, scale=6.0, z=12)],
    frames=[mframe(at=(0, -40), z=12, scale=6.0)],
    shots=[{"at": 0, "on": "prop:mayor", "size": "medium", "height": "chest"}],
    life=[0, 0]))
# 55 Lily tried to fly. 56 Nothing happened.
B.append(dict(n=6, set="test_void", place=dict(TV),
    do=[{"who": "lily", "do": "pose", "pose": "both_arms_up", "face": "angry", "at": "w1"},
        {"who": "lily", "do": "fly", "h": 0.6, "at": "w2", "dur": 0.25},
        {"who": "lily", "do": "land", "at": "w3", "dur": 0.2},
        {"who": "lily", "do": "pose", "pose": "shrug", "face": "sad", "at": "w4"}],
    shots=[{"at": 0, "on": "lily", "size": "medium", "az": 0}],
    life=[0, 0]))
# 57 Powers don't work down here.
B.append(dict(n=5, set="test_void", place=dict(TV),
    do=[{"who": "lily", "do": "face", "face": "cry", "at": 0}],
    shots=[{"at": 0, "on": "lily", "size": "close", "az": 0}],
    life=[0, 0]))
# 58 But I never had a power, so I never needed one.
B.append(dict(n=11, set="test_void", place=dict(TV),
    do=[{"who": ME, "do": "face", "face": "smug", "at": "w5"},
        {"who": ME, "do": "pose", "pose": "hips", "at": "w6"}],
    shots=[{"at": 0, "on": ME, "size": "close", "az": 0}, {"at": "w6", "on": ME, "size": "medium", "height": "ground", "az": 0}],
    life=[0, 0]))
# 59 I ran. 60 The face chased me across the grey.
B.append(dict(n=9, set="test_void",
    place={ME: [-10, -6, 0]},
    turkeys=[mayor(at=(-40, -40, 0), scale=6.0, z=12, walk=[["w2", 10, -36]], speed=9.0)],
    do=[{"who": ME, "do": "run", "to": [6, 8], "at": 0}, {"who": ME, "do": "face", "face": "terror", "at": 0}],
    shots=[{"at": 0, "on": ME, "size": "wide", "az": 0, "follow": True}],
    life=[0, 0]))
# 61 It was fast, but it kept glitching.
B.append(dict(n=7, set="test_void", place={},
    turkeys=[mayor(at=(0, -40, 0), scale=6.0, z=12, hide="w4"),
             mayor("mg", at=(0, -40, 0), scale=6.0, z=12, glitch=True, show="w4", hide="w5"),
             mayor("mh2", at=(0, -40, 0), scale=6.0, z=12, show="w5", hide="w6"),
             mayor("mg2", at=(0, -40, 0), scale=6.0, z=12, glitch=True, show="w6")],
    frames=[mframe(at=(0, -40), z=12, scale=6.0)],
    sfx=[["ui_pop", "w4", 0.6], ["ui_pop", "w6", 0.6]],
    shots=[{"at": 0, "on": "prop:mayor", "size": "medium", "height": "chest"}],
    life=[0, 0]))
# 62 I ran straight to the big red button under the sign.
B.append(dict(n=11, set="test_void",
    place={ME: [12, 4, 120]},
    do=[{"who": ME, "do": "run", "to": [1.9, -8.6], "at": 0}, {"who": ME, "do": "face", "face": "angry", "at": 0},
        {"who": ME, "do": "turn", "yaw": 90, "at": "w9"}],
    shots=[{"at": 0, "on": ME, "size": "wide", "az": 0, "follow": True},
           {"at": "w6", "on": {"x": 0, "y": -9}, "size": "medium", "height": "chest"}],
    life=[0, 0]))
# 63 It said, "End test."
B.append(dict(n=4, set="test_void", place={ME: [1.9, -8.6, 90]},
    shots=[{"at": 0, "on": {"x": 0, "y": -8.6}, "size": "close", "height": "chest"}],
    life=[0, 0]))
# 64 I pressed it as hard as I could.
B.append(dict(n=8, set="test_void", place={ME: [1.9, -8.6, 90]},
    do=[{"who": ME, "do": "pose", "pose": "hold_forward", "face": "angry", "at": "w1", "keep": True},
        {"who": ME, "do": "sfx", "name": "thud", "gain": 0.9, "at": "w1+0.15"},
        {"who": ME, "do": "sparkle", "on": ME, "at": "w2", "z": 3, "pose": False}],
    shots=[{"at": 0, "on": ME, "size": "medium", "az": 0}, {"at": "w4", "on": ME, "size": "close", "az": 0}],
    life=[0, 0]))
# 65 Up in town, every power shut off at once.
B.append(dict(n=9, set="school_front",
    place={"mia": [-5, 1, 20], "gary": [5, 1, -20], "jax": [0, 3, 0]},
    flying={"jax": 6},
    do=[{"who": k, "do": "face", "face": "shock", "at": "w6"} for k in ("mia", "gary", "jax")]
       + [{"who": "jax", "do": "sfx", "name": "thud", "gain": 0.6, "at": "w5"}],
    shots=[{"at": 0, "on": ["mia", "gary", "jax"], "size": "wide", "az": 0, "world_az": True}],
    life=[0, 0]))
# 66 Jax fell out of the sky into a bush.
B.append(dict(n=9, set="school_front",
    place={"jax": [6, -4, 0]},
    flying={"jax": 8},
    do=[{"who": "jax", "do": "face", "face": "terror", "at": 0},
        {"who": "jax", "do": "land", "at": "w1", "dur": 0.5},
        {"who": "jax", "do": "fall", "at": "w8", "face": "dizzy"}],
    props=[{"prop": "bush", "pos": [6, -6.5, 0]}],
    shots=[{"at": 0, "on": "jax", "size": "wide", "height": "ground", "az": 0},
           {"at": "w7", "on": "prop:bush", "size": "medium", "height": "chest"}],
    life=[0, 0]))
# 67 Mia sneezed and stayed Mia.
B.append(dict(n=5, set="school_hall", place={"mia": [0, 0, 0]},
    do=[{"who": "mia", "do": "face", "face": "sus", "at": 0}, {"who": "mia", "do": "hop", "at": "w1"},
        {"who": "mia", "do": "face", "face": "joy", "at": "w3"}],
    shots=[{"at": 0, "on": "mia", "size": "close", "az": 0}],
    life=[0, 0]))
# 68 Coach Gary jumped and went nowhere.
B.append(dict(n=6, set="school_front", place={"gary": [0, 2, 0]},
    do=[{"who": "gary", "do": "hop", "at": "w2"}, {"who": "gary", "do": "face", "face": "sus", "at": "w4"}],
    shots=[{"at": 0, "on": "gary", "size": "medium", "az": 0}],
    life=[0, 0]))
# 69 The Mayor's face flickered and vanished.
B.append(dict(n=6, set="town_sign", place={ME: [0, 3, 0]},
    turkeys=[mayor(z=8, hide="w3"), mayor("mg", z=8, glitch=True, show="w3", hide="w4"),
             mayor("mh2", z=8, show="w4", hide="w5"), mayor("mg2", z=8, glitch=True, show="w5", hide="w5+0.3")],
    frames=[mframe(z=8)],
    sfx=[["ui_pop", "w3", 0.6], ["ui_pop", "w5", 0.6], ["sparkle", "w5+0.3", 0.8]],
    shots=[{"at": 0, "on": ME, "size": "wide", "height": "ground", "az": 0}],
    life=[0, 0]))
# 70 Lily and I popped back up through my bedroom floor.
B.append(dict(n=10, set="bedroom",
    place={ME: [-2.3, 1, 0], "lily": [2.3, 1, 0], "mom": [6, 3, -50]},
    sink={ME: 7, "lily": 7},
    do=[{"who": ME, "do": "pop", "at": "w3"}, {"who": "lily", "do": "pop", "at": "w3+0.15"},
        {"who": ME, "do": "face", "face": "joy", "at": "w4"}, {"who": "lily", "do": "face", "face": "joy", "at": "w4"},
        {"who": "mom", "do": "shock", "face": "shock", "at": "w5"}],
    shots=[{"at": 0, "on": [ME, "lily", "mom"], "size": "wide", "az": 0, "world_az": True}],
    life=[0, 0]))
# 71 Mom hugged us so hard my back cracked.
B.append(dict(n=8, set="bedroom",
    place={"mom": [-1.2, 1, -90], ME: [1.2, 1, 90]},
    do=[{"who": "mom", "do": "hug", "to": ME, "at": "w1", "until": "w7"},
        {"who": "mom", "do": "face", "face": "cry", "at": 0},
        {"who": ME, "do": "sfx", "name": "punch_light", "gain": 0.6, "at": "w6"},
        {"who": ME, "do": "face", "face": "dizzy", "at": "w6"}],
    shots=[{"at": 0, "on": ["mom", ME], "size": "medium", "az": 0, "world_az": True}],
    life=[0, 0]))
# 72 Now nobody has superpowers. 73 Everybody walks to school.
B.append(dict(n=8, set="school_front",
    place={ME: [-8, -1, 0], "lily": [-13, 4, 0], "mia": [-3, -6, 0]},
    do=[{"who": ME, "do": "walk", "to": [3, 6], "at": 0}, {"who": "lily", "do": "walk", "to": [-2, 11], "at": 0},
        {"who": "mia", "do": "walk", "to": [8, 1], "at": 0}, {"who": ME, "do": "face", "face": "joy", "at": 0}],
    shots=[{"at": 0, "on": ME, "size": "wide", "az": 0, "follow": True}],
    life=[4, 1]))
# 74 And Jax is still mad about it.
B.append(dict(n=7, set="school_front", place={"jax": [0, 2, 0]},
    do=[{"who": "jax", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": "w1", "keep": True}],
    shots=[{"at": 0, "on": "jax", "size": "medium", "az": 0}, {"at": "w4", "on": "jax", "size": "close", "az": 0}],
    life=[0, 0]))

for b in B:                              # walkers face where they go
    for d in b.get("do", []):
        if d.get("do") in ("walk", "run") and d.get("at") in (0, "w0") and d["who"] in b.get("place", {}):
            p = b["place"][d["who"]]
            dx, dy = d["to"][0] - p[0], d["to"][1] - p[1]
            p[2] = round(math.degrees(math.atan2(-dx, dy)))
assert sum(b["n"] for b in B) == len(words), (sum(b["n"] for b in B), len(words))
beats, i = [], 0
for b in B:
    n = b.pop("n")
    b = {"text": " ".join(words[i:i + n]), **b}
    i += n
    for s in b.get("signs", []):
        if s.get("sfx") == "none":
            s["sfx"] = None
    if "sink" in b:                     # start sunk: 4th place value = depth
        for k, dpt in b.pop("sink").items():
            b["place"][k] = list(b["place"][k][:3]) + [dpt]
    beats.append(b)
plan = {"cast": {"me": "red", "lily": "lily", "jax": "jax", "mia": "mia", "grandma": "grandma", "gary": "coach",
                 "dad": "dad", "mom": "mom", "theo": "finn", "june": "june"},
        "beats": beats}
json.dump(plan, open(os.path.join(CLIP, "plan.json"), "w"), indent=1)
print(len(beats), "beats")
