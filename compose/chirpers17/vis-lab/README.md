# Rated for Violence, take 1: ten specimens

Ten kinds of matter tested to failure, one method per song. No text, no characters. A plain sphere is in every one of them.
Take 0 (`../vis-gen`) is a separate film by another hand; nothing here imports it.

| Song | Specimen | Method | What the sound does |
|---|---|---|---|
| Kill the Flywheel | ferrofluid | displaced torus, thin film, ray-marched | the wheel turns once a bar and holds the last bar's spectrum as spikes |
| Dead Man's Switch | charged resin | dielectric breakdown model grown offline (`breakdown.c`), refraction and total internal reflection | each voice owns limbs of the tree; it grows on the snare |
| The Hounds Are In | slime mould | four million agents, two species, height-field render | lures move only when their voice plays; notes put light into the veins |
| The Bell Foundry | molten metal | wave equation, freezing skin, Bessel modes, ballistic sparks | strikes hit the pool; notes stand in it as bell modes |
| Gravity Knife | clear crystal | exact convex pieces, one wavelength per path | heavy snares choose the cuts |
| Minefield Disco | mirrored room | exact mirrors, cell walk, closed-form beams | each voice throws up its own squares |
| Black Mass Transit | one endless vault | Apollonian inversion | drums change the inversion, so the piers breathe; notes are trains |
| Nothing Turns | smoke, ink | 3D incompressible flow, laser sheet | notes are jets; when the song stops the air stops |
| A Thousand Teeth | enamel | 28 rings of 36, translucent | each ring listens to one voice; bass is a swallow |
| The Last Machine | a rule | cellular automaton on a torus, path-traced | one generation per strike |

`score.py` reads the frozen signal bake (`chirp.bus/1`: every note, plus the seed-zero mix); `lab.py` is the stage, grade and encoder.

    python3 p01.py REEL OUT --stills 6 26.5 --width 1280 --spp 16      # bars, software GL
    python3 p01.py REEL OUT.mp4 --bars 73.5 78.5 --device 0 --guard /sys/class/drm/card0/device

`--guard` stops the run when free VRAM falls under 4.15 GiB; `--budget` closes a clip cleanly before an outside time limit.
`p02` needs its tree first: `cc -O3 -march=native -ffast-math breakdown.c -o breakdown -lm; ./breakdown tree.raw 42000 17`.
The pictures contain rapid motion and flashing.
