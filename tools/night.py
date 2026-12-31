"""Makes the dark night copy of every yard and ground picture. Run this after changing any of them."""
from png import IMAGES, load, write


def night(path, bright, colour):
    w, h, raw = load(path); row = w * 4 + 1; seen = {}
    for y in range(h):
        for x in range(w):
            o = y * row + 1 + x * 4; c = tuple(raw[o:o + 3])
            if not raw[o + 3]: continue
            if c not in seen:
                v = [k * bright for k in c]; grey = .213 * v[0] + .715 * v[1] + .072 * v[2]
                seen[c] = bytes(max(0, min(255, round(grey + (k - grey) * colour))) for k in v)
            raw[o:o + 3] = seen[c]
    write(path.with_name(path.stem + '-night.png'), w, h, raw)


for s in ('spring', 'summer', 'fall', 'winter'):
    snow = s == 'winter'
    night(IMAGES / 'yard' / f'maples-{s}.png', .6, .9)
    night(IMAGES / 'yard' / f'arbor-{s}.png', .6, .9)
    night(IMAGES / 'seasons' / f'ground-{s}.png', *((.5, 2) if snow else (.45, .8)))
night(IMAGES / 'yard' / 'fence.png', .45, .8)
night(IMAGES / 'yard' / 'fence-winter.png', .5, 2)
night(IMAGES / 'ground.png', .45, .8)
