# Demo Tape: new library instruments

Additive library patches built on newly landed engine features (verified with `tools/libguard.py` against all registered songs).

## Free-reed aerophones (`type: reed`, pin `30347648`)

| patch | chamber | ranks | character | first heard in |
|---|---|---|---|---|
| `patches/reed-shruti.yaml` | `shruti` | `octave` | Wooden Indian shruti box drone with deep bellows warmth and breathing pitch sag (`sag: 0.45`) | `chirpers14-t1` v1 |
| `patches/reed-harmonium.yaml` | `harmonium` | `double` | Hand-pumped teakwood harmonium with `4.2 c` chorused brass reeds, reed air and bellows expression | `chirpers14-t1` v1 |
| `patches/reed-bandoneon.yaml` | `bandoneon` | `octave` | 1930s Buenos Aires zinc-plate tango bandoneón with crisp valve click (`valve: 0.58`) and expressive bellows dynamics | `chirpers14-t1` v1 |
| `patches/reed-musette.yaml` | `accordion` | `triple` | Parisian triple-reed musette accordion (`detune: 11.5 c`) with bright cabinet chorus | `chirpers14-t1` v1 |
| `patches/reed-sheng.yaml` | `sheng` | `single` | Chinese bamboo mouth-organ *sheng* with pure tuned bamboo-pipe resonance and smooth inhale/exhale bloom | `chirpers14-t1` v1 |

## Curved-bridge plucked strings, aerophones, idiophones & diffusers (`jawari`, `aero`, `chime`, `diffuser`, pin `4a6e6f52`)

| patch | engine | kind / body | character | first heard in |
|---|---|---|---|---|
| `patches/jawari-sitar.yaml` | `type: jawari` + `sympathetic` + `diffuser` | `tumba` + `gourd` | Hindustani sitar with parabolic jawari bridge bloom (`0.86`), `140 ms` meend pitch scoops, and 12 tuned sympathetic strings | `chirpers14-t2` v1 |
| `patches/jawari-kora.yaml` | `type: jawari` + `diffuser` | `calabash` + `gourd` | West African 21-string calabash harp with round thumb pluck (`pluck_pos: 0.34`) and gentle nyamoo tin sizzle | `chirpers14-t2` v1 |
| `patches/jawari-shamisen.yaml` | `type: jawari` | `skin` | Japanese Tsugaru shamisen with hard ivory bachi attack (`plectrum: 0.92`) and sawari bridge buzz (`0.60`) | `chirpers14-t2` v1 |
| `patches/aero-shakuhachi.yaml` | `type: aero` | `shakuhachi` | Kyoto Honkyoku bamboo flute supporting live `meri`/`kari` embouchure bends, `Kan` octave overblow, and `muraiki` breath gusts | `chirpers14-t2` v1 |
| `patches/aero-ney.yaml` | `type: aero` + `diffuser` | `ney` + `palme` | Middle Eastern Sufi reed ney with smoky breath turbulence projected through Maurice Martenot's 12-string Diffuseur Palme | `chirpers14-t2` v1 |
| `patches/aero-yidaki.yaml` | `type: aero` | `yidaki` | Yolngu circular-breathing didgeridoo with coupled vocal-tract formant modulation (`throat: 0.84`) and `2.83x` conical toot | `chirpers14-t2` v1 |
| `patches/chime-handpan.yaml` | `type: chime` | `handpan` | Tuned steel handpan with compound 1:2:3 tonefield and resonant bottom Helmholtz `Gu` cavity (`0.70`) | `chirpers14-t2` v1 |
| `patches/chime-gamelan.yaml` | `type: chime` | `gamelan` | Balinese bronze metallophone with `6.8 Hz` paired-mode `ombak` acoustic beating shimmer | `chirpers14-t2` v1 |
| `patches/chime-waterphone.yaml` | `type: chime` + `diffuser` | `waterphone` + `metallique` | Bowed bronze waterphone with continuous water-meniscus `slosh` pitch warble projected through a suspended tam-tam `metallique` diffuser | `chirpers14-t2` v1 |
| `patches/chime-bowl.yaml` | `type: chime` | `bowl` | Himalayan bronze singing bowl with rim-rubbed sustain (`bow: 0.64`) and slow `2.8 Hz` rim-asymmetry beating doublet | `chirpers14-t2` v1 |
| `patches/chime-mbira.yaml` | `type: chime` | `mbira` | Zimbabwean Shona mbira dzavadzimu with forged iron tines, deze gourd cavity, and bottle-cap buzz sizzle (`0.68`) | `chirpers14-t2` v1 |
| `patches/diffuser-palme-ondes.yaml` | `type: diffuser` | `palme` | Pure singing Ondes voice projected through Maurice Martenot's 12 chromatic sympathetic steel strings across a spruce lyre | `chirpers14-t2` v1 |

## Bowed strings, hand percussion, struck keys, tuned bars & wind pipes (`bow:`, `tabla`, `struck`, `bar`, `pipe`, pin `4a6e6f52`)

| patch | engine | kind / body | character | first heard in |
|---|---|---|---|---|
| `patches/bow-cello.yaml` | `type: bowed` + `bow:` | `cello` | Cremona cello body formants, Helmholtz stick-slip, fast martelé `rebow` catch, and frog-to-tip bow kinematics | `chirpers14-t1` v2 |
| `patches/bow-erhu.yaml` | `type: bowed` + `bow:` + `diffuser` | `erhu` + `gourd` | Beijing python-skin erhu vocal formants singing through a hollow calabash gourd diffuser | `chirpers14-t1` v2 |
| `patches/bow-nyckelharpa.yaml` | `type: bowed` + `bow:` + `diffuser` | `nyckelharpa` + `palme` | 16th-century Swedish keyed fiddle with wooden tangent attack click and Diffuseur Palme shimmer | `chirpers14-t1` v2 |
| `patches/tabla-dayan.yaml` | `type: tabla` | `dayan` / `na` | North Indian hardwood treble tabla with black syahi Raman harmonic alignment | `chirpers14-t1` v2 |
| `patches/tabla-bayan.yaml` | `type: tabla` | `bayan` / `ge` | Copper bass kettle tabla with deep coupled cavity boom and elastic wrist-heel *meend* range | `chirpers14-t1` v2 |
| `patches/tabla-djembe.yaml` | `type: tabla` | `djembe` / `slap` | West African goblet djembe with Helmholtz bass and sharp goatskin slap transient | `chirpers14-t1` v2 |
| `patches/struck-clavichord.yaml` | `type: struck` | `clavichord` | German brass-tangent clavichord with twin-course spruce resonance (supports live *Bebung* pitch vibrato) | `chirpers14-t1` v2 |
| `patches/struck-harpsichord.yaml` | `type: struck` | `harpsichord` | French double-choir 8'+4' concert harpsichord with crow-quill pluck and wooden jack-fall click | `chirpers14-t1` v2 |
| `patches/struck-clavinet.yaml` | `type: struck` | `clavinet` | Hohner Clavinet D6 with dual magnetic pickup comb bite and yarn-mute release clunk | `chirpers14-t1` v2 |
| `patches/struck-dulcimer.yaml` | `type: struck` | `dulcimer` | Triple-course hammered dulcimer with shimmering trapezoidal spruce soundboard sustain | `chirpers14-t1` v2 |
| `patches/bar-vibe.yaml` | `type: bar` | `vibraphone` | Concert aluminum vibraphone with rotating `5.2 Hz` butterfly-vane motor tremolo and felt damper rail | `chirpers14-t1` v2 |
| `patches/bar-balafon.yaml` | `type: bar` | `balafon` | Mandé West African balafon with fire-cured rosewood bars and calabash spider-silk mirliton buzz | `chirpers14-t1` v2 |
| `patches/bar-steelpan.yaml` | `type: bar` | `steelpan` | Trinidadian sunken steelpan with hammered 1:2:3:4 harmonic alignment and quadratic post-strike bloom | `chirpers14-t1` v2 |
| `patches/pipe-organ.yaml` | `type: pipe` | `organ` | 1738 St. Bavo Baroque slider-chest pipe organ with Venetian swell shutters, tremulant and 16' pedalboard | `chirpers14-t1` v2 |
| `patches/pipe-duduk.yaml` | `type: pipe` + `diffuser` | `duduk` + `palme` | Armenian apricot-wood cylindrical double-reed duduk with warm odd-harmonic body and Palme halo | `chirpers14-t1` v2 |
| `patches/pipe-bagpipe.yaml` | `type: pipe` | `bagpipe` | Scottish Highland great bagpipe with conical double-reed chanter and coupled bass/tenor drones | `chirpers14-t1` v2 |
