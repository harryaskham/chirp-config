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

## Joins

`--join tail` lets a song's last 3.4 seconds drift in on the mirrored ball until it stands centred at one fixed size (`join.SIZE`);
`--join head` opens the next song on its own ball, same place and size, and draws back over 2.8 seconds. `join.py` bends the camera
inside `put()`, so no piece knows about it. For the full film only the ends are drawn again, cut at key frames of the finished songs.

## Checks

`run/pulse.py` compares frame-to-frame change with the note times of each song. `run/ab.py` counts stray pixels in two or more stills.
`facet_clean.glsl` averages noise only between pixels whose light crosses the same faces of the gem.

## The full film

1. `REEL=…/r05 run/film.sh UNTIL 01:12:620 08:10:480 ends` draws whole songs, then every opening, ending and moment whose notes changed since the videos were drawn (`joins` instead of `ends`: openings and endings only; `DRY=1` lists the work).
2. `run/ends.py test N` proves that cutting a finished song at those places and joining it again changes no picture.
3. `run/join_film.py OUT [--sound N=mix.wav]` puts opening, body and ending of all ten together without encoding a picture twice, over the mixes laid end to end. A mix is refused if its length differs from the one its video was drawn to.
4. `run/seam.py` compares new pictures with old ones at every splice; `run/film_out.py NAME LABEL` runs `join_film.py` in shared memory, checks sound, pictures and decoder parameters, and only then publishes.
5. New pieces meant to meet a published video must be drawn with the code that video was drawn with (`LAB=dir run/film.sh …`).
6. The final film: `run/final.sh check` proves r05 is the approved soundtrack, `run/final.sh draw UNTIL` draws, `REEL=…/r05 run/film_out.py …` assembles, checks and publishes.
7. The encoder needs three threads (`lab.py`); with one it held the card to about 30% on detailed pictures.
