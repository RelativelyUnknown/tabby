#!/usr/bin/env python3
"""deal.py: deal a page's look from lists instead of letting the model pick by habit. Standard library only.

    python3 deal.py --kind software [--character serious] [--seed 7] [--history .tabby-deal-history.json] [--no-history]

Kinds: software, gaming, tech, product, service, place, studio. Character (playful, calm, serious, bold, refined, abstract) defaults
to one the kind allows. It deals a direction, a hero layout, a palette (built and contrast-checked by palette.py), a type pairing, a
radius and one moment, and prints JSON. Take the first deal; write one sentence on why it fits. Skip dealing when the user
or design.md already fixed the look. The history file (default .tabby-deal-history.json in the current folder, ignored by git) stores the last picks so the next page differs
from the last few. --seed repeats a deal exactly and so skips the history; --no-history skips it too.
"""
import argparse
import importlib.util
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("palette", os.path.join(HERE, "palette.py"))
palette = importlib.util.module_from_spec(spec)
spec.loader.exec_module(palette)

KINDS = {
    "software": {"characters": ("serious", "bold", "refined", "abstract"), "effects": 1, "lead": "its own interface, drawn in HTML inside one window"},
    "gaming": {"characters": ("bold", "playful", "abstract"), "effects": 1, "lead": "key art at full width and the game's name and genre in the h1"},
    "tech": {"characters": ("serious", "bold", "abstract", "refined"), "effects": 1, "lead": "the product seen large, from new angles"},
    "product": {"characters": ("calm", "refined", "bold", "playful"), "effects": 0, "lead": "photographs, two or more per screen"},
    "service": {"characters": ("serious", "calm", "refined"), "effects": 0, "lead": "people, rooms and the work, as photographs"},
    "place": {"characters": ("calm", "refined", "bold"), "effects": 0, "lead": "twelve to twenty photographs on a full page"},
    "studio": {"characters": ("abstract", "refined", "bold", "serious"), "effects": 1, "lead": "the work itself, or generative art in the palette"},
}
HEROES = {
    "split": "text on one side, one strong visual on the other",
    "centred": "a short centred statement over a single visual",
    "product": "the product or interface large, cropped by the frame",
    "photo": "one full-width photograph with the headline set into it",
    "place": "a photograph of the place with the address and hours at hand",
    "collage": "three or four images of different sizes, one headline",
    "editorial": "a large headline in a serif over a narrow column and a small image",
    "word": "one giant word or number, with the explanation small beneath",
    "film": "a muted looping or still film frame, controls to pause",
    "statement": "a single sentence across the page, no image above the fold",
    "triptych": "three tall panels side by side, each a different crop or colour",
}
HEROES_FOR = {
    "software": ("split", "product", "centred", "statement"), "gaming": ("photo", "film", "collage", "split"),
    "tech": ("product", "film", "photo", "word"), "product": ("photo", "collage", "split", "triptych"),
    "service": ("split", "photo", "editorial", "statement"), "place": ("place", "photo", "collage", "triptych"),
    "studio": ("word", "statement", "triptych", "editorial", "film", "split"),
}
CHARACTER = {  # hue pools, strategies, modes, chroma, radius, type pairings (display, text), directions (see concept.md)
    "playful": {"hues": (25, 70, 140, 300, 350), "strategies": ("triad", "complementary", "split"), "chroma": "bold", "radius": "16px",
                "fonts": (("Fredoka", "Nunito"), ("Baloo 2", "DM Sans")), "directions": ("Playful toy", "Neo-brutalist")},
    "calm": {"hues": (150, 190, 60, 230), "strategies": ("mono", "analogous"), "chroma": "quiet", "radius": "12px",
             "fonts": (("Newsreader", "DM Sans"), ("Source Serif 4", "Public Sans"), ("DM Sans", "DM Sans")), "directions": ("Quiet minimal", "Soft minimal")},
    "serious": {"hues": (250, 230, 200, 170, 20), "strategies": ("achromatic", "complementary"), "chroma": "calm", "radius": "4px",
                "fonts": (("IBM Plex Sans", "IBM Plex Mono"), ("Public Sans", "Public Sans"), ("Inter", "JetBrains Mono")), "directions": ("Dense ops tool", "Public-service plain", "Retro terminal", "Blueprint / technical")},
    "bold": {"hues": (25, 90, 300, 150, 350), "strategies": ("complementary", "triad", "achromatic"), "chroma": "bold", "radius": "0px",
             "fonts": (("Archivo", "Archivo"), ("Space Grotesk", "Space Grotesk"), ("Bricolage Grotesque", "DM Sans")), "directions": ("Swiss", "Neo-brutalist", "Geometric / constructivist")},
    "refined": {"hues": (60, 30, 280, 200), "strategies": ("mono", "achromatic", "analogous"), "chroma": "quiet", "radius": "2px",
                "fonts": (("Newsreader", "Public Sans"), ("Fraunces", "DM Sans"), ("Josefin Sans", "Source Serif 4")), "directions": ("Editorial", "Art deco luxe", "Colour field / abstract", "Quiet minimal")},
    "abstract": {"hues": (250, 180, 310, 20, 100), "strategies": ("split", "complementary", "triad", "mono"), "chroma": "calm", "radius": "0px",
                 "fonts": (("Space Grotesk", "IBM Plex Mono"), ("Syne", "DM Sans"), ("Instrument Serif", "Inter"), ("Archivo", "JetBrains Mono")), "directions": ("Geometric / constructivist", "Colour field / abstract", "Blueprint / technical", "Swiss")},
}
MOMENTS = (  # (description, is_effect): an effect is a scroll scene, a loop or a pointer-driven scene, allowed only where the kind allows one
    ("a headline that draws in once, word by word", False), ("one number that counts up when it arrives", False),
    ("type whose weight changes on hover", False), ("an image revealed by a sliding mask, once", False),
    ("a line or shape that draws itself across a section", True), ("one panel that stays while the text beside it changes", True),
    ("a cursor-following highlight on the main visual", True))


def fresh(options, used, rnd):
    pool = [o for o in options if o not in used] or list(options)
    return rnd.choice(pool)


def deal(kind, character, seed, history):
    rnd = random.Random(seed)
    k = KINDS[kind]
    character = character or rnd.choice(k["characters"])
    c = CHARACTER[character]
    past = history[-3:]
    used = lambda key: [h.get(key) for h in past]
    hue = fresh(c["hues"], used("hue"), rnd)
    strategy = rnd.choice(c["strategies"])
    mode = rnd.choice(("dark", "light"))
    pal = palette.build(hue, strategy, mode, c["chroma"])
    fonts = fresh(c["fonts"], [tuple(f) for f in used("fonts") if f], rnd)
    heroes = [h for h in HEROES_FOR[kind] if h != "film" or k["effects"]]  # a film is a looping background, which is the one effect
    hero = fresh(heroes, used("hero"), rnd)
    pool = [m for m, effect in MOMENTS if k["effects"] and hero != "film" or not effect]
    out = {"kind": kind, "character": character, "lead": k["lead"], "direction": fresh(c["directions"], used("direction"), rnd),
           "hero": hero, "palette": {"hue": hue, "strategy": strategy, "mode": mode, "chroma": c["chroma"], "colors": pal},
           "fonts": {"display": fonts[0], "text": fonts[1]}, "radius": c["radius"], "effects_allowed": k["effects"],
           "moments": [rnd.choice(pool)]}
    out["hero_description"] = HEROES[out["hero"]]
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kind", choices=sorted(KINDS), required=True)
    ap.add_argument("--character", choices=sorted(CHARACTER))
    ap.add_argument("--seed", type=int)
    ap.add_argument("--history", default=".tabby-deal-history.json")
    ap.add_argument("--no-history", action="store_true")
    a = ap.parse_args(argv)
    if a.character and a.character not in KINDS[a.kind]["characters"]:
        print(f"note: {a.character} is unusual for {a.kind}; the user asked for it, so it is dealt", file=sys.stderr)
    use_history = not a.no_history and a.seed is None  # a seed means "repeat that deal", so history must not change the answer
    history = []
    if use_history and os.path.exists(a.history):
        try:
            with open(a.history) as f:
                history = json.load(f)
        except ValueError:
            history = []  # an empty or damaged history is the same as none
    result = deal(a.kind, a.character, a.seed if a.seed is not None else random.SystemRandom().randrange(1 << 30), history)
    print(json.dumps(result, indent=2))
    if use_history:
        entry = {"hue": result["palette"]["hue"], "fonts": [result["fonts"]["display"], result["fonts"]["text"]], "hero": result["hero"], "direction": result["direction"]}
        try:
            with open(a.history, "w") as f:
                json.dump((history + [entry])[-12:], f)
        except OSError as e:
            print(f"note: history not saved ({e.strerror})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
