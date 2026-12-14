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

## Ether voices, orchestral & jazz brass, harps & timpani (`ether`, `brass`, `harp`, `timpani`, pin `388d563b`)

| patch | engine | kind / mute | character | first heard in |
|---|---|---|---|---|
| `patches/ether-theremin.yaml` | `type: ether` | `theremin` | 1920 RCA Ether-Wave theremin with continuous RF heterodyne pitch glide and warm hand vibrato | `chirpers14-t1` v3 |
| `patches/ether-trautonium.yaml` | `type: ether` | `trautonium` | 1930 Subharmonic Mixture-Trautonium (`[1,2,3,5]` frequency dividers + Telefunken formant warmth) | `chirpers14-t1` v3 |
| `patches/ether-armonica.yaml` | `type: ether` + `diffuser` | `armonica` + `palme` | 1761 Benjamin Franklin spinning wet crystal glass bowls through a Diffuseur Palme halo | `chirpers14-t1` v3 |
| `patches/ether-saw.yaml` | `type: ether` | `saw` | Bowed carpenter's musical saw with crystalline flex-blade vibrato and eerie vocal resonance | `chirpers14-t1` v3 |
| `patches/brass-horn.yaml` | `type: brass` | `horn` / `open` | Vienna F-horn sweeping from velvety pp horn bloom into blazing heroic ff cuivré shockwave | `chirpers14-t1` v3 |
| `patches/brass-trumpet-harmon.yaml` | `type: brass` | `trumpet` / `harmon` | Stem-out Harmon-muted jazz trumpet with intimate close-mic presence and live air bite | `chirpers14-t1` v3 |
| `patches/brass-trombone-plunger.yaml` | `type: brass` | `trombone` / `plunger` | Talking rubber-plunger jazz trombone with live vocal wah closure and throat growl | `chirpers14-t1` v3 |
| `patches/brass-tuba.yaml` | `type: brass` | `tuba` / `open` | 18-ft Kaiser orchestral brass tuba walking pedal bass | `chirpers14-t1` v3 |
| `patches/brass-alphorn.yaml` | `type: brass` | `alphorn` / `open` | 12-ft Alpine spruce natural-overtone mountain horn with wide hall echo | `chirpers14-t1` v3 |
| `patches/harp-concert.yaml` | `type: harp` | `concert` | 47-string Lyon & Healy pedal harp with Sitka-spruce soundboard bloom and sympathetic shimmer | `chirpers14-t1` v3 |
| `patches/harp-celtic.yaml` | `type: harp` | `celtic` | Wire-strung Irish Clàrsach harp with bright metallic bell sustain | `chirpers14-t1` v3 |
| `patches/harp-airharp.yaml` | `type: harp` + `diffuser` | `airharp` + `palme` | Polyphonic crystalline laser AirHarp shimmering through Diffuseur Palme | `chirpers14-t1` v3 |
| `patches/harp-aeolian.yaml` | `type: harp` | `aeolian` | Wind-driven outdoor Aeolian harp sustaining harmonic overtone waves | `chirpers14-t1` v3 |
| `patches/timpani-dresden.yaml` | `type: timpani` | `dresden` | 32-inch copper Dresden concert kettle drum supporting live post-strike foot-pedal glissando | `chirpers14-t1` v3 |
| `patches/timpani-surdo.yaml` | `type: timpani` | `surdo` | Rio carnival deep bass surdo with warm calfskin boom | `chirpers14-t1` v3 |
| `patches/timpani-roto.yaml` | `type: timpani` | `roto` | Pitched Remo rototom percussion with crisp shell projection | `chirpers14-t1` v3 |

## Tonewheel organs, keyed/cranked strings, Mellotron tape & cast-bronze bells (`wheel`, `hurdy`, `tron`, `bell`, pin `388d563b`)

| patch | engine | kind / bank | character | first heard in |
|---|---|---|---|---|
| `patches/wheel-b3-jimmy.yaml` | `type: wheel` + `rotary` | `b3` (`888000000`) | Hammond B-3 jazz combo registration with 3rd harmonic percussion, 9-busbar key click, C3 scanner, and slow Leslie | `chirpers14-t2` v2 |
| `patches/wheel-b3-gospel.yaml` | `type: wheel` + `rotary` | `b3` (`888888888`) | Full-drawbar screaming gospel B-3 with 12AX7 tube drive, 2nd percussion, and fast Leslie horn | `chirpers14-t2` v2 |
| `patches/wheel-vox-continental.yaml` | `type: wheel` + `diffuser` | `vox` + `spring` | 1962 Vox Continental transistor combo organ projected through a spring diffuser | `chirpers14-t2` v2 |
| `patches/hurdy-vielle.yaml` | `type: hurdy` + `diffuser` | `hurdy` + `gourd` | French *vielle à roue* with `D3` Bourdon drone, boxwood tangent clack, and live `chien` dog-bridge buzz | `chirpers14-t2` v2 |
| `patches/hurdy-nyckelharpa.yaml` | `type: hurdy` | `nyckelharpa` | Swedish keyed fiddle with 12 resonant sympathetic under-strings and bright spruce body | `chirpers14-t2` v2 |
| `patches/hurdy-tromba.yaml` | `type: hurdy` | `tromba` | Medieval *tromba marina* bowed marine trumpet with fluttering shoe-bridge buzzing harmonics | `chirpers14-t2` v2 |
| `patches/tron-flute.yaml` | `type: tron` + `diffuser` | `flute` + `spring` | 1965 Mellotron M400 tape-strip flute with pinch-roller sag, wow/flutter, keybed clunk, and finite `8 s` strip | `chirpers14-t2` v2 |
| `patches/tron-violins.yaml` | `type: tron` + `diffuser` | `violins` + `palme` | Mellotron M400 3-violin tape chamber strings singing through Diffuseur Palme | `chirpers14-t2` v2 |
| `patches/tron-choir.yaml` | `type: tron` | `choir` | Mellotron M400 8-voice tape choir with warm oxide hysteresis and capstan drift | `chirpers14-t2` v2 |
| `patches/bell-carillon.yaml` | `type: bell` | `carillon` | 1664 Flemish cast-bronze tower carillon with minor-third Tierce shimmer and forged-iron soundbow clapper | `chirpers14-t2` v2 |
| `patches/bell-church.yaml` | `type: bell` | `church` | Heavy English change-ringing Bourdon swing bell with cyclical pendulum Doppler and belfry louver sweep | `chirpers14-t2` v2 |
| `patches/bell-polyphon.yaml` | `type: bell` | `polyphon` | 1895 Leipzig 19-inch punched-steel-disc parlor music box with duplex twin steel combs (`+/-1.8 c`) | `chirpers14-t2` v2 |

## Electric pianos, physical guitars, B20 cymbals/gongs & West-Coast Buchla (`epiano`, `guitar`, `gong`, `buchla`, pin `ae2c393a`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/epiano-rhodes.yaml` | `type: epiano` | `rhodes` | 1975 Fender Rhodes Mk I Suitcase with cantilever steel tines, off-axis pickup bark and optical tremolo | `chirpers14-t1` v4 |
| `patches/epiano-wurli.yaml` | `type: epiano` | `wurli` | 1972 Wurlitzer 200A reed electric piano with gritty electrostatic pickup bark and 5.8 Hz tremolo | `chirpers14-t1` v4 |
| `patches/epiano-cp70.yaml` | `type: epiano` | `cp70` | 1976 Yamaha CP-70 electric grand with bright short-scale piezo punch | `chirpers14-t1` v4 |
| `patches/epiano-pianet.yaml` | `type: epiano` | `pianet` | Hohner Pianet N sticky-pad plucked-reed electric piano | `chirpers14-t1` v4 |
| `patches/guitar-nylon.yaml` | `type: guitar` | `nylon` | 1884 Torres Spanish classical/flamenco nylon guitar with 98/205/395 Hz spruce cavity | `chirpers14-t1` v4 |
| `patches/guitar-steel.yaml` | `type: guitar` | `steel` | 1934 Martin D-28 dreadnought stiff bronze-string acoustic guitar | `chirpers14-t1` v4 |
| `patches/guitar-electric.yaml` | `type: guitar` | `electric` | 1959 dual-pickup solidbody electric guitar supporting live neck->quack->bridge comb, palm mute & string bends | `chirpers14-t1` v4 |
| `patches/guitar-jbass.yaml` | `type: guitar` | `bass` | 1962 fretted J-bass with magnetic pickup punch and velocity-triggered metallic fret-clank | `chirpers14-t1` v4 |
| `patches/guitar-banjo.yaml` | `type: guitar` | `banjo` | 5-string frosted-Mylar drumhead resonator bluegrass banjo | `chirpers14-t1` v4 |
| `patches/gong-tamtam.yaml` | `type: gong` | `tamtam` | 38-inch symphonic Chau tam-tam with delayed Von Kármán nonlinear shimmer bloom and rim bowing | `chirpers14-t1` v4 |
| `patches/gong-ride.yaml` | `type: gong` | `ride` | 22-inch hand-hammered Turkish B20 jazz ride with bow/bell stick ping and brass rivet sizzle | `chirpers14-t1` v4 |
| `patches/gong-crash.yaml` | `type: gong` | `crash` | 18-inch thin dark B20 crash cymbal with explosive wash | `chirpers14-t1` v4 |
| `patches/gong-hihat.yaml` | `type: gong` | `hihat` | 14-inch paired B20 jazz hi-hat supporting live continuous foot-pedal openness and closing chick | `chirpers14-t1` v4 |
| `patches/gong-opera.yaml` | `type: gong` | `opera` | Beijing *Jingluo* bronze gong with amplitude-coupled boss downward pitch glide | `chirpers14-t1` v4 |
| `patches/buchla-bongo.yaml` | `type: buchla` | `bongo` | 1973 Buchla 259 + 292c pinged woody CdS Vactrol Low-Pass Gate bongo | `chirpers14-t1` v4 |
| `patches/buchla-folder.yaml` | `type: buchla` | `folder` | 5-stage asymmetric diode-bridge Buchla 259 Timbre Wavefolder | `chirpers14-t1` v4 |
| `patches/buchla-easel.yaml` | `type: buchla` | `easel` | 1973 Buchla Music Easel complex dual-oscillator lead with symmetry warp | `chirpers14-t1` v4 |
| `patches/buchla-serge.yaml` | `type: buchla` + `diffuser` | `serge` + `palme` | 1974 Serge Modular Wave Multiplier + glassy resonant ping through Diffuseur Palme | `chirpers14-t1` v4 |
| `patches/piano-grand.yaml` | `type: piano` | `grand` | Steinway D-274 concert grand piano with velocity-coupled felt hammer hardness & open damper pedal bloom | `chirpers14-t2` v3 |
| `patches/piano-felt.yaml` | `type: piano` | `felt` | Intimate Nils Frahm / Olafur Arnalds cloth-damped felt upright piano with mechanical felt thud & damper noise | `chirpers14-t2` v3 |
| `patches/piano-prepared.yaml` | `type: piano` | `prepared` | John Cage prepared piano with metallic screw/bolt buzz and percussive muted inharmonic partials | `chirpers14-t2` v3 |
| `patches/piano-honkytonk.yaml` | `type: piano` | `honkytonk` | Bright detuned saloon honky-tonk upright piano with tack-hammer bite and wide trichord chorusing | `chirpers14-t2` v3 |
| `patches/choir-cathedral.yaml` | `type: choir` | `cathedral` | 6-singer SATB cathedral ensemble with staggered human vibrato, singer's formant ring & live vowel morph | `chirpers14-t2` v3 |
| `patches/choir-bulgarian.yaml` | `type: choir` | `bulgarian` | Open-throat Bulgarian folk women's choir with bright pharyngeal ring and tight non-vibrato clusters | `chirpers14-t2` v3 |
| `patches/choir-tuvan.yaml` | `type: choir` | `tuvan` | Tuvan Khoomei/Sygyt throat-singing overtone choir with continuous 5x..12x whistle formant sweep | `chirpers14-t2` v3 |
| `patches/choir-gregorian.yaml` | `type: choir` | `gregorian` | Dark hooded monastic male Gregorian schola | `chirpers14-t2` v3 |
| `patches/choir-whisper.yaml` | `type: choir` | `whisper` | Spectral aspirated whisper choir air halo | `chirpers14-t2` v3 |
| `patches/woodwind-sax.yaml` | `type: woodwind` | `sax` | Selmer Mark VI tenor saxophone supporting live subtone->forte breath pressure & vocal-cord throat growl | `chirpers14-t2` v3 |
| `patches/woodwind-clarinet.yaml` | `type: woodwind` | `clarinet` | Bb grenadilla clarinet with odd-harmonic cylindrical bore and warm chalumeau register | `chirpers14-t2` v3 |
| `patches/woodwind-oboe.yaml` | `type: woodwind` | `oboe` | French Conservatoire double-reed oboe with singing nasal formant focus | `chirpers14-t2` v3 |
| `patches/woodwind-bassoon.yaml` | `type: woodwind` | `bassoon` | Heckel maple bassoon with deep resonant double-reed low register | `chirpers14-t2` v3 |

## Multi-head tape/spring dub & concert zithers (`dub`, `zither`, pin `89f83b5c`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/zither-pedalsteel.yaml` | `type: zither` + `dub` | `pedalsteel` + `spring` | 1972 Emmons Nashville 10-string pedal steel guitar with live Copedent pedal bend, volume-pedal swell & 3-spring tank | `chirpers14-t1` v5 |
| `patches/zither-guzheng.yaml` | `type: zither` | `guzheng` | 21-string Chinese paulownia concert Guzheng with live *yaozhi* thumb tremolo & pentatonic left-hand bends | `chirpers14-t1` v5 |
| `patches/zither-koto.yaml` | `type: zither` | `koto` | 13-string Japanese Kyoto silk-string Koto with crisp ivory *tsume* pluck | `chirpers14-t1` v5 |
| `patches/zither-dobro.yaml` | `type: zither` | `dobro` | 1930s spun-aluminum brass-cone acoustic Dobro slide resonator guitar | `chirpers14-t1` v5 |
| `patches/zither-autoharp.yaml` | `type: zither` | `autoharp` | 36-string Appalachian parlor strummed Autoharp | `chirpers14-t1` v5 |
| `patches/dub-space-rhodes.yaml` | `type: epiano` + `dub` | `rhodes` + `space` | 1975 Fender Rhodes Suitcase through 1974 Roland RE-201 3-head Space Echo + spring tank | `chirpers14-t1` v5 |
| `patches/dub-echorec-guitar.yaml` | `type: guitar` + `dub` | `electric` + `echorec` | 1959 dual-pickup electric guitar through 1960 Binson Echorec B2 4-head spinning magnetic drum | `chirpers14-t1` v5 |
| `patches/dub-tubby-trumpet.yaml` | `type: brass` + `dub` | `trumpet` + `tubby` | Harmon-muted jazz trumpet through King Tubby Kingston 1975 24 dB/oct sweeping dub echo | `chirpers14-t1` v5 |
| `patches/dub-spring-bongo.yaml` | `type: buchla` + `dub` | `bongo` + `spring` | Buchla 292c vactrol bongo splashing through Fender 6G15 3-spring Accutronics surf/dub tank | `chirpers14-t1` v5 |

## Orchestral string ensembles, 2D vector synthesis & FDN shimmer reverb (`strings`, `vector`, `shimmer`, pin `89f83b5c`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/strings-symphony.yaml` | `type: strings` | `symphony` | 6-player orchestral string ensemble with Cremona body formants and live `sul tasto -> sul ponticello` bow position | `chirpers14-t2` v4 |
| `patches/strings-chamber.yaml` | `type: strings` | `chamber` | Intimate 4-player chamber string ensemble with crisp bow rosin articulation | `chirpers14-t2` v4 |
| `patches/strings-tremolo.yaml` | `type: strings` | `tremolo` | Orchestral *tremolando* string section with fast bow-direction reversals | `chirpers14-t2` v4 |
| `patches/strings-pizzicato.yaml` | `type: strings` | `pizzicato` | Plucked orchestral double-bass/cello/viola/violin pizzicato ensemble | `chirpers14-t2` v4 |
| `patches/strings-solina.yaml` | `type: strings` | `solina` | 1974 ARP Solina BBD triple-phase analog string machine | `chirpers14-t2` v4 |
| `patches/vector-prophet.yaml` | `type: vector` | `prophet` | 1986 Sequential Prophet VS 2D joystick 4-corner wavetable crossfade + Curtis resonant lowpass | `chirpers14-t2` v4 |
| `patches/vector-wavestation.yaml` | `type: vector` | `wavestation` | 1990 Korg Wavestation evolving vector wave-sequence pad | `chirpers14-t2` v4 |
| `patches/vector-ppg.yaml` | `type: vector` | `ppg` | 1982 PPG Wave metallic wavetable sweep with analog lowpass bite | `chirpers14-t2` v4 |
| `patches/vector-fairlight.yaml` | `type: vector` | `fairlight` | 1982 Fairlight CMI IIx airy choral/lo-fi sample-style 2D voice | `chirpers14-t2` v4 |
| `patches/vector-crystal.yaml` | `type: vector` + `shimmer` | `crystal` + `frost` | Crystalline bell/glass vector orbit through `shimmer: frost` (`+12 / +19 st` high sparkle FDN) | `chirpers14-t2` v4 |
| `patches/shimmer-eno-piano.yaml` | `type: piano` + `shimmer` | `felt` + `octave` | Felt upright piano through Brian Eno / Daniel Lanois `+12 st` Householder FDN shimmer cathedral | `chirpers14-t2` v4 |
| `patches/shimmer-prism-bell.yaml` | `type: bell` + `shimmer` | `carillon` + `prism` | Flemish carillon through `shimmer: prism` (`+12 / -12 st` dual octave halo) | `chirpers14-t2` v4 |

## Classic analog polysynths, plucked world lutes, acoustic hand percussion & granular cloud FX (`analog`, `lute`, `handperc`, `granular`, pin `d52cefdb`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/analog-prophet5.yaml` | `type: analog` | `prophet5` | 1978 Sequential Prophet-5 Rev 3 dual-VCO hard-sync lead/pad with Curtis 4-pole ladder and analog slop | `chirpers14-t2` v5 |
| `patches/analog-cs80.yaml` | `type: analog` | `cs80` | 1977 Yamaha CS-80 expressive dual-layer series HP+LP brass/pad swell | `chirpers14-t2` v5 |
| `patches/analog-juno.yaml` | `type: analog` | `juno` | 1984 Roland Juno-106 DCO + sub-oscillator through wide stereo BBD chorus | `chirpers14-t2` v5 |
| `patches/analog-ms20.yaml` | `type: analog` | `ms20` | 1978 Korg MS-20 screaming Korg35 asymmetric diode-clipped bass/lead | `chirpers14-t2` v5 |
| `patches/analog-obxa.yaml` | `type: analog` | `obxa` | 1980 Oberheim OB-Xa voice-card panned 2-pole CEM3320 detuned brass | `chirpers14-t2` v5 |
| `patches/lute-oud.yaml` | `type: lute` | `oud` | Middle Eastern fretless 11-string wooden-bowl oud supporting live maqam pitch bends | `chirpers14-t2` v5 |
| `patches/lute-pipa.yaml` | `type: lute` | `pipa` | Chinese 4-string paulownia pipa with live *lunzhi* rapid finger-roll tremolo | `chirpers14-t2` v5 |
| `patches/lute-shamisen.yaml` | `type: lute` | `shamisen` | Japanese taut-skin shamisen with percussive bachi attack and sawari buzz | `chirpers14-t2` v5 |
| `patches/lute-balalaika.yaml` | `type: lute` | `balalaika` | Russian triangular-body balalaika with bright rapid wrist tremolo | `chirpers14-t2` v5 |
| `patches/lute-theorbo.yaml` | `type: lute` | `theorbo` | 17th-century Italian long-neck Baroque bass theorbo | `chirpers14-t2` v5 |
| `patches/handperc-conga.yaml` | `type: handperc` | `conga` | Afro-Cuban stave-wood conga sweeping live center-to-rim slap articulation | `chirpers14-t2` v5 |
| `patches/handperc-djembe.yaml` | `type: handperc` | `djembe` | West African carved-goblet djembe with deep Helmholtz bass and goatskin slap | `chirpers14-t2` v5 |
| `patches/handperc-cajon.yaml` | `type: handperc` | `cajon` | Peruvian/Flamenco birch-tapa cajon with internal guitar-string snare buzz | `chirpers14-t2` v5 |
| `patches/handperc-darbuka.yaml` | `type: handperc` | `darbuka` | Middle Eastern cast-aluminum goblet darbuka (*doum* + metallic *tek*) | `chirpers14-t2` v5 |
| `patches/handperc-udu.yaml` | `type: handperc` | `udu` | Nigerian clay-pot udu with live hand-over-port liquid Helmholtz pitch glide | `chirpers14-t2` v5 |
| `patches/granular-theorbo-cloud.yaml` | `type: lute` + `granular` | `theorbo` + `octave` | Baroque theorbo drifting through stereo octave-scattered granular micro-grains | `chirpers14-t2` v5 |

## Snare/drum physics, diode-ladder acid, Helmholtz vessels, 6-op FM & plasma transducers (`snare`, `acid`, `vessel`, `dx`, `plasma`, `granular`, pin `d52cefdb`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/snare-ludwig.yaml` | `type: snare` | `snare` | 1965 Ludwig Supraphonic 14x5" chrome shell with 20-wire steel snare strainer | `chirpers14-t1` v6 |
| `patches/snare-jazz-brush.yaml` | `type: snare` | `brush` | Coated-calfskin jazz wire brushes with continuous figure-8 swirl | `chirpers14-t1` v6 |
| `patches/snare-ludwig-kick.yaml` | `type: snare` | `kick` | 22" 3-ply maple acoustic bass drum with lambswool felt beater | `chirpers14-t1` v6 |
| `patches/snare-bodhran.yaml` | `type: snare` | `bodhran` | Irish goatskin frame drum with tipper snap and left-hand back-of-skin pitch damping | `chirpers14-t1` v6 |
| `patches/acid-tb303.yaml` | `type: acid` | `tb303` | 1981 Roland TB-303 diode-ladder saw acid bass with velocity accent wow-cap | `chirpers14-t1` v6 |
| `patches/acid-reese.yaml` | `type: acid` | `reese` | Detuned phasing Reese sub-bass through diode ladder | `chirpers14-t1` v6 |
| `patches/acid-sh101.yaml` | `type: acid` | `sh101` | 1982 Roland SH-101 punchy sub-pulse acid lead through Space Echo | `chirpers14-t1` v6 |
| `patches/vessel-quena.yaml` | `type: vessel` | `quena` | Andean bamboo edge-blown notch flute with overblow breath bloom | `chirpers14-t1` v6 |
| `patches/vessel-ocarina.yaml` | `type: vessel` | `ocarina` | Terracotta sweet-potato Helmholtz clay ocarina | `chirpers14-t1` v6 |
| `patches/vessel-hydraulis.yaml` | `type: vessel` | `hydraulis` | Ancient Alexandrian water-column organ with hydrostatic slosh | `chirpers14-t1` v6 |
| `patches/dx-fm-tines.yaml` | `type: dx` | `epiano` | 1983 Yamaha DX7 6-operator crystalline E.PIANO tines with chorus | `chirpers14-t1` v6 |
| `patches/dx-lately-bass.yaml` | `type: dx` | `lately` | 1987 Yamaha TX81Z Lately Bass punchy 6-op FM slap-bass | `chirpers14-t1` v6 |
| `patches/plasma-chladni.yaml` | `type: plasma` | `chladni` | Bowed brass Chladni sand-plate eigenmode transducer | `chirpers14-t1` v6 |
| `patches/plasma-tesla.yaml` | `type: plasma` | `tesla` | Singing high-voltage Tesla-coil corona arc discharge | `chirpers14-t1` v6 |
| `patches/plasma-shortwave.yaml` | `type: plasma` | `shortwave` | SSB heterodyne shortwave radio & numbers-station chimes through Echorec | `chirpers14-t1` v6 |
| `patches/granular-dx-cloud.yaml` | `type: dx` + `granular` | `bell` + `octave` | DX7 tubular bell blooming into stereo octave granular microsound cloud | `chirpers14-t1` v6 |

## Stone/bronze/bamboo idiophones, acoustic & fretless basses, auxiliary percussion, double-course folk lutes & Aura character FX (`litho`, `upright`, `auxperc`, `mandolin`, `aura`, pin `495976da`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/litho-lithophone.yaml` | `type: litho` | `lithophone` | Vietnamese *dan da* / Cumbrian slate stone bars with mineral mallet thud | `chirpers14-t2` v6 |
| `patches/litho-crotales.yaml` | `type: litho` | `crotales` | Orchestral antique cast-bronze discs with live continuous singing bow halo | `chirpers14-t2` v6 |
| `patches/litho-angklung.yaml` | `type: litho` | `angklung` | Indonesian Sundanese octave-paired hollow bamboo rattle cloud | `chirpers14-t2` v6 |
| `patches/litho-slitdrum.yaml` | `type: litho` | `slitdrum` | Hollowed-log dual-lip wooden slit drum | `chirpers14-t2` v6 |
| `patches/litho-cristal.yaml` | `type: litho` + `aura` | `cristal` + `aphex` | 1952 Baschet Cristal wet-finger bowed glass rods brightened through Aphex Aural Exciter air | `chirpers14-t2` v6 |
| `patches/upright-jazz.yaml` | `type: upright` + `aura` | `upright` + `pultec` | Carved spruce/maple jazz walking double bass weighted through Pultec EQP-1A low-end trick | `chirpers14-t2` v6 |
| `patches/upright-slap.yaml` | `type: upright` | `slapbass` | Rockabilly/bluegrass percussive ebony-fingerboard slap contrabass | `chirpers14-t2` v6 |
| `patches/upright-fretless.yaml` | `type: upright` + `aura` | `fretless` + `iron` | Jaco-style epoxy-board fretless bass with delayed `"mwah"` bloom through Neve/API iron transformer | `chirpers14-t2` v6 |
| `patches/upright-guimbri.yaml` | `type: upright` | `guimbri` | Moroccan Gnawa 3-string camel-skin rectangular box bass (*sintir*) | `chirpers14-t2` v6 |
| `patches/upright-guitarron.yaml` | `type: upright` + `aura` | `guitarron` + `dbx120` | Mexican Mariachi V-back octave-paired cedar bass deepened via dbx 120XP -1 octave subharmonic synth | `chirpers14-t2` v6 |
| `patches/auxperc-tambourine.yaml` | `type: auxperc` | `tambourine` | Hammered brass zill frame tambourine with live thumb-roll shimmer | `chirpers14-t2` v6 |
| `patches/auxperc-cabasa.yaml` | `type: auxperc` | `cabasa` | Brazilian Afuche steel-bead chain twisted across ribbed stainless cylinder | `chirpers14-t2` v6 |
| `patches/auxperc-guiro.yaml` | `type: auxperc` | `guiro` | Cuban hollowed-gourd notched stick scraper | `chirpers14-t2` v6 |
| `patches/auxperc-vibraslap.yaml` | `type: auxperc` | `vibraslap` | Jawbone flexing-wire wooden rattle box with decelerating loose tooth chatter | `chirpers14-t2` v6 |
| `patches/auxperc-cuica.yaml` | `type: auxperc` | `cuica` | Brazilian Samba wet-cloth friction drum with live thumb pitch whoops | `chirpers14-t2` v6 |
| `patches/mandolin-f5.yaml` | `type: mandolin` | `mandolin` | 1923 Gibson F-5 / Neapolitan double-course mandolin with live alternating plectrum tremolo | `chirpers14-t2` v6 |
| `patches/mandolin-bouzouki.yaml` | `type: mandolin` | `bouzouki` | Greek *Tetrachordo* octave-paired pear-body bouzouki | `chirpers14-t2` v6 |
| `patches/mandolin-charango.yaml` | `type: mandolin` + `aura` | `charango` + `dolbya` | Andean 10-string re-entrant *charango* lifted with Dolby-A Band-4 air expansion | `chirpers14-t2` v6 |
| `patches/mandolin-ukulele.yaml` | `type: mandolin` | `ukulele` | Hawaiian Koa-wood 4-string nylon ukulele | `chirpers14-t2` v6 |
| `patches/mandolin-tres.yaml` | `type: mandolin` | `tres` | Cuban 3-course steel *Tres* driving Son Montuno *guajeos* | `chirpers14-t2` v6 |

## Mouth-cavity lamellophones, through-zero BBD ensembles & 48-stage wave dispersion (`jawharp`, `bbd`, `disperse`, pin `495976da`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/jawharp-vargan.yaml` | `type: jawharp` | `vargan` | Siberian forged-steel jaw harp with high-Q vocal-tract overtone comb | `chirpers14-t1` v7 |
| `patches/jawharp-khomus.yaml` | `type: jawharp` | `khomus` | Yakut shamans' deep iron bass khomus with 8.5 Hz flutter-tongue modulation | `chirpers14-t1` v7 |
| `patches/jawharp-danmoi.yaml` | `type: jawharp` | `danmoi` | Vietnamese Hmong hammered-brass split-reed lip harp | `chirpers14-t1` v7 |
| `patches/jawharp-berimbau.yaml` | `type: jawharp` | `berimbau` | Brazilian Capoeira steel-wire & calabash-gourd bow with coin *chiado* buzz | `chirpers14-t1` v7 |
| `patches/jawharp-mouthbow.yaml` | `type: jawharp` | `mouthbow` | Mouth-resonated wooden musical bow (*umrhubhe*) | `chirpers14-t1` v7 |
| `patches/bbd-tzero-guitar.yaml` | `type: guitar` + `bbd` | `electric` + `tzero` | Electric guitar through 1966 Abbey Road through-zero negative tape flanger | `chirpers14-t1` v7 |
| `patches/bbd-solina-pad.yaml` | `type: analog` + `bbd` | `juno` + `solina` | Warm saw ensemble through 1974 ARP Solina 3-phase triple-BBD chorus | `chirpers14-t1` v7 |
| `patches/bbd-mistress-dx.yaml` | `type: dx` + `bbd` | `epiano` + `mistress` | DX7 FM tines jet-flanged through 1976 Electric Mistress bipolar BBD flanger | `chirpers14-t1` v7 |
| `patches/bbd-dimension-rhodes.yaml` | `type: epiano` + `bbd` | `rhodes` + `dimension` | Fender Rhodes Suitcase widened via 1979 Roland Dimension-D SDD-320 | `chirpers14-t1` v7 |
| `patches/bbd-juno-bass.yaml` | `type: acid` + `bbd` | `sh101` + `juno` | Analog bass widened through 1982 Roland Juno-60 / CE-1 anti-phase BBD chorus | `chirpers14-t1` v7 |
| `patches/disperse-laser-acid.yaml` | `type: acid` + `disperse` | `tb303` + `laser` | TB-303 acid bass dispersed into liquid sci-fi laser-zap transients | `chirpers14-t1` v7 |
| `patches/disperse-spring-snare.yaml` | `type: snare` + `disperse` | `snare` + `spring` | Supraphonic snare chirping through helical-coil downward spring dispersion | `chirpers14-t1` v7 |
| `patches/disperse-prism-pluck.yaml` | `type: guitar` + `disperse` | `steel` + `prism` | Steel-string guitar burst into holographic 3D stereo phase prism | `chirpers14-t1` v7 |
| `patches/disperse-sub-kick.yaml` | `type: snare` + `disperse` | `kick` + `sub` | Maple acoustic kick rounded with low-end all-pass sub phase rotation | `chirpers14-t1` v7 |

## Orchestral flutes, Baroque recorder, Chinese suona & zero-cutoff CS-80 (`flute`, `analog` clampfix, pin `a875cddc`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/flute-concert.yaml` | `type: flute` + `aura` | `concert` + `dolbya` | Boehm silver concert flute with live breath swell and flutter-tongue modulation | `chirpers14-t2` v7 |
| `patches/flute-piccolo.yaml` | `type: flute` + `aura` | `piccolo` + `aphex` | Grenadilla orchestral piccolo with crisp chiff and airy top sparkle | `chirpers14-t2` v7 |
| `patches/flute-alto.yaml` | `type: flute` + `aura` | `alto` + `pultec` | Velvety silver alto flute in G with warm low-register breath bloom | `chirpers14-t2` v7 |
| `patches/flute-recorder.yaml` | `type: flute` | `recorder` | Baroque wooden fipple alto recorder with pure labium chiff | `chirpers14-t2` v7 |
| `patches/flute-suona.yaml` | `type: flute` + `aura` | `suona` + `iron` | Chinese conical brass-bell *Suona* festival double-reed horn | `chirpers14-t2` v7 |
| `patches/analog-cs80-zero.yaml` | `type: analog` + `aura` | `cs80` + `pultec` | Yamaha CS-80 brass pad sweeping cutoff all the way down to `0.0` via `analog-clampfix` | `chirpers14-t2` v7 |

## Mouth-blown free-reed harmonicas & dub melodica (`harmonica`, pin `a875cddc`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/harmonica-blues.yaml` | `type: harmonica` | `blues` | 1950s Hohner Marine Band diatonic blues harp through Chicago Green-Bullet mic | `chirpers14-t1` v8 |
| `patches/harmonica-chromatic.yaml` | `type: harmonica` | `chromatic` | Hohner Super 64 valved chromatic jazz harmonica (velvet Toots warmth) | `chirpers14-t1` v8 |
| `patches/harmonica-melodica.yaml` | `type: harmonica` + `dub` | `melodica` + `space` | Hollow blow-tube dub melodica echoed through RE-201 Space Echo | `chirpers14-t1` v8 |
| `patches/harmonica-tremolo.yaml` | `type: harmonica` | `tremolo` | Dual-reed wet-detuned folk tremolo harmonica | `chirpers14-t1` v8 |
| `patches/harmonica-bass.yaml` | `type: harmonica` | `bass` | Double-decker brass bass harmonica foundation | `chirpers14-t1` v8 |

## Concert & world barrel/shell/frame drums, Renaissance consort instruments & curio toys (`taiko`, `consort`, `curio`, pin `cde02779`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/taiko-odaiko.yaml` | `type: taiko` + `aura` | `taiko` + `pultec` | Japanese *O-Daiko* carved keyaki-wood barrel drum sweeping center *don* boom to wooden rim *ka* | `chirpers14-t2` v8 |
| `patches/taiko-grancassa.yaml` | `type: taiko` + `aura` | `grancassa` + `dbx120` | Symphonic 36-inch orchestral concert bass drum with continuous wool-mallet roll | `chirpers14-t2` v8 |
| `patches/taiko-tom.yaml` | `type: taiko` | `tom` | Studio 3-ply maple concert rack/floor tom with coupled head pitch droop | `chirpers14-t2` v8 |
| `patches/taiko-bendir.yaml` | `type: taiko` | `bendir` | North African Sufi wooden frame drum with internal stretched gut buzz-snares | `chirpers14-t2` v8 |
| `patches/taiko-timbale.yaml` | `type: taiko` | `timbale` | Afro-Cuban shallow brass/steel *Timbale* sweeping open head to metallic *cáscara* rimshot | `chirpers14-t2` v8 |
| `patches/consort-viol.yaml` | `type: consort` + `aura` | `viol` + `dolbya` | Renaissance *Viola da Gamba* 6-string fretted gut consort bow | `chirpers14-t2` v8 |
| `patches/consort-crumhorn.yaml` | `type: consort` | `crumhorn` | Renaissance J-curved windcap cylindrical double-reed *Crumhorn* with live reed bite | `chirpers14-t2` v8 |
| `patches/consort-cornett.yaml` | `type: consort` | `cornett` | Renaissance *Cornetto* leather-wrapped curved wooden lip-reed horn | `chirpers14-t2` v8 |
| `patches/consort-regal.yaml` | `type: consort` + `aura` | `regal` + `iron` | 16th-century tabletop *Bible Regal* short-resonator beating-reed organ | `chirpers14-t2` v8 |
| `patches/consort-serpent.yaml` | `type: consort` + `aura` | `serpent` + `pultec` | Renaissance S-curved walnut-and-leather bass lip-reed *Serpent* | `chirpers14-t2` v8 |
| `patches/curio-toypiano.yaml` | `type: curio` + `aura` | `toypiano` + `aphex` | 1872 Schoenhut cantilevered steel-rod toy piano with hollow wooden hammer clunk | `chirpers14-t2` v8 |
| `patches/curio-omnichord.yaml` | `type: curio` | `omnichord` | 1981 Suzuki Omnichord analog chord organ with live LFO SonicString harp strumplate | `chirpers14-t2` v8 |
| `patches/curio-stylophone.yaml` | `type: curio` | `stylophone` | 1968 Dubreq Stylophone pocket synth with stylus scratch and 1-inch speaker formant | `chirpers14-t2` v8 |
| `patches/curio-flexatone.yaml` | `type: curio` | `flexatone` | Thumb-bent singing spring-steel Flexatone with continuous LFO glissando and rattle | `chirpers14-t2` v8 |
| `patches/curio-kazoo.yaml` | `type: curio` | `kazoo` | Wax-paper buzzing membrane Kazoo sweeping live `oo`-`aa`-`ee` mouth-wah vowel | `chirpers14-t2` v8 |

## Silk-road & folk bowed fiddles, 5-voice modal chord resonators & Hilbert SSB frequency shifters (`fiddle`, `resonator`, `freqshift`, pin `cde02779`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/fiddle-erhu.yaml` | `type: fiddle` | `erhu` | Chinese hexagonal python-skin Erhu spike fiddle with singing vocal formants and microtonal slide | `chirpers14-t1` v9 |
| `patches/fiddle-sarangi.yaml` | `type: fiddle` | `sarangi` | North Indian carved-wood Sarangi bowed lute with sympathetic tarab under-string shimmer | `chirpers14-t1` v9 |
| `patches/fiddle-hardanger.yaml` | `type: fiddle` | `hardanger` | Norwegian Hardingfele folk fiddle with open-fifth drone and sympathetic under-strings | `chirpers14-t1` v9 |
| `patches/fiddle-morinkhuur.yaml` | `type: fiddle` | `morinkhuur` | Mongolian Morin Khuur horsehead fiddle with deep steppe soundbox and fifth drone | `chirpers14-t1` v9 |
| `patches/fiddle-kemenche.yaml` | `type: fiddle` | `kemenche` | Black Sea pear-body Kemenche with incisive nasal singing lead and rosin bite | `chirpers14-t1` v9 |
| `patches/resonator-marimba.yaml` | `type: resonator` | `marimba` | 5-voice arch-cut rosewood modal marimba chord resonator bank | `chirpers14-t1` v9 |
| `patches/resonator-plate.yaml` | `type: resonator` | `plate` | 5-voice thin glass/metal sheet inharmonic modal chord resonator wash | `chirpers14-t1` v9 |
| `patches/resonator-tube.yaml` | `type: resonator` | `tube` | 5-voice open architectural wind-tube harmonic chord resonator | `chirpers14-t1` v9 |
| `patches/freqshift-echo.yaml` | `type: freqshift` | `echo` | Valhalla FreqEcho pitch-spiralling single-sideband feedback delay synth pluck | `chirpers14-t1` v9 |
| `patches/freqshift-barber.yaml` | `type: freqshift` | `barber` | Endless quadrature barber-pole single-sideband ambient pad | `chirpers14-t1` v9 |
| `patches/freqshift-bell.yaml` | `type: freqshift` | `bell` | Cross-coupled upper/lower sideband metallic Bode bell percussion | `chirpers14-t1` v9 |

## Physical kinetic environmental instruments, 12-band fixed filter banks & 3D shoebox rooms (`kinetic`, `filterbank`, `reflect`, pin `1c83a954`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/kinetic-windchime.yaml` | `type: kinetic` + `reflect` | `windchime` + `abbey` | Suspended wind chimes morphing bamboo to brass tubing under live wind gust | `chirpers14-t2` v9 |
| `patches/kinetic-rainstick.yaml` | `type: kinetic` | `rainstick` | Chilean cactus rainstick tumbling pebbles over internal spiral thorns | `chirpers14-t2` v9 |
| `patches/kinetic-thunder.yaml` | `type: kinetic` + `reflect` | `thunder` + `catacomb` | Orchestral suspended spring-steel thunder sheet flexural modal rumble | `chirpers14-t2` v9 |
| `patches/kinetic-ocean.yaml` | `type: kinetic` | `ocean` | Double-headed ocean drum rolling steel shot across tilted skin surf swell | `chirpers14-t2` v9 |
| `patches/kinetic-clockwork.yaml` | `type: kinetic` + `reflect` | `clockwork` + `tiled` | Brass anchor-escapement clockwork ratchet gears and winding mainspring ticks | `chirpers14-t2` v9 |
| `patches/filterbank-moog914.yaml` | `type: analog` + `filterbank` | `ms20` + `moog914` | Analog saw brass sculpted through 1967 Moog 914 12-band Fixed Filter Bank | `chirpers14-t2` v9 |
| `patches/filterbank-buchla296.yaml` | `type: analog` + `filterbank` | `prophet5` + `buchla296` | West-Coast analog pulse animated by 1973 Buchla 296 odd/even spectral emphasis | `chirpers14-t2` v9 |
| `patches/filterbank-bark.yaml` | `type: analog` + `filterbank` | `obxa` + `bark` | Psychoacoustic 12-band Bark critical-band resonant bass | `chirpers14-t2` v9 |
| `patches/filterbank-vowel.yaml` | `type: analog` + `filterbank` | `juno` + `vowel` | Choral resonant formant-clustered 12-band Vowel Filter Bank pad | `chirpers14-t2` v9 |
| `patches/filterbank-prism.yaml` | `type: curio` + `filterbank` | `toypiano` + `prism` | Harmonic crystalline Prism 12-band filterbank plucks with wide L/R band panning | `chirpers14-t2` v9 |
| `patches/reflect-stairwell.yaml` | `type: taiko` + `reflect` | `timbale` + `stairwell` | Taiko & timbale battery placed in a 3D concrete Stairwell early-reflection room | `chirpers14-t2` v9 |
| `patches/reflect-catacomb.yaml` | `type: consort` + `reflect` | `cornett` + `catacomb` | Renaissance Cornetto placed deep inside a reverberant stone Catacomb | `chirpers14-t2` v9 |

## Prepared piano, PolyBLEP supersaw/Swarmatron clusters & Curtis Roads Pulsar Synthesis (`prepared`, `swarm`, `pulsar`, pin `1c83a954`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/prepared-bolt.yaml` | `type: prepared` + `reflect` | `bolt` + `abbey` | John Cage threaded brass bolt & rattling loose washer wedged between piano strings | `chirpers14-t1` v10 |
| `patches/prepared-felt.yaml` | `type: prepared` + `reflect` | `felt` + `booth` | Close-mic thick wool-felt dampened upright piano with wooden keybed knock | `chirpers14-t1` v10 |
| `patches/prepared-muted.yaml` | `type: prepared` + `reflect` | `muted` + `abbey` | Palm/putty-muted woody prepared strings with decelerating screw gravity bounces | `chirpers14-t1` v10 |
| `patches/prepared-ebow.yaml` | `type: prepared` + `reflect` | `ebow` + `catacomb` | Infinite-sustain electromagnetic E-bowed piano string with harmonic overtone bloom | `chirpers14-t1` v10 |
| `patches/prepared-pluck.yaml` | `type: prepared` + `reflect` | `pluck` + `abbey` | Direct interior cast-iron piano harp pizzicato with spruce soundboard resonance | `chirpers14-t1` v10 |
| `patches/swarm-jp8000.yaml` | `type: swarm` + `reflect` | `jp8000` + `tiled` | 1997 Roland JP-8000 7-oscillator asymmetric PolyBLEP Supersaw + 24 dB/oct ladder | `chirpers14-t1` v10 |
| `patches/swarm-swarmatron.yaml` | `type: swarm` + `reflect` | `swarmatron` + `catacomb` | Dewanatron Swarmatron 8-voice continuous ribbon-fanned beating cluster synth | `chirpers14-t1` v10 |
| `patches/swarm-hypersaw.yaml` | `type: swarm` + `reflect` | `hypersaw` + `abbey` | Access Virus TI 9-oscillator symmetric Hypersaw lead with -1 octave sub | `chirpers14-t1` v10 |
| `patches/swarm-hoover.yaml` | `type: swarm` + `reflect` | `hoover` + `stairwell` | 1990 Roland Alpha Juno-2 multi-rate chorus-swept PWM rave Hoover swarm | `chirpers14-t1` v10 |
| `patches/swarm-chord.yaml` | `type: swarm` + `reflect` | `chord` + `tiled` | 8-voice harmonic overtonal fifth-octave stadium chord cluster wall | `chirpers14-t1` v10 |
| `patches/pulsar-vocal.yaml` | `type: pulsar` + `reflect` | `vocal` + `abbey` | Curtis Roads Pulsar Synthesis dual-formant Hann-windowed vocal pulsaret | `chirpers14-t1` v10 |
| `patches/pulsar-brass.yaml` | `type: pulsar` + `reflect` | `brass` + `stairwell` | Curtis Roads Pulsar Synthesis asymmetric exponential-decay odd-harmonic brass burst | `chirpers14-t1` v10 |
| `patches/pulsar-glitch.yaml` | `type: pulsar` + `reflect` | `glitch` + `stairwell` | Rubbery FM-chirp IDM pulsaret with Euclidean burst-masking sub-harmonics | `chirpers14-t1` v10 |
| `patches/pulsar-sub.yaml` | `type: pulsar` | `sub` | Phase-locked fundamental sub-bass paired with compressed high-formant ping | `chirpers14-t1` v10 |
| `patches/pulsar-prism.yaml` | `type: pulsar` + `reflect` | `prism` + `tiled` | Twin orthogonal inharmonic FM crystalline bell-pulsaret (`1 : 2.756`) | `chirpers14-t1` v10 |

## Circuit-bent hardware, CMOS logic, R-2R DAC & analog/polyphonic octave pedals (`circuit`, `octaver`, pin `a20ac1ed`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/circuit-apc.yaml` | `type: circuit` | `apc` | 1980 Forrest Mims Atari Punk Console dual-555 stepped-tone staircase synth | `chirpers14-t2` v10 |
| `patches/circuit-lunetta.yaml` | `type: circuit` | `lunetta` | Stanley Lunetta CD40106/CD4040 CMOS Hex-Schmitt XOR-ring binary divider synth | `chirpers14-t2` v10 |
| `patches/circuit-bent.yaml` | `type: circuit` | `bent` | Battery-starved circuit-bent toy ROM synth with voltage-sag droop and bus-short shards | `chirpers14-t2` v10 |
| `patches/circuit-speak.yaml` | `type: circuit` | `speak` | Playable pitched 1978 TMS5220 bent speech-chip 3-formant voice sweeping `oo`-`ah`-`ee` | `chirpers14-t2` v10 |
| `patches/circuit-r2r.yaml` | `type: circuit` | `r2r` | Vintage 4-to-6-bit R-2R resistor-ladder stepped zero-order-hold DAC synth | `chirpers14-t2` v10 |
| `patches/octaver-oc2.yaml` | `type: upright` + `octaver` | `fretless` + `oc2` | Fretless bass anchored through 1982 Boss OC-2 analog flip-flop -1/-2 octave divider | `chirpers14-t2` v10 |
| `patches/octaver-octavia.yaml` | `type: guitar` + `octaver` | `electric` + `octavia` | Electric guitar solo singing through 1967 Roger Mayer Octavia full-wave +1 octave fuzz | `chirpers14-t2` v10 |
| `patches/octaver-mutron.yaml` | `type: struck` + `octaver` | `clavinet` + `mutron` | Funky clavinet riff through 1972 Mu-Tron Octave Divider + Ringer | `chirpers14-t2` v10 |
| `patches/octaver-pog.yaml` | `type: mandolin` + `octaver` | `mandolin` + `pog` | Mandolin transformed into 12-string organ wall via WSOLA polyphonic POG | `chirpers14-t2` v10 |
| `patches/octaver-suborgan.yaml` | `type: flute` + `octaver` | `concert` + `suborgan` | Concert flute expanded into cathedral pipe-organ -1/-2 sub + +1/+19st twelfth stack | `chirpers14-t2` v10 |

## Subharmonic polyrhythm synth & optical envelope auto-wah filters (`subharm`, `envfilter`, pin `848b7cb4`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/subharm-subharm.yaml` | `type: subharm` + `reflect` | `subharm` + `abbey` | Moog Subharmonicon 2-VCO + 4 Just-Intonation subharmonic divider polyrhythm synth | `chirpers14-t2` v11 |
| `patches/subharm-undertone.yaml` | `type: subharm` + `spring` | `undertone` + `accutronics` | Rich Hindemith-Trautonium resonant subharmonic undertone chord organ | `chirpers14-t2` v11 |
| `patches/subharm-polyclock.yaml` | `type: subharm` + `reflect` | `polyclock` + `tiled` | Polyrhythmic 3:4:5:7 clock-gated Moog ladder subharmonic arpeggiator | `chirpers14-t2` v11 |
| `patches/subharm-mixtur.yaml` | `type: subharm` + `reflect` | `mixtur` + `catacomb` | 1952 Oskar Sala Mixtur-Trautonium 4-subharmonic neon-tube divider + formant filter | `chirpers14-t2` v11 |
| `patches/subharm-subacid.yaml` | `type: subharm` + `reflect` | `subacid` + `booth` | Acidic resonant 4-pole ladder subharmonic bass with live divider overdrive | `chirpers14-t2` v11 |
| `patches/envfilter-mutron3.yaml` | `type: struck` + `envfilter` | `clavinet` + `mutron3` | Clavinet funk through 1972 Musitronics Mu-Tron III optical vactrol auto-wah | `chirpers14-t2` v11 |
| `patches/envfilter-qtron.yaml` | `type: guitar` + `envfilter` | `electric` + `qtron` | Electric guitar lead through EHX Q-Tron+ up/down dual-band envelope auto-wah | `chirpers14-t2` v11 |
| `patches/envfilter-bassball.yaml` | `type: upright` + `envfilter` | `fretless` + `bassball` | Fretless bass through 1978 EHX Bassballs twin resonant fuzzy vocal filter | `chirpers14-t2` v11 |
| `patches/envfilter-stepfilter.yaml` | `type: analog` + `envfilter` | `prophet5` + `stepfilter` | Analog poly synth sliced through 1977 Oberheim S&H resonant Step Filter | `chirpers14-t2` v11 |
| `patches/envfilter-vowelenv.yaml` | `type: analog` + `envfilter` | `ms20` + `vowelenv` | MS-20 analog saw talking through envelope-driven dual-formant oo-ah-ee wah | `chirpers14-t2` v11 |

## Bowed friction idiophones & 12-band frequency-dispersive spectral delay (`friction`, `specdelay`, pin `a20ac1ed`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/friction-daxophone.yaml` | `type: friction` | `daxophone` | 1987 Hans Reichel bowed hardwood tongue with curved dax-block vocal glides | `chirpers14-t1` v11 |
| `patches/friction-apprehension.yaml` | `type: friction` | `apprehension` | Mark Korven bowed steel rulers and tension springs inside a dark wood resonator | `chirpers14-t1` v11 |
| `patches/friction-bowcymbal.yaml` | `type: friction` | `bowcymbal` | Bowed orchestral Turkish B20 bronze cymbal rim with shimmering overtone halo | `chirpers14-t1` v11 |
| `patches/friction-springdrum.yaml` | `type: friction` | `springdrum` | Bowed and scraped helical tension spring bolted to a resonant drumhead | `chirpers14-t1` v11 |
| `patches/friction-nailviolin.yaml` | `type: friction` | `nailviolin` | 1740 Johann Wilde Nagelgeige bent iron-pin nail violin with clear singing resonance | `chirpers14-t1` v11 |
| `patches/specdelay-rise.yaml` | `type: specdelay` | `rise` | 12-band ascending low-to-high spectral-rainbow delay bank on warm plucked chime | `chirpers14-t1` v11 |
| `patches/specdelay-fall.yaml` | `type: specdelay` | `fall` | 12-band descending high-to-low sparkling spectral cascade on crystalline pluck | `chirpers14-t1` v11 |
| `patches/specdelay-prism.yaml` | `type: specdelay` | `prism` | Alternating L/R golden-ratio stereo ping-pong spectral delay across 12 bands | `chirpers14-t1` v11 |
| `patches/specdelay-smear.yaml` | `type: specdelay` | `smear` | Tight logarithmic 12-band spectral mist dissolving plucks into shimmering blur | `chirpers14-t1` v11 |
| `patches/specdelay-bounce.yaml` | `type: specdelay` | `bounce` | Symmetric V-curve mid-first spectral delay blooming outward to bass and treble | `chirpers14-t1` v11 |

## Eventide H3000 dual-voice harmonizer & helical-waveguide spring tanks (`harmony`, `spring`, pin `848b7cb4`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/harmony-fifth.yaml` | `type: harmony` | `fifth` | Eventide H3000 stereo power-fifth (+7 st L) and octave (+12 st R) lead harmonizer | `chirpers14-t1` v12 |
| `patches/harmony-third.yaml` | `type: harmony` | `third` | Eventide H3000 twin-lead minor triad harmonizer (+3 st L / +7 st R) | `chirpers14-t1` v12 |
| `patches/harmony-fourth.yaml` | `type: harmony` | `fourth` | Eventide H3000 suspended quartal shimmer (-5 st L / +5 st R) electric piano cloud | `chirpers14-t1` v12 |
| `patches/harmony-micropitch.yaml` | `type: harmony` | `micropitch` | 1988 Eventide H3000 #231 MicroPitchShift (+9c @ 11ms L / -9c @ 19ms R) wide stereo voice | `chirpers14-t1` v12 |
| `patches/harmony-crystal.yaml` | `type: harmony` | `crystal` | Regenerative Eventide H3000 Crystals ascending harmonic pitch-climbing shimmer tower | `chirpers14-t1` v12 |
| `patches/spring-fender6g15.yaml` | `type: spring` | `fender6g15` | 1961 Fender 6G15 outboard 6K6 tube surf reverb tank with deep helical drip chirp | `chirpers14-t1` v12 |
| `patches/spring-accutronics.yaml` | `type: spring` | `accutronics` | Accutronics Type 4 triple-spring combo amplifier reverb tank on crisp electric piano | `chirpers14-t1` v12 |
| `patches/spring-spaceecho.yaml` | `type: spring` | `spaceecho` | 1974 Roland RE-201 Space Echo dual-spring tank with tight metallic dub mid-bark | `chirpers14-t1` v12 |
| `patches/spring-tubby.yaml` | `type: spring` | `tubby` | King Tubby Fisher Spacexpander dub spring tank with resonant clang and long wash | `chirpers14-t1` v12 |
| `patches/spring-vermona.yaml` | `type: spring` | `vermona` | Vermona Retroverb exposed physical spring tank with mechanical shake-crash rattle | `chirpers14-t1` v12 |

## Classic speech chips, talkbox & direct-drive vinyl battle scratching (`phoneme`, `scratch`, pin `818eadf0`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/phoneme-tms5220.yaml` | `type: phoneme` | `tms5220` | 1978 TI Speak & Spell chirp-excited LPC-10 lattice + 8 kHz clock step | `chirpers14-t1` v13 |
| `patches/phoneme-votrax.yaml` | `type: phoneme` | `votrax` | 1980 Kraftwerk Votrax SC-01 cascade switched-capacitor phoneme chip | `chirpers14-t1` v13 |
| `patches/phoneme-talkbox.yaml` | `type: phoneme` | `talkbox` | 1973 Heil tube-in-mouth overdriven funk vocal-tract talkbox lead | `chirpers14-t1` v13 |
| `patches/phoneme-klatt.yaml` | `type: phoneme` | `klatt` | 1980 Dennis Klatt MIT cascade+parallel glottal/nasal singing formant synth | `chirpers14-t1` v13 |
| `patches/phoneme-robot.yaml` | `type: phoneme` | `robot` | Poly-carrier harmonic chordal metallic speech and vocoder-voice synthesizer | `chirpers14-t1` v13 |
| `patches/scratch-fresh.yaml` | `type: scratch` | `fresh` | 1983 Ahh/Fresh vocal battle-record vinyl groove with baby/chirp scrubbing | `chirpers14-t1` v13 |
| `patches/scratch-horn.yaml` | `type: scratch` | `horn` | 1970s funk brass/orchestra-hit vinyl stab with transformer/crab fader cuts | `chirpers14-t1` v13 |
| `patches/scratch-rhodes.yaml` | `type: scratch` | `rhodes` | Dusty jazz-hop electric-piano minor-7th vinyl groove with warp and backspin | `chirpers14-t1` v13 |
| `patches/scratch-break.yaml` | `type: scratch` | `break` | Funky kick-snare-hat drum-break vinyl groove scrubbed with flare fader cuts | `chirpers14-t1` v13 |
| `patches/scratch-siren.yaml` | `type: scratch` | `siren` | Cosmic dub/sci-fi harmonic sweep vinyl groove with SL-1200 motor-off spin-stop | `chirpers14-t1` v13 |

## Analog electronic drums & 3D HRTF binaural spatializer (`edrum`, `binaural`, pin `818eadf0`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/edrum-simmons.yaml` | `type: edrum` + `reflect` | `simmons` + `stairwell` | 1981 Simmons SDS-V hexagonal electronic drum with CEM3320 LP and stick click | `chirpers14-t2` v12 |
| `patches/edrum-synare.yaml` | `type: edrum` + `spring` | `synare` + `tubby` | 1978 Star Instruments Synare 3 disco/dub UFO space drum with LFO laser wobble | `chirpers14-t2` v12 |
| `patches/edrum-syndrum.yaml` | `type: edrum` + `reflect` | `syndrum` + `booth` | 1977 Pollard Syndrum classic rubbery pitch-dropping analog disco tom | `chirpers14-t2` v12 |
| `patches/edrum-lpgbongo.yaml` | `type: edrum` + `reflect` | `lpgbongo` + `abbey` | West-Coast passive Buchla 292 optical vactrol lowpass-gate 2-op FM bongo | `chirpers14-t2` v12 |
| `patches/edrum-metalperc.yaml` | `type: edrum` + `reflect` | `metalperc` + `tiled` | 6-oscillator inharmonic ring-mod electronic metallic percussion | `chirpers14-t2` v12 |
| `patches/binaural-studio.yaml` | `type: analog` + `binaural` | `prophet5` + `studio` | Warm Prophet-5 chord placed in near-field studio 3D HRTF stage | `chirpers14-t2` v12 |
| `patches/binaural-headphone.yaml` | `type: flute` + `binaural` | `concert` + `headphone` | Flute melody sculpted through Woodworth ITD + Brown-Duda head-shadow HRTF | `chirpers14-t2` v12 |
| `patches/binaural-speaker.yaml` | `type: upright` + `binaural` | `fretless` + `speaker` | Fretless bass stabilized with Meier/Bauer speaker-safe 3D crossfeed | `chirpers14-t2` v12 |
| `patches/binaural-overhead.yaml` | `type: curio` + `binaural` | `toypiano` + `overhead` | Crystal plucks elevated to zenith via Kemar pinna notch lift | `chirpers14-t2` v12 |
| `patches/binaural-orbit3d.yaml` | `type: subharm` + `binaural` | `undertone` + `orbit3d` | Lush subharmonic undertone pad orbiting continuously around the 3D hemisphere | `chirpers14-t2` v12 |

## Real-time YIN+WSOLA hard-tune & 8-tap geometric multitap delays (`hardtune`, `multitap`, pin `d88545a8`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/hardtune-chromatic.yaml` | `type: voice` + `hardtune` | `chromatic` | 12-TET chromatic Cher/T-Pain hard-step scale-locked vocal lead | `chirpers14-t1` v14 |
| `patches/hardtune-major.yaml` | `type: voice` + `hardtune` | `major` | Ionian major scale-locked hard-tune singing vocal synth | `chirpers14-t1` v14 |
| `patches/hardtune-minor.yaml` | `type: voice` + `hardtune` | `minor` | Aeolian minor scale-locked hard-tune vocal synth | `chirpers14-t1` v14 |
| `patches/hardtune-dorian.yaml` | `type: voice` + `hardtune` | `dorian` | D-Dorian modal hard-tune singing vocal lead | `chirpers14-t1` v14 |
| `patches/hardtune-pentatonic.yaml` | `type: voice` + `hardtune` | `pentatonic` | D minor pentatonic hard-tune pop/blues lead | `chirpers14-t1` v14 |
| `patches/multitap-bounce.yaml` | `type: pluck` + `multitap` | `bounce` | Accelerating gravity bouncing-ball 8-tap stereo pluck | `chirpers14-t1` v14 |
| `patches/multitap-decel.yaml` | `type: epiano` + `multitap` | `decel` | Decelerating expanding elastic comet 8-tap chime | `chirpers14-t1` v14 |
| `patches/multitap-polyrhythm.yaml` | `type: osc` + `multitap` | `polyrhythm` | Interlocking 3:4:5:7 rational polyrhythmic 8-tap stereo synth matrix | `chirpers14-t1` v14 |
| `patches/multitap-golden.yaml` | `type: epiano` + `multitap` | `golden` | Fibonacci golden-ratio non-coincident ambient 8-tap shimmer | `chirpers14-t1` v14 |
| `patches/multitap-reverse.yaml` | `type: osc` + `multitap` | `reverse` | 8-tap staggered Hann-windowed reverse echo halo | `chirpers14-t1` v14 |

## Vintage sampler DACs & tube/varistor harmonic tremolo (`dac`, `harmtrem`, pin `d88545a8`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/dac-sp1200.yaml` | `type: edrum` + `dac` | `simmons` + `sp1200` | 1987 E-mu SP-1200 12-bit 26 kHz SSM2044 lowpass crunch on Simmons electro drums | `chirpers14-t2` v13 |
| `patches/dac-mpc60.yaml` | `type: edrum` + `dac` | `syndrum` + `mpc60` | 1988 Akai MPC60 Roger Linn punchy 12-bit 40 kHz boom-bap crunch on Syndrum | `chirpers14-t2` v13 |
| `patches/dac-mirage.yaml` | `type: analog` + `dac` | `juno` + `mirage` | 1984 Ensoniq Mirage gritty 8-bit CEM3328 analog-filtered vintage sampler pad | `chirpers14-t2` v13 |
| `patches/dac-s950.yaml` | `type: subharm` + `dac` | `subacid` + `s950` | 1988 Akai S950 12-bit variable-bandwidth jungle/house sampler sub-bass | `chirpers14-t2` v13 |
| `patches/dac-sk1.yaml` | `type: curio` + `dac` | `toypiano` + `sk1` | 1985 Casio SK-1 8-bit 9.38 kHz aliased lo-fi pocket-sampler toy lead | `chirpers14-t2` v13 |
| `patches/harmtrem-brownface.yaml` | `type: guitar` + `harmtrem` | `electric` + `brownface` | 1961 Fender 6G9 Brownface split-band 12AX7 harmonic tremolo on electric guitar | `chirpers14-t2` v13 |
| `patches/harmtrem-magnatone.yaml` | `type: struck` + `harmtrem` | `clavinet` + `magnatone` | 1958 Magnatone 280 varistor true pitch-bending stereo vibrato on struck keys | `chirpers14-t2` v13 |
| `patches/harmtrem-optotrem.yaml` | `type: analog` + `harmtrem` | `prophet5` + `optotrem` | 1964 Fender Blackface optical neon-CdS photocell asymmetric swampy tremolo | `chirpers14-t2` v13 |
| `patches/harmtrem-suitcase.yaml` | `type: subharm` + `harmtrem` | `undertone` + `suitcase` | 1973 Rhodes Suitcase stereo L/R opposite-phase auto-panning harmonic pad | `chirpers14-t2` v13 |
| `patches/harmtrem-biastrem.yaml` | `type: flute` + `harmtrem` | `concert` + `biastrem` | 1959 Vox AC15/Princeton EL84 cathode bias-wiggle harmonic sag tremolo | `chirpers14-t2` v13 |

## Microsound clouds, B20 bronze cymbals, through-zero flangers & STFT spectral FX (`microsound`, `cymbal`, `flanger`, `spectra`, pin `c90ada0c`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/microsound-cello.yaml` | `type: microsound` | `cello` | Asymmetric multi-grain bowed cello shimmer cloud | `chirpers14-t3` v1 |
| `patches/microsound-glass.yaml` | `type: microsound` | `glass` | Crystalline harmonic glass-harp microsound cloud | `chirpers14-t3` v1 |
| `patches/microsound-choir.yaml` | `type: microsound` | `choir` | Cathedral formant-vowel granular choir cloud | `chirpers14-t3` v1 |
| `patches/microsound-tape.yaml` | `type: microsound` | `tape` | Warm wow-and-flutter spliced tape grain loop | `chirpers14-t3` v1 |
| `patches/microsound-metal.yaml` | `type: microsound` | `metal` | Shimmering inharmonic struck bronze grain texture | `chirpers14-t3` v1 |
| `patches/cymbal-hihat.yaml` | `type: cymbal` | `hihat` | 14-inch Turkish B20 bronze paired hi-hat with live foot-pedal open/choke | `chirpers14-t3` v1 |
| `patches/cymbal-ride.yaml` | `type: cymbal` | `ride` | 22-inch hand-hammered jazz ride with brass sizzle rivets | `chirpers14-t3` v1 |
| `patches/cymbal-crash.yaml` | `type: cymbal` | `crash` | 18-inch thin dark B20 bronze crash with von Karman shimmer | `chirpers14-t3` v1 |
| `patches/cymbal-china.yaml` | `type: cymbal` | `china` | 20-inch upturned-flange trashy Wuhan China cymbal | `chirpers14-t3` v1 |
| `patches/cymbal-splash.yaml` | `type: cymbal` | `splash` | 10-inch bright fast-blooming bronze accent splash | `chirpers14-t3` v1 |
| `patches/flanger-tzf.yaml` | `type: flanger` | `tzf` | 1966 Abbey Road dual-deck through-zero tape flanged synth pad | `chirpers14-t3` v1 |
| `patches/flanger-mistress.yaml` | `type: flanger` | `mistress` | 1976 EHX Electric Mistress silky liquid BBD chord pluck | `chirpers14-t3` v1 |
| `patches/flanger-ada.yaml` | `type: flanger` | `ada` | 1977 A/DA Flanger 16:1 hollow negative-feedback jet synth | `chirpers14-t3` v1 |
| `patches/flanger-jet.yaml` | `type: flanger` | `jet` | Counter-sweeping 180-deg stereo through-zero 3D psychedelic jet pad | `chirpers14-t3` v1 |
| `patches/flanger-chord.yaml` | `type: flanger` | `chord` | Pitched regenerative metallic comb resonator flanger | `chirpers14-t3` v1 |
| `patches/spectra-blur.yaml` | `type: spectra` | `blur` | 1024-pt STFT GRM Evolution liquid spectral smear glass pad | `chirpers14-t3` v1 |
| `patches/spectra-sieve.yaml` | `type: spectra` | `sieve` | 1024-pt STFT pitched harmonic-comb sieve turning noise into bells | `chirpers14-t3` v1 |
| `patches/spectra-robot.yaml` | `type: spectra` | `robot` | 1024-pt STFT IRCAM phase-locked glassy metallic robotizer | `chirpers14-t3` v1 |
| `patches/spectra-contrast.yaml` | `type: spectra` | `contrast` | 1024-pt STFT spectral peak sharpener & airy whisper gate | `chirpers14-t3` v1 |
| `patches/spectra-stretch.yaml` | `type: spectra` | `stretch` | 1024-pt STFT nonlinear FFT bin warp morphing partials into bells | `chirpers14-t3` v1 |

## Nature synthesis, 16-bit arcade FM, rhythmic step-gates & BBD ensemble FX (`bio`, `fmchip`, `stepgate`, `ensemble`, pin `c90ada0c`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/bio-birdsong.yaml` | `type: bio` | `birdsong` | Syrinx two-voice vocal-tract harmonic birdsong | `chirpers14-t4` v1 |
| `patches/bio-whale.yaml` | `type: bio` | `whale` | Deep slow-pitch humpback ocean-reverb vocal drone | `chirpers14-t4` v1 |
| `patches/bio-cicada.yaml` | `type: bio` | `cicada` | Resonant sac + tymbal stridulation summer insect chorus | `chirpers14-t4` v1 |
| `patches/bio-brook.yaml` | `type: bio` | `brook` | Minnaert bubble-chirp mountain brook stream texture | `chirpers14-t4` v1 |
| `patches/bio-hearth.yaml` | `type: bio` | `hearth` | Low hearth roar + stochastic thermal-pop firelight crackle | `chirpers14-t4` v1 |
| `patches/fmchip-ym2612.yaml` | `type: fmchip` | `ym2612` | 1988 Sega Genesis 4-op FM slap bass with 9-bit ladder DAC grit | `chirpers14-t4` v1 |
| `patches/fmchip-opl2.yaml` | `type: fmchip` | `opl2` | 1985 AdLib/SoundBlaster 2-op log-sin/exp FM arcade chord voice | `chirpers14-t4` v1 |
| `patches/fmchip-ym2151.yaml` | `type: fmchip` | `ym2151` | 1984 Yamaha OPM arcade stereo 4-op metallic FM lead | `chirpers14-t4` v1 |
| `patches/fmchip-opna.yaml` | `type: fmchip` | `opna` | 1987 PC-98 / Neo Geo YM2608 warm high-headroom 4-op FM arp | `chirpers14-t4` v1 |
| `patches/fmchip-opz.yaml` | `type: fmchip` | `opz` | 1988 Yamaha TX81Z 8-waveform 4-op crunchy metallic FM voice | `chirpers14-t4` v1 |
| `patches/stepgate-trance.yaml` | `type: stepgate` | `trance` | 16-step pumping trance-gate on analog OB-8 stereo pad | `chirpers14-t4` v1 |
| `patches/stepgate-chopper.yaml` | `type: stepgate` | `chopper` | Razor 32nd-note tremolo chopper gate on subharm synth | `chirpers14-t4` v1 |
| `patches/stepgate-polyrhythm.yaml` | `type: stepgate` | `polyrhythm` | Asymmetric Euclidean polyrhythmic stereo step-gate matrix | `chirpers14-t4` v1 |
| `patches/stepgate-dub.yaml` | `type: stepgate` | `dub` | Dub off-beat accent skank gate on struck clavinet | `chirpers14-t4` v1 |
| `patches/stepgate-shimmer.yaml` | `type: stepgate` | `shimmer` | Velocity-tiered stereo ping-pong shimmer gate on analog pad | `chirpers14-t4` v1 |
| `patches/ensemble-solina.yaml` | `type: ensemble` | `solina` | 1974 ARP Solina 3-phase 120-deg dual-LFO BBD string machine | `chirpers14-t4` v1 |
| `patches/ensemble-dimd.yaml` | `type: ensemble` | `dimd` | 1979 Roland SDD-320 Dimension D stationary cross-coupled widener | `chirpers14-t4` v1 |
| `patches/ensemble-juno.yaml` | `type: ensemble` | `juno` | 1984 Roland Juno-106 dual-MN3009 triangle-LFO synth chorus | `chirpers14-t4` v1 |
| `patches/ensemble-ce1.yaml` | `type: ensemble` | `ce1` | 1976 Boss CE-1 warm JFET preamp + MN3002 fretless bass chorus | `chirpers14-t4` v1 |
| `patches/ensemble-trichorus.yaml` | `type: ensemble` | `trichorus` | 1982 Dytronics CS-5 3-tap L/C/R stereo flute tri-chorus | `chirpers14-t4` v1 |

## Physical whistles & West-Coast analog wavefolders (`whistle`, `wavefold`, pin `91175e9f`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/whistle-human.yaml` | `type: whistle` | `human` | Ennio Morricone / Andrew Bird oral-cavity lip whistle with scoop & vibrato | `chirpers14-t3` v2 |
| `patches/whistle-slide.yaml` | `type: whistle` | `slide` | Brass piston slide whistle with wide aerodynamic glissando swoop | `chirpers14-t3` v2 |
| `patches/whistle-tin.yaml` | `type: whistle` | `tin` | Irish penny tin whistle with fipple labium chiff & 2nd-register overblow | `chirpers14-t3` v2 |
| `patches/whistle-steam.yaml` | `type: whistle` | `steam` | 5-chime cast-bronze locomotive steam chord whistle with boiler sag | `chirpers14-t3` v2 |
| `patches/whistle-pea.yaml` | `type: whistle` | `pea` | Acme Thunderer brass referee whistle with 24-38 Hz chaotic cork-pea trill | `chirpers14-t3` v2 |
| `patches/wavefold-buchla.yaml` | `type: osc` + `wavefold` | `buchla` | 1976 Don Buchla 259 5-stage parallel diode-bridge wavefolded synth | `chirpers14-t3` v2 |
| `patches/wavefold-serge.yaml` | `type: osc` + `wavefold` | `serge` | 1974 Serge VCM Middle Wave Multiplier smooth odd-symmetry harmonic pad | `chirpers14-t3` v2 |
| `patches/wavefold-lockhart.yaml` | `type: osc` + `wavefold` | `lockhart` | Cascaded BJT transistor Lockhart wavefolder with razor-sharp dynamic bite | `chirpers14-t3` v2 |
| `patches/wavefold-cheby.yaml` | `type: osc` + `wavefold` | `cheby` | Dynamic orthogonal Chebyshev polynomial (T2..T7) harmonic sculptor | `chirpers14-t3` v2 |
| `patches/wavefold-octave.yaml` | `type: pluck` + `wavefold` | `octave` | 1967 Roger Mayer Octavia full-wave transformer octave-up rectifier lead | `chirpers14-t3` v2 |

## Tuned PVC pipes & vintage tube/opto/FET/VCA/Zener compressors (`tubulum`, `varimu`, pin `91175e9f`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/tubulum-tubulum.yaml` | `type: tubulum` | `tubulum` | Blue Man Group style tuned PVC acoustic pipe-organ struck with paddles | `chirpers14-t4` v2 |
| `patches/tubulum-boomwhacker.yaml` | `type: tubulum` | `boomwhacker` | Hollow buoyant color-coded plastic percussion tube with crisp impact pop | `chirpers14-t4` v2 |
| `patches/tubulum-bottle.yaml` | `type: tubulum` | `bottle` | Blown glass bottle Helmholtz resonator with airy lip chiff (trimmed -8 dB) | `chirpers14-t4` v2 |
| `patches/tubulum-whirly.yaml` | `type: tubulum` | `whirly` | Corrugated spinning harmonic whirl-tube jumping cleanly across overtones | `chirpers14-t4` v2 |
| `patches/tubulum-slaptube.yaml` | `type: tubulum` | `slaptube` | Deep rubber-flipper bass slap-tube with chest-thumping PVC sub transient | `chirpers14-t4` v2 |
| `patches/varimu-fairchild.yaml` | `type: analog` + `varimu` | `obxa` + `fairchild` | 1959 Fairchild 670 remote-cutoff vari-mu tube leveling on OB-Xa polysynth | `chirpers14-t4` v2 |
| `patches/varimu-la2a.yaml` | `type: upright` + `varimu` | `upright` + `la2a` | 1965 Teletronix LA-2A T4B dual-stage opto leveling on acoustic upright bass | `chirpers14-t4` v2 |
| `patches/varimu-fet76.yaml` | `type: subharm` + `varimu` | `subacid` + `fet76` | 1968 UREI 1176 All-Buttons-In ultra-fast FET transient smash on subharm lead | `chirpers14-t4` v2 |
| `patches/varimu-dbx160.yaml` | `type: edrum` + `varimu` | `syndrum` + `dbx160` | 1976 dbx 160VU OverEasy feed-forward VCA punch on electronic synth-drums | `chirpers14-t4` v2 |
| `patches/varimu-zener.yaml` | `type: fmchip` + `varimu` | `ym2151` + `zener` | 1968 EMI TG12413 Abbey Road Zener-diode crunch limiter on FM arcade keys | `chirpers14-t4` v2 |

## Classic discrete analog monosynths & large-format recording consoles (`monosynth`, `console`, pin `483dc3fa`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/monosynth-minimoog.yaml` | `type: monosynth` + `console` | `minimoog` + `neve` | 1970 Minimoog Model D 3-VCO + feedback overload through Neve 1073 iron | `chirpers14-t4` v3 |
| `patches/monosynth-odyssey.yaml` | `type: monosynth` | `odyssey` | 1972 ARP Odyssey / 2600 dual-VCO hard-oscillator sync screaming lead | `chirpers14-t4` v3 |
| `patches/monosynth-vcs3.yaml` | `type: monosynth` | `vcs3` | 1971 EMS VCS3 / Synthi AKS 18 dB diode ladder + pin-matrix ring-mod grit | `chirpers14-t4` v3 |
| `patches/monosynth-taurus.yaml` | `type: monosynth` + `console` | `taurus` + `pultec` | 1975 Moog Taurus I seismic beat-phased bass pedals through Pultec EQP-1A | `chirpers14-t4` v3 |
| `patches/monosynth-proone.yaml` | `type: monosynth` + `console` | `proone` + `api` | 1981 Sequential Pro-One CEM3340 audio-rate filter-FM snarl through API 550A | `chirpers14-t4` v3 |
| `patches/console-neve.yaml` | `type: analog` + `console` | `prophet5` + `neve` | 1970 Neve 1073 Class-A Marinair iron-transformer warmth on Prophet-5 pad | `chirpers14-t4` v3 |
| `patches/console-pultec.yaml` | `type: upright` + `console` | `upright` + `pultec` | 1951 Pultec EQP-1A low-end trick (60 Hz boost / 190 Hz dip) on upright bass | `chirpers14-t4` v3 |
| `patches/console-ssl.yaml` | `type: edrum` + `console` | `syndrum` + `ssl` | 1980 SSL 4000E punchy 62 Hz HPF & VCA bus bite on electronic drums | `chirpers14-t4` v3 |
| `patches/console-api.yaml` | `type: struck` + `console` | `clavinet` + `api` | 1969 API 2520/550A proportional-Q forward-midrange punch on clavinet stabs | `chirpers14-t4` v3 |
| `patches/console-emi.yaml` | `type: flute` + `console` | `concert` + `emi` | 1968 EMI TG12345 Abbey Road germanium console sheen on concert flute | `chirpers14-t4` v3 |

## East/Southeast Asian bamboo mouthorgans, classic analog phasers & silk-string lutes (`mouthorgan`, `phasebank`, `silkstring`, pin `da42ab9a`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/mouthorgan-sho.yaml` | `type: mouthorgan` | `sho` | Japanese Gagaku 17-pipe bamboo Sho celestial aitake cluster organ | `chirpers14-t4` v4 |
| `patches/mouthorgan-lusheng.yaml` | `type: mouthorgan` | `lusheng` | Chinese Miao/Dong polyphonic bamboo Lusheng brassy reed-organ | `chirpers14-t4` v4 |
| `patches/mouthorgan-khene.yaml` | `type: mouthorgan` | `khene` | Lao & Isan Mor Lam 16-pipe bamboo Khene rhythmic drone organ | `chirpers14-t4` v4 |
| `patches/mouthorgan-bawu.yaml` | `type: mouthorgan` | `bawu` | Yunnan side-blown bamboo Bawu warm clarinet-like free-reed flute | `chirpers14-t4` v4 |
| `patches/mouthorgan-hulusi.yaml` | `type: mouthorgan` | `hulusi` | Dai calabash-gourd Hulusi silk flute with coupled bamboo drones | `chirpers14-t4` v4 |
| `patches/phasebank-biphase.yaml` | `type: analog` + `phasebank` | `obxa` + `biphase` | 1974 Mu-Tron Bi-Phase dual 6-stage optical phaser on OB-Xa pad | `chirpers14-t4` v4 |
| `patches/phasebank-smallstone.yaml` | `type: struck` + `phasebank` | `clavinet` + `smallstone` | 1974 EHX Small Stone Color-switch OTA phaser on funk clavinet | `chirpers14-t4` v4 |
| `patches/phasebank-phase90.yaml` | `type: analog` + `phasebank` | `juno` + `phase90` | 1974 MXR Phase 90 Script-logo 4-stage warm JFET phaser on Juno | `chirpers14-t4` v4 |
| `patches/phasebank-compacta.yaml` | `type: analog` + `phasebank` | `prophet5` + `compacta` | 1976 Schulte Compact Phasing A 8-stage Krautrock phaser on Prophet-5 | `chirpers14-t4` v4 |
| `patches/phasebank-jetphase.yaml` | `type: monosynth` + `phasebank` | `minimoog` + `jetphase` | 1975 Roland AP-7 Jet Phaser fuzz+phase on Minimoog bass lead | `chirpers14-t4` v4 |
| `patches/silkstring-danbau.yaml` | `type: silkstring` | `danbau` | Vietnamese Dan Bau gourd monochord with continuous rod pitch glide | `chirpers14-t4` v4 |
| `patches/silkstring-guqin.yaml` | `type: silkstring` | `guqin` | Chinese 7-string silk Guqin hollow scholar's zither with fanyin chime | `chirpers14-t4` v4 |
| `patches/silkstring-gayageum.yaml` | `type: silkstring` | `gayageum` | Korean 12-string paulownia Gayageum with wide nonghyeon vibrato | `chirpers14-t4` v4 |
| `patches/silkstring-sarod.yaml` | `type: silkstring` | `sarod` | North Indian fretless goat-skin Sarod with sympathetic taraf shimmer | `chirpers14-t4` v4 |
| `patches/silkstring-qanun.yaml` | `type: silkstring` | `qanun` | Arabic & Turkish triple-course Qanun lap zither with fish-skin bridge | `chirpers14-t4` v4 |

## 1957-1982 studio plate reverbs (`plate`, pin `6aec0618`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/plate-emt140.yaml` | `type: flute` + `plate` | `concert` + `emt140` | 1957 EMT 140 2m tensioned steel plate + V54 tube preamp on concert flute | `chirpers14-t4` v5 |
| `patches/plate-emt240.yaml` | `type: silkstring` + `plate` | `guqin` + `emt240` | 1975 EMT 240 24-karat gold-foil mini-plate on silk Guqin zither | `chirpers14-t4` v5 |
| `patches/plate-ecoplate.yaml` | `type: edrum` + `plate` | `syndrum` + `ecoplate` | 1968 Ecoplate II stainless-steel splash plate on electronic drums | `chirpers14-t4` v5 |
| `patches/plate-lex224.yaml` | `type: analog` + `plate` | `obxa` + `lex224` | 1978 Lexicon 224X modulated Concert Plate on OB-Xa analog pad | `chirpers14-t4` v5 |
| `patches/plate-quantec.yaml` | `type: upright` + `plate` | `upright` + `quantec` | 1982 Quantec QRS transparent architectural room-plate on upright bass | `chirpers14-t4` v5 |

## Physical modal resonators & vintage audio codecs (`rings` & `codec`, pin `d2d16587`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/rings-modal.yaml` | `type: rings` | `modal` | 12-mode struck wood/metal marimba-harp physical resonator | `chirpers14-t2` v14 |
| `patches/rings-symp.yaml` | `type: rings` | `symp` | 8-string sympathetic drone harp tuned in fourths and fifths | `chirpers14-t2` v14 |
| `patches/rings-inharm.yaml` | `type: rings` | `inharm` | Metallic bell-bar inharmonic string resonator with dispersive overtones | `chirpers14-t2` v14 |
| `patches/rings-fmvoice.yaml` | `type: rings` | `fmvoice` | Dual-operator modal FM vocal-bell resonator with woody tail | `chirpers14-t2` v14 |
| `patches/rings-bowed.yaml` | `type: rings` | `bowed` | Continuous bowed-glass modal resonator with liquid friction sustain | `chirpers14-t2` v14 |
| `patches/codec-ulaw.yaml` | `type: struck` + `codec` | `clavinet` + `ulaw` | 1972 G.711 mu-law 8-bit telephony compander on struck clavinet | `chirpers14-t2` v14 |
| `patches/codec-adpcm.yaml` | `type: analog` + `codec` | `obxa` + `adpcm` | 1986 IMA-ADPCM 4-bit slope-overload game-sampler crunch on OB-Xa pad | `chirpers14-t2` v14 |
| `patches/codec-gsm.yaml` | `type: flute` + `codec` | `concert` + `gsm` | 1991 GSM 06.10 13 kbps mobile-phone vocal codec on concert flute | `chirpers14-t2` v14 |
| `patches/codec-cvsd.yaml` | `type: edrum` + `codec` | `syndrum` + `cvsd` | 1970s 1-bit CVSD arcade-speech delta-modulation codec on syndrum | `chirpers14-t2` v14 |
| `patches/codec-subband.yaml` | `type: upright` + `codec` | `upright` + `subband` | 1993 MPEG-1 Layer-1/2 6-band subband stereo cloud on upright bass | `chirpers14-t2` v14 |

## No-input feedback, console wavechips, mastering M/S & dynamic EQ (`noinput`, `wavechip`, `midsider`, `dyneq`, pin `e298d581`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/noinput-mixer.yaml` | `type: noinput` | `mixer` | No-input Mackie 1202 aux-return feedback mixer | `chirpers14-t4` v6 |
| `patches/noinput-guitarfb.yaml` | `type: noinput` | `guitarfb` | Infinite magnetic e-bow / amp acoustic-coupling sustain bloom | `chirpers14-t4` v6 |
| `patches/noinput-tapefeed.yaml` | `type: noinput` | `tapefeed` | Self-oscillating Nagra/RE-201 tape-head feedback organ | `chirpers14-t4` v6 |
| `patches/noinput-matrix.yaml` | `type: noinput` | `matrix` | Cross-coupled 4x4 EMS/Serge matrix feedback network | `chirpers14-t4` v6 |
| `patches/noinput-springfb.yaml` | `type: noinput` | `springfb` | Acoustic spring-tank self-oscillating metallic feedback siren | `chirpers14-t4` v6 |
| `patches/wavechip-paula.yaml` | `type: wavechip` | `paula` | 1985 Amiga Paula 8-bit tracker voice with 50 Hz chord arp & LED LP | `chirpers14-t4` v6 |
| `patches/wavechip-spc700.yaml` | `type: wavechip` | `spc700` | 1990 SNES Sony S-DSP/SPC700 4-point Gaussian BRR choral pad | `chirpers14-t4` v6 |
| `patches/wavechip-huc6280.yaml` | `type: wavechip` | `huc6280` | 1987 PC Engine HuC6280 5-bit 32-sample stereo Wave-RAM lead | `chirpers14-t4` v6 |
| `patches/wavechip-dmg01.yaml` | `type: wavechip` | `dmg01` | 1989 Game Boy DMG-01 4-bit Wave-RAM & handheld sweep pulse arp | `chirpers14-t4` v6 |
| `patches/wavechip-dpcm.yaml` | `type: wavechip` | `dpcm` | 1983 NES Ricoh 2A03 1-bit DPCM bass + 4-bit quantized triangle sub | `chirpers14-t4` v6 |
| `patches/midsider-elliptical.yaml` | `type: upright` + `midsider` | `upright` + `elliptical` | Neumann EE-70 24 dB/oct Side HPF vinyl elliptical mono-maker on upright | `chirpers14-t4` v6 |
| `patches/midsider-mswidth.yaml` | `type: analog` + `midsider` | `obxa` + `mswidth` | Analog Mid/Side continuous stereo width sculptor on OB-Xa pad | `chirpers14-t4` v6 |
| `patches/midsider-sidesat.yaml` | `type: stringmachine` + `midsider` | `solina` + `sidesat` | Class-A iron-transformer Side-only harmonic saturator on Solina | `chirpers14-t4` v6 |
| `patches/midsider-decorr.yaml` | `type: flute` + `midsider` | `concert` + `decorr` | 6-stage phase-orthogonal allpass mono-to-stereo spreader on flute | `chirpers14-t4` v6 |
| `patches/midsider-focus.yaml` | `type: struck` + `midsider` | `clavinet` + `focus` | Dynamic Mid-envelope Side-ducking center-focus enhancer on clavinet | `chirpers14-t4` v6 |
| `patches/dyneq-bss901.yaml` | `type: analog` + `dyneq` | `prophet5` + `bss901` | 1988 BSS DPR-901 4-band split-frequency dynamic EQ on Prophet-5 | `chirpers14-t4` v6 |
| `patches/dyneq-deess.yaml` | `type: lasynth` + `dyneq` | `jdglass` + `deess` | 1978 dbx 902 split-band sibilance de-esser on JD-800 glass lead | `chirpers14-t4` v6 |
| `patches/dyneq-soothe.yaml` | `type: rings` + `dyneq` | `inharm` + `soothe` | 5-band narrow dynamic harsh-resonance suppressor on metallic rings | `chirpers14-t4` v6 |
| `patches/dyneq-pultecdyn.yaml` | `type: edrum` + `dyneq` | `syndrum` + `pultecdyn` | Dynamic 260 Hz mud ducker + tight sub-punch sculptor on syndrum | `chirpers14-t4` v6 |
| `patches/dyneq-tiltdyn.yaml` | `type: silkstring` + `dyneq` | `guqin` + `tiltdyn` | Broadcast dynamic spectral-tilt EQ auto-balancing Guqin silk zither | `chirpers14-t4` v6 |

## 8-bit chiptune sound chips & real-time varispeed timewarp FX (`sid`, `timewarp`, pin `483dc3fa`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/sid-6581.yaml` | `type: sid` + `console` | `sid6581` + `neve` | 1982 MOS 6581 Commodore 64 SID nonlinear FET 12 dB SVF lead through Neve 1073 | `chirpers14-t3` v3 |
| `patches/sid-8580.yaml` | `type: sid` + `console` | `sid8580` + `ssl` | 1986 MOS 8580 Commodore 64C SID PAL 50 Hz rapid min7 chord arpeggiator | `chirpers14-t3` v3 |
| `patches/sid-pokey.yaml` | `type: sid` + `console` | `pokey` + `api` | 1979 Atari 400/800 POKEY 17-bit LFSR poly-counter distorted square bass | `chirpers14-t3` v3 |
| `patches/sid-vrc6.yaml` | `type: sid` + `console` | `vrc6` + `emi` | 1990 Konami VRC6 Famicom 8-level staircase saw + 8-duty pulse lead | `chirpers14-t3` v3 |
| `patches/sid-ay8910.yaml` | `type: sid` + `console` | `ay8910` + `api` | 1978 GI AY-3-8910 / Atari ST YM2149F hardware-envelope-rate buzzer | `chirpers14-t3` v3 |
| `patches/timewarp-halftime.yaml` | `type: osc` + `timewarp` | `halftime` | Cableguys HalfTime / Gross Beat 0.5x (-12 st) octave-down half-time synth | `chirpers14-t3` v3 |
| `patches/timewarp-reverse.yaml` | `type: osc` + `timewarp` | `reverse` | Chase Bliss Mood / Eventide -1.0x real-time backwards envelope-inverting pad | `chirpers14-t3` v3 |
| `patches/timewarp-double.yaml` | `type: osc` + `timewarp` | `double` | Real-time 2.0x (+12 st) octave-up varispeed double-time shimmer pad | `chirpers14-t3` v3 |
| `patches/timewarp-slip.yaml` | `type: osc` + `timewarp` | `slip` | OP-1 / Chase Bliss Blooper smooth sinusoidal forward/reverse varispeed pendulum | `chirpers14-t3` v3 |
| `patches/timewarp-melt.yaml` | `type: osc` + `timewarp` | `melt` | William Basinski Disintegration Loops stereo tape micro-loop with wow & oxide decay | `chirpers14-t3` v3 |

## Human vocal percussion & physical acoustic horn chambers (`beatbox`, `horn`, pin `da42ab9a`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/beatbox-bkick.yaml` | `type: beatbox` + `phasebank` | `bkick` + `phase90` | Bilabial plosive human B-kick with SM58 close-mic proximity punch | `chirpers14-t3` v4 |
| `patches/beatbox-ksnare.yaml` | `type: beatbox` + `horn` | `ksnare` + `megaphone` | Velar ejective K-rimshot + turbulent labiodental pf-snare vocal percussion | `chirpers14-t3` v4 |
| `patches/beatbox-tshat.yaml` | `type: beatbox` | `tshat` | Alveolar tongue-tip t-click + live-chokeable sibilant ts/tsh vocal hi-hat | `chirpers14-t3` v4 |
| `patches/beatbox-liproll.yaml` | `type: beatbox` + `phasebank` | `liproll` + `jetphase` | Sub-octave side-mouth bilabial lip-reed wobble through sweepable oral cavity | `chirpers14-t3` v4 |
| `patches/beatbox-throatbass.yaml` | `type: beatbox` + `horn` | `throatbass` + `telephone` | Ventricular false-vocal-fold f0/2 subharmonic vowel growl through handset | `chirpers14-t3` v4 |
| `patches/horn-gramophone.yaml` | `type: osc` + `horn` | `gramophone` | 1925 Victor Orthophonic exponential brass horn & mica diaphragm re-amping | `chirpers14-t3` v4 |
| `patches/horn-megaphone.yaml` | `type: osc` + `horn` | `megaphone` | 1960s bullhorn reflex-horn compression driver with concrete street slapback | `chirpers14-t3` v4 |
| `patches/horn-telephone.yaml` | `type: osc` + `horn` | `telephone` | 1955 Western Electric 500-series carbon-button handset bandpass synth | `chirpers14-t3` v4 |
| `patches/horn-piano.yaml` | `type: osc` + `horn` + `phasebank` | `piano` + `biphase` | Open-lid Steinway spruce soundboard & 6 sympathetic cast-iron harp resonators | `chirpers14-t3` v4 |
| `patches/horn-underwater.yaml` | `type: osc` + `horn` + `phasebank` | `underwater` + `compacta` | Submarine hydrophone deep-water absorption & ceramic pool-wall pressure dome | `chirpers14-t3` v4 |

## 1987-1991 LA digital workstations & 3D Doppler spatial motion (`lasynth`, `doppler`, pin `6aec0618`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/lasynth-fantasia.yaml` | `type: lasynth` + `plate` | `fantasia` + `lex224` | 1987 Roland D-50 Fantasia crystal bell-chiff + warm LA saw pad through Lexicon 224X | `chirpers14-t3` v5 |
| `patches/lasynth-staccato.yaml` | `type: lasynth` + `plate` | `staccato` + `emt240` | 1987 Roland D-50 Staccato Heaven pizzicato chime + airy fifth choir through EMT 240 | `chirpers14-t3` v5 |
| `patches/lasynth-transwave.yaml` | `type: lasynth` + `plate` | `transwave` + `quantec` | 1989 Ensoniq VFX / SD-1 16-frame harmonic-spectrum Transwave scanner through Quantec | `chirpers14-t3` v5 |
| `patches/lasynth-waveseq.yaml` | `type: lasynth` + `plate` | `waveseq` + `ecoplate` | 1990 Korg Wavestation 4-step crossfaded harmonic wave-sequencer through Ecoplate II | `chirpers14-t3` v5 |
| `patches/lasynth-jdglass.yaml` | `type: lasynth` + `plate` | `jdglass` + `emt140` | 1991 Roland JD-800 4-partial crystal-glass shimmer & attack ping through EMT 140 | `chirpers14-t3` v5 |
| `patches/doppler-flyby.yaml` | `type: osc` + `doppler` | `flyby` | 3D roadside pass-by Doppler pitch-plunge & atmospheric air-absorption lead | `chirpers14-t3` v5 |
| `patches/doppler-orbit.yaml` | `type: osc` + `doppler` + `plate` | `orbit` + `emt240` | Elliptical planetary/carousel Doppler whirl with figure-8 depth modulation | `chirpers14-t3` v5 |
| `patches/doppler-pendulum.yaml` | `type: osc` + `doppler` + `plate` | `pendulum` + `lex224` | Swinging cathedral bell/censer Doppler arc through Lexicon 224X plate | `chirpers14-t3` v5 |
| `patches/doppler-spiral.yaml` | `type: osc` + `doppler` + `plate` | `spiral` + `quantec` | Accelerating logarithmic Doppler vortex diving from distant fog through Quantec | `chirpers14-t3` v5 |
| `patches/doppler-bounce.yaml` | `type: osc` + `doppler` + `plate` | `bounce` + `ecoplate` | 3D ballistic ricochet Doppler trajectory with stereo distance hops through Ecoplate II | `chirpers14-t3` v5 |

### t3 v6 (z90 pin `d2d16587`)
- Added 10 `libguard`-clean additive library patches in `chirper-zero` namespaces:
  - `stringmachine-solina`, `stringmachine-polymoog`, `stringmachine-vp330`, `stringmachine-rhapsody`, `stringmachine-logan`;
  - `zplane-neuro`, `zplane-vowel`, `zplane-phaser`, `zplane-metal`, `zplane-acid`.
- Paired with inline `rings` (`modal`/`symp`/`inharm`/`fmvoice`/`bowed`) and `codec` (`adpcm`/`ulaw`/`cvsd`/`gsm`/`subband`).

### t3 v7 (z91 pin `e298d581`)
- Added 15 `libguard`-clean additive library patches in `chirper-zero` namespaces:
  - `nonlin-rmx16`, `nonlin-reverse`, `nonlin-bloom`, `nonlin-gated`, `nonlin-blackhole`;
  - `scrap-oilbarrel`, `scrap-anvil`, `scrap-springcoil`, `scrap-rail`, `scrap-shard`;
  - `weather-rain`, `weather-wind`, `weather-storm`, `weather-surf`, `weather-glacier`.
- Paired with inline `wavechip` (x5), `noinput` (x5), `midsider` (x5), and `dyneq` (x5).

### t3 v8 (z92 pin `9a8e2c0d`)
- Added 10 `libguard`-clean additive library patches in `chirper-zero` namespaces:
  - `resynth-k5000`, `resynth-fs1r`, `resynth-acxel`, `resynth-synclavier`, `resynth-neuron`;
  - `soundboard-violin`, `soundboard-dreadnought`, `soundboard-grand`, `soundboard-cello`, `soundboard-calabash`.
- Paired with inline `rompler` (x5), `pioneer` (x5), and `monitor` (x5).

## 1988-1991 hardware ROMplers, 1897-1958 vacuum-tube pioneers & studio monitor translation (`rompler`, `pioneer`, `monitor`, pin `9a8e2c0d`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/rompler-m1organ.yaml` | `type: rompler` | `m1organ` | Korg M1 Organ 2 percussive click-attack 1+3 harmonic bass and chords | `chirpers14-t2` v15 |
| `patches/rompler-m1piano.yaml` | `type: rompler` | `m1piano` | Korg M1 Piano 16' bright metallic house piano stab | `chirpers14-t2` v15 |
| `patches/rompler-orchhit.yaml` | `type: rompler` | `orchhit` | Stacked brass-string-timpani orchestra hit stab | `chirpers14-t2` v15 |
| `patches/rompler-universe.yaml` | `type: rompler` | `universe` | Panpipe chiff into stereo vocal-formant pad | `chirpers14-t2` v15 |
| `patches/rompler-slaprom.yaml` | `type: rompler` | `slaprom` | Snappy thumb-pop metallic slap bass | `chirpers14-t2` v15 |
| `patches/pioneer-novachord.yaml` | `type: pioneer` | `novachord` | Hammond Novachord divide-down polyphonic tube synth with 3 resonators | `chirpers14-t2` v15 |
| `patches/pioneer-clavioline.yaml` | `type: pioneer` | `clavioline` | Clavioline asymmetric triode nasal tube lead | `chirpers14-t2` v15 |
| `patches/pioneer-ondioline.yaml` | `type: pioneer` | `ondioline` | Ondioline vacuum-tube synth with hollow formants | `chirpers14-t2` v15 |
| `patches/pioneer-telharmonium.yaml` | `type: pioneer` | `telharmonium` | Cahill Telharmonium additive dynamo synth | `chirpers14-t2` v15 |
| `patches/pioneer-photoans.yaml` | `type: pioneer` | `photoans` | Murzin photo-optical ANS microtonal spectral synth | `chirpers14-t2` v15 |
| `patches/monitor-ns10.yaml` | `type: analog` + `monitor` | `obxa` + `ns10` | Nearfield studio monitor translation on OB-Xa chords | `chirpers14-t2` v15 |
| `patches/monitor-auratone.yaml` | `type: struck` + `monitor` | `clavinet` + `auratone` | Single-driver mono mix-check cube translation on clavinet | `chirpers14-t2` v15 |
| `patches/monitor-boombox.yaml` | `type: edrum` + `monitor` | `syndrum` + `boombox` | Portable twin-driver boombox translation on syndrum groove | `chirpers14-t2` v15 |
| `patches/monitor-carstereo.yaml` | `type: upright` + `monitor` | `upright` + `carstereo` | Sedan cabin and trunk sub translation on upright bass | `chirpers14-t2` v15 |
| `patches/monitor-clubpa.yaml` | `type: analog` + `monitor` | `prophet5` + `clubpa` | Concert line-array PA translation on Prophet-5 brass | `chirpers14-t2` v15 |

## Eurorack 3-knob macro-oscillators & mastering maximizers (`macroosc`, `maximizer`, pin `ac7b62b6`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/macroosc-waveterrain.yaml` | `type: macroosc` | `waveterrain` | Plaits/Braids dual-axis ratio wavefolded harmonic macro oscillator | `chirpers14-t4` v7 |
| `patches/macroosc-chordbank.yaml` | `type: macroosc` | `chordbank` | Single-note 4-oscillator polyphonic morphing chord-table oscillator with subtle LPG | `chirpers14-t4` v7 |
| `patches/macroosc-windowsync.yaml` | `type: macroosc` | `windowsync` | Raised-cosine windowed hard-sync formant oscillator lead | `chirpers14-t4` v7 |
| `patches/macroosc-swarmdetune.yaml` | `type: macroosc` | `swarmdetune` | 7-voice stereo pitch-dispersed oscillator swarm with PM swirl | `chirpers14-t4` v7 |
| `patches/macroosc-twopfm.yaml` | `type: macroosc` | `twopfm` | Through-zero 2-operator linear FM pluck macro with vactrol LPG | `chirpers14-t4` v7 |
| `patches/maximizer-inflate.yaml` | `type: analog` + `maximizer` | `prophet5` + `inflate` | Waveshaping loudness maximizer on Prophet-5 brass chords | `chirpers14-t4` v7 |
| `patches/maximizer-ultramax.yaml` | `type: rompler` + `maximizer` | `m1piano` + `ultramax` | Lookahead brickwall maximizer on M1 piano stabs | `chirpers14-t4` v7 |
| `patches/maximizer-burlclip.yaml` | `type: rompler` + `maximizer` | `slaprom` + `burlclip` | Transformer soft-clipper on slap bass | `chirpers14-t4` v7 |
| `patches/maximizer-mbpeak.yaml` | `type: edrum` + `maximizer` | `syndrum` + `mbpeak` | 3-band independent peak controller on syndrum groove | `chirpers14-t4` v7 |
| `patches/maximizer-tapeceil.yaml` | `type: pioneer` + `maximizer` | `novachord` + `tapeceil` | Mastering tape ceiling and HF compression on Novachord pad | `chirpers14-t4` v7 |

### t3 v9 (z93 pin `ac7b62b6`)
- Added 10 `libguard`-clean additive library patches in `chirper-zero` namespaces:
  - `optical-optigan`, `optical-orchestron`, `optical-chamberlin`, `optical-birotron`, `optical-phonogene`;
  - `archive-wire`, `archive-microcassette`, `archive-vhs`, `archive-acetate`, `archive-optifilm`.
- Paired with inline `macroosc` (x5) and `maximizer` (x5).

### t1 v16 (z94 pin `2ec5ecf7`)
- Added 5 `libguard`-clean additive library patches in `chirper-zero` namespace `vcf-*`:
  - `vcf-moog24`, `vcf-korg35`, `vcf-sem`, `vcf-polivoks`, `vcf-steiner`.
- Paired with inline `dwsynth` (x5), `psycho` (x5), and fixed `multitap kind=reverse` at `feedback=0.56`.

## Hybrid wavetable polysynths & psychoacoustic processors (`dwsynth`, `psycho`, pin `2ec5ecf7`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/dwsynth-dw8000.yaml` | `type: dwsynth` | `dw8000` | 1985 Korg DW-8000 DWGS hybrid polysynth with analog filter & stereo delay | `chirpers14-t2` v16 |
| `patches/dwsynth-esq1.yaml` | `type: dwsynth` | `esq1` | 1986 Ensoniq ESQ-1 8-bit 3-oscillator hybrid synth through CEM3379 ladder | `chirpers14-t2` v16 |
| `patches/dwsynth-k3.yaml` | `type: dwsynth` | `k3` | 1986 Kawai K3 additive wavetable voice through SSM2044 lowpass | `chirpers14-t2` v16 |
| `patches/dwsynth-microwave.yaml` | `type: dwsynth` | `microwave` | 1989 Waldorf Microwave Rev A 8-bit PPG wavetable through CEM3389 VCF | `chirpers14-t2` v16 |
| `patches/dwsynth-evolver.yaml` | `type: dwsynth` | `evolver` | 2002 Dave Smith Evolver hybrid wavetable + tuned feedback comb line | `chirpers14-t2` v16 |
| `patches/psycho-maxxbass.yaml` | `type: upright` + `psycho` | `wood` + `maxxbass` | Missing-fundamental psychoacoustic bass enhancer on upright bass | `chirpers14-t2` v16 |
| `patches/psycho-vitalizer.yaml` | `type: analog` + `psycho` | `obxa` + `vitalizer` | Phase-aligned spectral unmasker & stereo expander on OB-Xa chords | `chirpers14-t2` v16 |
| `patches/psycho-haas.yaml` | `type: struck` + `psycho` | `clavinet` + `haas` | Frequency-selective Haas precedence spatializer on clavinet | `chirpers14-t2` v16 |
| `patches/psycho-shepard.yaml` | `type: dwsynth` + `psycho` | `k3` + `shepard` | 4-octave Shepard-Risset pitch spiral processor on Kawai K3 wash | `chirpers14-t2` v16 |
| `patches/psycho-subpunch.yaml` | `type: edrum` + `psycho` | `syndrum` + `subpunch` | Transient chest-thump sub-harmonic enhancer on syndrum groove | `chirpers14-t2` v16 |

## Vintage electric keyboards & acoustic echo chambers (`electra`, `chamber`, pin `eaede739`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/electra-rmi.yaml` | `type: electra` + `chamber` | `rmi` + `capitol` | 1974 RMI 368x Electra-Piano & Harpsichord divide-down organ-piano | `chirpers14-t4` v8 |
| `patches/electra-rhodesbass.yaml` | `type: electra` | `rhodesbass` | 1966 Fender Rhodes Piano Bass 32-key warm asymmetric tine bass | `chirpers14-t4` v8 |
| `patches/electra-hohnert.yaml` | `type: electra` + `chamber` | `hohnert` + `goldstar` | 1967 Hohner Electra-Piano T warm struck reed with tremolo | `chirpers14-t4` v8 |
| `patches/electra-claviset.yaml` | `type: electra` | `claviset` | 1969 Weltmeister Claviset reed electric piano with nasal pickup bite | `chirpers14-t4` v8 |
| `patches/electra-cp30.yaml` | `type: electra` + `chamber` | `cp30` + `lex480` | 1976 Yamaha CP-30 dual-channel electronic piano with stereo detune | `chirpers14-t4` v8 |
| `patches/chamber-capitol.yaml` | `type: piano` + `chamber` | `grand` + `capitol` | 1956 Capitol Studios underground concrete echo chamber on grand piano | `chirpers14-t4` v8 |
| `patches/chamber-goldstar.yaml` | `type: bar` + `chamber` | `vibraphone` + `goldstar` | 1962 Gold Star Studios plaster echo chamber on vibraphone | `chirpers14-t4` v8 |
| `patches/chamber-lex480.yaml` | `type: choir` + `chamber` | `cathedral` + `lex480` | 1986 Lexicon 480L Random Hall with spin modulation on choir pad | `chirpers14-t4` v8 |
| `patches/chamber-emt250.yaml` | `type: guitar` + `chamber` | `nylon` + `emt250` | 1976 EMT 250 electronic digital reverb on nylon guitar | `chirpers14-t4` v8 |
| `patches/chamber-musikverein.yaml` | `type: strings` + `chamber` | `symphony` + `musikverein` | 1870 Vienna Musikverein Golden Hall acoustics on strings | `chirpers14-t4` v8 |

## EPROM drum machines, West-Coast LPGs & auto-swell FX (`eprom`, `lpg`, `swell`, pin `0c39a87b`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/eprom-linndrum.yaml` | `type: eprom` | `linndrum` | 1982 Roger Linn LinnDrum LM-2 8-bit mu-law variable-clock punchy drum | `chirpers14-t2` v17 |
| `patches/eprom-dmx.yaml` | `type: eprom` | `dmx` | 1981 Oberheim DMX booming 8-bit mu-law through Curtis CEM3320 lowpass | `chirpers14-t2` v17 |
| `patches/eprom-sp12.yaml` | `type: eprom` | `sp12` | 1985 E-mu SP-12 12-bit variable-pitch crunchy drum through SSM2044 VCF | `chirpers14-t2` v17 |
| `patches/eprom-tr707.yaml` | `type: eprom` | `tr707` | 1985 Roland TR-707 crisp bright Chicago-house PCM punch + tight room | `chirpers14-t2` v17 |
| `patches/eprom-drumtraks.yaml` | `type: eprom` | `drumtraks` | 1984 Sequential Drumtraks 8-bit mu-law through CEM3328 4-pole lowpass | `chirpers14-t2` v17 |
| `patches/lpg-buchla292.yaml` | `type: osc` + `lpg` | `saw` + `buchla292` | 1973 Don Buchla 292e CdS vactrol low-pass gate on harmonic saw pluck | `chirpers14-t2` v17 |
| `patches/lpg-optomix.yaml` | `type: osc` + `lpg` | `saw` + `optomix` | 2011 Make Noise Optomix dual-vactrol damp/strike gate on synth bass | `chirpers14-t2` v17 |
| `patches/lpg-qpas.yaml` | `type: osc` + `lpg` | `saw` + `qpas` | 2019 Make Noise QPAS quad-peak stereo radiating filter on chord pad | `chirpers14-t2` v17 |
| `patches/lpg-sergeres.yaml` | `type: osc` + `lpg` | `saw` + `sergeres` | 1975 Serge variable-Q pingable dual-mode resonant VCF on percussive lead | `chirpers14-t2` v17 |
| `patches/lpg-vactrolcomb.yaml` | `type: osc` + `lpg` | `saw` + `vactrolcomb` | Stereo vactrol-damped resonant comb gate excited by saw attacks | `chirpers14-t2` v17 |
| `patches/swell-slowgear.yaml` | `type: guitar` + `swell` | `electric` + `slowgear` | 1979 Boss SG-1 Slow Gear automatic volume-pedal swell on electric guitar | `chirpers14-t2` v17 |
| `patches/swell-violinswell.yaml` | `type: guitar` + `swell` | `nylon` + `violinswell` | Attack-erasing bowed violin swell with singing formant on nylon guitar | `chirpers14-t2` v17 |
| `patches/swell-crystallo.yaml` | `type: bar` + `swell` | `vibraphone` + `crystallo` | Reverse-envelope octave-up crystalline micro-grain swell on vibraphone | `chirpers14-t2` v17 |
| `patches/swell-tapebloom.yaml` | `type: analog` + `swell` | `juno` + `tapebloom` | Reverse-envelope magnetic tape swell opening warm lowpass on Juno pad | `chirpers14-t2` v17 |
| `patches/swell-duckbloom.yaml` | `type: piano` + `swell` | `felt` + `duckbloom` | Post-rock envelope-ducked stereo halo blooming between felt piano phrases | `chirpers14-t2` v17 |

## Ensemble horn sections & animated multi-band step-filters (`bigband`, `murf`, pin `71d40cc7`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/bigband-stax.yaml` | `type: bigband` | `stax` | Memphis Stax / Tower of Power 5-piece soul-funk horn section | `chirpers14-t4` v9 |
| `patches/bigband-saxsoli.yaml` | `type: bigband` | `saxsoli` | 1940s swing big-band 5-piece jazz sax soli choir | `chirpers14-t4` v9 |
| `patches/bigband-fanfare.yaml` | `type: bigband` | `fanfare` | Paired golden open-bell Latin/Mariachi twin-trumpet fanfare | `chirpers14-t4` v9 |
| `patches/bigband-filmbrass.yaml` | `type: bigband` | `filmbrass` | Hollywood symphonic low-brass choir with sub-octave tuba | `chirpers14-t4` v9 |
| `patches/bigband-balkan.yaml` | `type: bigband` | `balkan` | Eastern European / Balkan brass & clarinet fanfare band | `chirpers14-t4` v9 |
| `patches/murf-moog105.yaml` | `type: osc` + `murf` | `saw` + `moog105` | 2004 Moog MF-105M MuRF 8-band animated resonant filter array on saw pad | `chirpers14-t4` v9 |
| `patches/murf-seekwah.yaml` | `type: struck` + `murf` | `clavinet` + `seekwah` | 1998 Z.Vex Seek-Wah 8-step resonant inductor wah sequencer on clavinet | `chirpers14-t4` v9 |
| `patches/murf-obiwah.yaml` | `type: analog` + `murf` | `prophet5` + `obiwah` | 1975 Oberheim VCF rhythmic sample-and-hold filter on analog bass | `chirpers14-t4` v9 |
| `patches/murf-adrenalinn.yaml` | `type: guitar` + `murf` | `electric` + `adrenalinn` | 2002 Roger Linn AdrenaLinn beat-stepped resonant arpeggio filter on guitar | `chirpers14-t4` v9 |
| `patches/murf-slicer.yaml` | `type: analog` + `murf` | `juno` + `slicer` | 2008 Boss SL-20 dual-band stereo harmonic filter slicer on Juno pad | `chirpers14-t4` v9 |

## Orchestral woodwind ensembles & expression-pedal whammy FX (`orchwinds`, `whammy`, pin `9701899b`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/orchwinds-flutes.yaml` | `type: orchwinds` | `flutes` | Orchestral concert & alto silver flute choir with impressionist breath shimmer | `chirpers14-t6` v2 |
| `patches/orchwinds-clarinets.yaml` | `type: orchwinds` | `clarinets` | 4-voice chalumeau/clarion/bass clarinet quartet with hollow odd-harmonic velvet | `chirpers14-t6` v2 |
| `patches/orchwinds-doublereed.yaml` | `type: orchwinds` | `doublereed` | Orchestral oboe, English horn & bassoon choir with pastoral nasal formants | `chirpers14-t6` v2 |
| `patches/orchwinds-quintet.yaml` | `type: orchwinds` | `quintet` | Classic 5-piece chamber woodwind quintet (bassoon, clarinet, horn, oboe, flute) | `chirpers14-t6` v2 |
| `patches/orchwinds-blockflute.yaml` | `type: orchwinds` | `blockflute` | Renaissance soprano/alto/tenor/bass wooden blockflute recorder consort | `chirpers14-t6` v2 |
| `patches/whammy-digitech.yaml` | `type: guitar` + `whammy` | `electric` + `digitech` | 1989 DigiTech WH-1 Whammy octave-up treadle glide on electric guitar lead | `chirpers14-t6` v2 |
| `patches/whammy-divebomb.yaml` | `type: analog` + `whammy` | `prophet5` + `divebomb` | Transient-triggered downward whammy-bar dive and elastic snap-back on analog lead | `chirpers14-t6` v2 |
| `patches/whammy-arppitch.yaml` | `type: osc` + `whammy` | `saw` + `arppitch` | Eventide PitchFactor rhythmic stepped stereo pitch arpeggiator on saw pad | `chirpers14-t6` v2 |
| `patches/whammy-glissup.yaml` | `type: guitar` + `whammy` | `nylon` + `glissup` | Transient-triggered shoegaze & pedal-steel upward pitch scoop on nylon guitar | `chirpers14-t6` v2 |
| `patches/whammy-jazzmaster.yaml` | `type: guitar` + `whammy` | `electric` + `jazzmaster` | 1958 Fender Jazzmaster floating tremolo-bar asymmetric glide shimmer on guitar | `chirpers14-t6` v2 |

## African griot harps & vintage studio microphones (`griot`, `mic`, pin `eaede739`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/griot-kora.yaml` | `type: griot` + `chamber` | `kora` + `lex480` | 21-string West African Mande kora calabash bridge-harp with nyamoo buzz | `chirpers14-t3` v10 |
| `patches/griot-ngoni.yaml` | `type: griot` + `chamber` | `ngoni` + `capitol` | Malian kamale ngoni taut goat-skin gourd harp-lute pluck | `chirpers14-t3` v10 |
| `patches/griot-krar.yaml` | `type: griot` + `chamber` | `krar` + `emt250` | Ethiopian 6-string bowl-lyre with bright tizita skin-head resonance | `chirpers14-t3` v10 |
| `patches/griot-valiha.yaml` | `type: griot` + `chamber` | `valiha` + `musikverein` | Malagasy giant-bamboo cylindrical tube-zither with stereo strings | `chirpers14-t3` v10 |
| `patches/griot-nyatiti.yaml` | `type: griot` | `nyatiti` | Kenyan Luo 8-string ceremonial bass-lyre with cowhide thump & gara ring | `chirpers14-t3` v10 |
| `patches/mic-u47.yaml` | `type: epiano` + `mic` | `u47` | Warm electric piano close-miked through 1949 Neumann U47 VF14 tube condenser | `chirpers14-t3` v10 |
| `patches/mic-ribbon44.yaml` | `type: strings` + `mic` | `chamber` + `ribbon44` | Chamber strings captured through 1931 RCA 44-BX figure-8 aluminum ribbon | `chirpers14-t3` v10 |
| `patches/mic-c12.yaml` | `type: harp` + `mic` | `concert` + `c12` | Concert harp captured through 1953 AKG C12 brass-capsule tube condenser | `chirpers14-t3` v10 |
| `patches/mic-sm57.yaml` | `type: struck` + `mic` | `clavinet` + `sm57` | Clavinet chops driven through 1965 Shure SM57 Unidyne III cardioid mic | `chirpers14-t3` v10 |
| `patches/mic-bullet.yaml` | `type: harmonica` + `mic` | `blues` + `bullet` | Blues harmonica projected through 1949 Shure 520 Green Bullet crystal mic | `chirpers14-t3` v10 |

## Fairground automata, vintage germanium fuzz & virtual-acoustic synths (`carousel`, `fuzz`, `vam`, pins `0c39a87b` / `71d40cc7`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/carousel-gavioli.yaml` | `type: carousel` + `chamber` | `gavioli` + `capitol` | 1905 Gavioli & Cie Paris 89-key fairground carousel organ with glockenspiel | `chirpers14-t5` v1 |
| `patches/carousel-draaiorgel.yaml` | `type: carousel` + `chamber` | `draaiorgel` + `goldstar` | 1912 Amsterdam street barrel organ with detuned violin pipes & hand-crank tremolo | `chirpers14-t5` v1 |
| `patches/carousel-ampico.yaml` | `type: carousel` + `chamber` | `ampico` + `musikverein` | 1922 Ampico pneumatic tack-felt player piano with gentle roll-air shimmer | `chirpers14-t5` v1 |
| `patches/carousel-orchestrion.yaml` | `type: carousel` + `chamber` | `orchestrion` + `emt250` | 1910 Hupfeld parlor mechanical orchestrion with saloon piano & mandolin rail | `chirpers14-t5` v1 |
| `patches/carousel-bandorgan.yaml` | `type: carousel` + `chamber` | `bandorgan` + `capitol` | 1924 Wurlitzer 150 brass military fairground band organ with piccolo ranks | `chirpers14-t5` v1 |
| `patches/fuzz-fuzzface.yaml` | `type: osc` + `fuzz` | `fuzzface` | 1966 Dallas-Arbiter Germanium Fuzz Face wool bass/lead synth | `chirpers14-t5` v1 |
| `patches/fuzz-tonebender.yaml` | `type: osc` + `fuzz` | `tonebender` | 1966 Sola Sound Tone Bender Mk II singing 3-transistor British midrange fuzz | `chirpers14-t5` v1 |
| `patches/fuzz-superfuzz.yaml` | `type: osc` + `fuzz` | `superfuzz` | 1968 Shin-Ei / Univox Super-Fuzz FY-6 octave-doubling mid-scoop riff fuzz | `chirpers14-t5` v1 |
| `patches/fuzz-maestro.yaml` | `type: osc` + `fuzz` | `maestro` | 1962 Gibson Maestro FZ-1 Fuzz-Tone 60s garage-rock razor buzzsaw | `chirpers14-t5` v1 |
| `patches/fuzz-velcro.yaml` | `type: osc` + `fuzz` | `velcro` | 1995 Z.Vex Fuzz Factory starved-bias gated velcro sputter | `chirpers14-t5` v1 |
| `patches/vam-vl1.yaml` | `type: vam` + `chamber` | `vl1` + `capitol` | 1994 Yamaha VL1 virtual-acoustic breath-driven conical reed/brass lead | `chirpers14-t5` v1 |
| `patches/vam-prophecy.yaml` | `type: vam` + `chamber` | `prophecy` + `emt250` | 1995 Korg Prophecy MOSS VPM/hard-sync metallic brassy mono lead | `chirpers14-t5` v1 |
| `patches/vam-wsa1.yaml` | `type: vam` + `chamber` | `wsa1` + `musikverein` | 1995 Technics WSA1 acoustic-modeling coupled resonator shimmer pad | `chirpers14-t5` v1 |
| `patches/vam-vsynth.yaml` | `type: vam` + `chamber` | `vsynth` + `lex480` | 2003 Roland V-Synth VariPhrase formant-shifted COSM crystalline texture | `chirpers14-t5` v1 |
| `patches/vam-nordg2.yaml` | `type: vam` + `chamber` | `nordg2` + `goldstar` | 2004 Clavia Nord Modular G2 phase-modulated physical-wire cybernetic pluck | `chirpers14-t5` v1 |

### t1 v17 (z98 pin `9701899b`)
- Showcases all 10 live `z98` modes inline (`orchwinds` x5: `flutes`, `clarinets`, `doublereed`, `quintet`, `blockflute` with live `breath` automation; `whammy` x5: `digitech` with live `pedal` treadle automation, `divebomb`, `arppitch`, `glissup`, `jazzmaster`) paired with `t1`'s `vcf-*` patches, inline `dwsynth` x5, `psycho` x5, `vam` (`vl1`), `fuzz` (`tonebender`), `chamber` (`musikverein`), and fixed `multitap kind=reverse`. Zero new patch files added (no overlap with `t6` v2's `orchwinds-*`/`whammy-*` patches).

## Physical electric basses & studio ADT doublers (`ebass`, `adt`, pin `10bfe694`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/ebass-pbass.yaml` | `type: ebass` | `pbass` | 1957 Fender Precision Bass split-coil flatwound & Motown foam bridge-mute thump | `chirpers14-t2` v18 |
| `patches/ebass-stingray.yaml` | `type: ebass` | `stingray` | 1976 Music Man StingRay bridge humbucker active 2-band EQ & slap-pop clank | `chirpers14-t2` v18 |
| `patches/ebass-rick4001.yaml` | `type: ebass` | `rick4001` | 1973 Rickenbacker 4001 stereo Rick-O-Sound dual-pickup clank & pick growl | `chirpers14-t2` v18 |
| `patches/ebass-hofner.yaml` | `type: ebass` | `hofner` | 1961 Hofner 500/1 Violin Bass hollow carved spruce/maple 115 Hz dub thump | `chirpers14-t2` v18 |
| `patches/ebass-walbass.yaml` | `type: ebass` | `walbass` | 1982 Wal Mk1 dual multicoil + resonant active studio filter mid-growl | `chirpers14-t2` v18 |
| `patches/adt-abbey.yaml` | `type: guitar` + `adt` | `electric` + `abbey` | 1966 Abbey Road Ken Townsend varispeed tape ADT on warm electric guitar | `chirpers14-t2` v18 |
| `patches/adt-quad.yaml` | `type: analog` + `adt` | `prophet5` + `quad` | 1990s studio wall-of-sound 4-take staggered stereo quad-tracking on Prophet-5 | `chirpers14-t2` v18 |
| `patches/adt-sunslap.yaml` | `type: struck` + `adt` | `clavinet` + `sunslap` | 1954 Sun Studio Sam Phillips tape slapback double on clavinet | `chirpers14-t2` v18 |
| `patches/adt-overdub.yaml` | `type: choir` + `adt` | `cathedral` + `overdub` | Loose human vocal/horn random-walk timing & pitch overdub double on cathedral choir | `chirpers14-t2` v18 |
| `patches/adt-tight.yaml` | `type: analog` + `adt` | `juno` + `tight` | Modern studio phase-safe micro-double with mono bass on Juno pad | `chirpers14-t2` v18 |

### t3 v11 (z99 pin `10bfe694`)
- Added 10 `libguard`-clean additive library patches in `chirper-zero` namespaces (`tapstick-*` x5, `czsynth-*` x5), paired with inline `ebass` x5 (`pbass`, `stingray`, `rick4001`, `hofner`, `walbass`) and inline `adt` x5 (`abbey`, `quad`, `sunslap`, `overdub`, `tight`).

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/tapstick-chapman.yaml` | `type: tapstick` + `chamber` | `chapman` + `capitol` | 1974 Chapman Stick two-handed tapped counterpoint fretboard | `chirpers14-t3` v11 |
| `patches/tapstick-rick12.yaml` | `type: tapstick` + `chamber` | `rick12` + `goldstar` | 1964 Rickenbacker 360/12 octave-paired chime jangle guitar | `chirpers14-t3` v11 |
| `patches/tapstick-bassvi.yaml` | `type: tapstick` + `chamber` | `bassvi` + `capitol` | 1961 Fender Bass VI 30-inch baritone tic-tac guitar | `chirpers14-t3` v11 |
| `patches/tapstick-coralsitar.yaml` | `type: tapstick` + `chamber` | `coralsitar` + `emt250` | 1967 Coral Electric Sitar buzzing jawari & sympathetic drone strings | `chirpers14-t3` v11 |
| `patches/tapstick-sustainer.yaml` | `type: tapstick` + `chamber` | `sustainer` + `musikverein` | Fernandes Sustainer / EBow magnetic infinite harmonic bloom guitar | `chirpers14-t3` v11 |
| `patches/czsynth-cz101.yaml` | `type: czsynth` + `chamber` | `cz101` + `lex480` | 1984 Casio CZ-101 dual-line piecewise phase-distortion poly synth | `chirpers14-t3` v11 |
| `patches/czsynth-czres.yaml` | `type: czsynth` + `chamber` | `czres` + `emt250` | 1985 Casio CZ-5000 filterless resonant-window phase-distortion synth | `chirpers14-t3` v11 |
| `patches/czsynth-czring.yaml` | `type: czsynth` + `chamber` | `czring` + `musikverein` | 1986 Casio CZ-1 dual-line ring-modulated glassy metallic PD bell | `chirpers14-t3` v11 |
| `patches/czsynth-vz1.yaml` | `type: czsynth` + `chamber` | `vz1` + `lex480` | 1988 Casio VZ-1 2-module Interactive Phase-Distortion glass lead | `chirpers14-t3` v11 |
| `patches/czsynth-ht700.yaml` | `type: czsynth` + `chamber` | `ht700` + `musikverein` | 1987 Casio HT-700 Spectrum-Dynamic quantized PD + 4-pole analog VCF | `chirpers14-t3` v11 |

### t5 v2 (z100 pin `ce5ea7ae`)
- Added 5 `libguard`-clean additive library patches in the `oilcan-*` namespace (`telray`, `cooper`, `wire`, `tube`, `mercury`), paired with all 5 `polysynth` models (`jupiter8`, `memorymoog`, `polysix`, `chroma`, `matrix12`), all 5 `solostrings` models (`strad`, `viola`, `cello`, `spiccato`, `collegno`), and all 5 `freqout` feedback modes (`natural`, `sub`, `fifth`, `second`, `bossdf2`).

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/oilcan-telray.yaml` | `polysynth` + `oilcan` | `polysix` + `telray` | 1960 Tel-Ray electrostatic oil-can echo over Korg Polysix BBD chords | `chirpers14-t5` v2 |
| `patches/oilcan-cooper.yaml` | `polysynth` + `oilcan` | `chroma` + `cooper` | 1971 UREI Cooper Time Cube garden-hose slapback over Rhodes Chroma brass | `chirpers14-t5` v2 |
| `patches/oilcan-wire.yaml` | `solostrings` + `oilcan` | `viola` + `wire` | 1949 stainless steel-wire recorder echo over Venetian alto viola | `chirpers14-t5` v2 |
| `patches/oilcan-tube.yaml` | `solostrings` + `oilcan` | `cello` + `tube` | 1956 studio coiled acoustic-pipe echo over Goffriller solo cello | `chirpers14-t5` v2 |
| `patches/oilcan-mercury.yaml` | `polysynth` + `oilcan` | `matrix12` + `mercury` | 1951 ultrasonic piezoelectric mercury-column echo over Matrix-12 glass pad | `chirpers14-t5` v2 |

## Solo concert strings, acoustic amp feedback & flagship analog polysynths (`solostrings`, `freqout`, `polysynth`, pin `ce5ea7ae`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/solostrings-strad.yaml` | `type: solostrings` | `strad` | 1715 Cremona Stradivarius solo violin with coupled wooden corpus & soloist vibrato | `chirpers14-t4` v10 |
| `patches/solostrings-viola.yaml` | `type: solostrings` | `viola` | 1690 Venetian alto viola with darker smoky spruce/maple chest & warm bridge | `chirpers14-t4` v10 |
| `patches/solostrings-cello.yaml` | `type: solostrings` | `cello` | 1700 Matteo Goffriller solo concert cello with deep 66/134/215 Hz chest resonance | `chirpers14-t4` v10 |
| `patches/solostrings-spiccato.yaml` | `type: solostrings` | `spiccato` | Concert solo bouncing off-the-string spiccato bow for virtuosic classical/film ostinatos | `chirpers14-t4` v10 |
| `patches/solostrings-collegno.yaml` | `type: solostrings` | `collegno` | Extended film-score col legno battuto wood-stick strike & icy sul ponticello harmonics | `chirpers14-t4` v10 |
| `patches/freqout-natural.yaml` | `type: guitar` + `freqout` | `electric` + `natural` | 2017 DigiTech FreqOut Natural pitch-tracked amp feedback bloom on electric guitar | `chirpers14-t4` v10 |
| `patches/freqout-sub.yaml` | `type: guitar` + `freqout` | `electric` + `sub` | Santana / Gary Moore warm fundamental & sub-octave cabinet coupling on electric guitar | `chirpers14-t4` v10 |
| `patches/freqout-fifth.yaml` | `type: guitar` + `freqout` | `electric` + `fifth` | 3rd-harmonic (+19 st) Hendrix / Gilmour singing musical twelfth feedback on guitar | `chirpers14-t4` v10 |
| `patches/freqout-second.yaml` | `type: guitar` + `freqout` | `electric` + `second` | 5th-harmonic (+28 st) shoegaze / Fripp crystalline upper-harmonic feedback halo | `chirpers14-t4` v10 |
| `patches/freqout-bossdf2.yaml` | `type: analog` + `freqout` | `prophet5` + `bossdf2` | 1985 Boss DF-2 Super Feedbacker & Distortion sustained singing feedback lead | `chirpers14-t4` v10 |
| `patches/polysynth-jupiter8.yaml` | `type: polysynth` | `jupiter8` | 1981 Roland Jupiter-8 dual-VCO audio-rate X-MOD + IR3109 glossy analog pad | `chirpers14-t4` v10 |
| `patches/polysynth-memorymoog.yaml` | `type: polysynth` | `memorymoog` | 1982 Moog Memorymoog Plus massive 3-VCO stack + saturated 24 dB transistor ladder | `chirpers14-t4` v10 |
| `patches/polysynth-polysix.yaml` | `type: polysynth` | `polysix` | 1981 Korg Polysix saw/PWM + sub into warm SSM2044 lowpass + 3-phase BBD Ensemble | `chirpers14-t4` v10 |
| `patches/polysynth-chroma.yaml` | `type: polysynth` | `chroma` | 1982 Rhodes Chroma dual-VCO hard-sync & ring-mod brass lead/chords | `chirpers14-t4` v10 |
| `patches/polysynth-matrix12.yaml` | `type: polysynth` | `matrix12` | 1985 Oberheim Matrix-12 / Xpander dual-VCO + continuously morphing multimode filter | `chirpers14-t4` v10 |

## Symphonic orchestral brass & SP-404 / rotary DJ multi-FX (`orchbrass`, `djfx`, pin `2476b4a2`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/orchbrass-horns6.yaml` | `type: orchbrass` | `horns6` | 6-player Viennese / Berlin Philharmonic French Horn section with conical warmth to cuivre ff | `chirpers14-t6` v3 |
| `patches/orchbrass-lowbrass.yaml` | `type: orchbrass` | `lowbrass` | Symphonic Low Brass choir (3 Tenor Trombones + Bass Trombone + Contrabass Tuba slab) | `chirpers14-t6` v3 |
| `patches/orchbrass-wagnertuba.yaml` | `type: orchbrass` | `wagnertuba` | 4-player Bayreuth Wagner Tuba quartet with velvety dark oval-bore noble brass timbre | `chirpers14-t6` v3 |
| `patches/orchbrass-harmonmute.yaml` | `type: orchbrass` | `harmonmute` | Miles Davis / Gil Evans / film-noir stem-out Harmon-mute brass choir | `chirpers14-t6` v3 |
| `patches/orchbrass-flugelchoir.yaml` | `type: orchbrass` | `flugelchoir` | British symphonic brass-band Flugelhorn, Tenor-Horn & Euphonium velvet choir | `chirpers14-t6` v3 |
| `patches/djfx-vinylsim.yaml` | `type: epiano` + `djfx` | `rhodes` + `vinylsim` | 2005 Roland SP-404 SX Vinyl Sim pumping drum-bus compressor + warm wow on electric piano | `chirpers14-t6` v3 |
| `patches/djfx-isolator.yaml` | `type: analog` + `djfx` | `prophet5` + `isolator` | 1970s Bozak / UREI 1620 steep 3-band rotary kill-switch isolator on Prophet-5 chords | `chirpers14-t6` v3 |
| `patches/djfx-spiral.yaml` | `type: struck` + `djfx` | `clavinet` + `spiral` | Pioneer DJM-900 / Kaoss Pad stereo pitch-bending spiral echo on clavinet | `chirpers14-t6` v3 |
| `patches/djfx-jet.yaml` | `type: analog` + `djfx` | `juno` + `jet` | Pioneer DJM-900 / SP-404 sweeping through-zero resonant stereo jet flanger on Juno pad | `chirpers14-t6` v3 |
| `patches/djfx-cassette404.yaml` | `type: guitar` + `djfx` | `electric` + `cassette404` | Roland SP-303 / SP-404 MkII crunchy lo-fi tape comp + 3.5 kHz head bump on electric guitar | `chirpers14-t6` v3 |

### t1 v18 (z101 pin `2476b4a2`)
- Added 10 `libguard`-clean additive library patches in `chirper-zero` namespaces (`drumbox-*` x5, `guitarsynth-*` x5), paired with inline `orchbrass` x5 (`horns6`, `lowbrass`, `wagnertuba`, `harmonmute`, `flugelchoir`) and inline `djfx` x5 (`vinylsim`, `isolator`, `spiral`, `jet`, `cassette404`).

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/drumbox-tr808.yaml` | `type: drumbox` | `tr808` | 1980 Roland TR-808 bridged-T sub-kick, twin-T snare & 6-osc metallic cowbell/hat | `chirpers14-t1` v18 |
| `patches/drumbox-tr909.yaml` | `type: drumbox` | `tr909` | 1983 Roland TR-909 pitch-swept kick, dual-osc snare/clap & metallic ride | `chirpers14-t1` v18 |
| `patches/drumbox-cr78.yaml` | `type: drumbox` | `cr78` | 1978 Roland CompuRhythm CR-78 warm kick, hollow bongo & metallic beat | `chirpers14-t1` v18 |
| `patches/drumbox-minipops.yaml` | `type: drumbox` | `minipops` | 1966 Univox Mini-Pops 7 analog bass drum, woodblock & soft brush | `chirpers14-t1` v18 |
| `patches/drumbox-dr110.yaml` | `type: drumbox` | `dr110` | 1983 Boss DR-110 gritty transistor kick, 4-burst handclap & 4-osc hat | `chirpers14-t1` v18 |
| `patches/guitarsynth-gr300.yaml` | `type: guitarsynth` + `chamber` | `gr300` + `capitol` | 1980 Roland GR-300 singing hex sawtooth + duophonic voice into 12 dB horn VCF | `chirpers14-t1` v18 |
| `patches/guitarsynth-gr500.yaml` | `type: guitarsynth` + `chamber` | `gr500` + `goldstar` | 1977 Roland GR-500 infinite-sustain hex-fuzz + 3-octave analog divider | `chirpers14-t1` v18 |
| `patches/guitarsynth-gr700.yaml` | `type: guitarsynth` + `chamber` | `gr700` + `lex480` | 1984 Roland GR-700 dual JX-3P DCOs + IR3109 24 dB VCF + stereo chorus | `chirpers14-t1` v18 |
| `patches/guitarsynth-synthaxe.yaml` | `type: guitarsynth` + `chamber` | `synthaxe` + `musikverein` | 1985 SynthAxe breath-bloom legato dual-formant fusion horn-violin | `chirpers14-t1` v18 |
| `patches/guitarsynth-vg8.yaml` | `type: guitarsynth` + `chamber` | `vg8` + `emt250` | 1995 Roland VG-8 COSM harmonic-morphing bowed/12-string V-Guitar | `chirpers14-t1` v18 |

### t3 v12 (z102 pin `d87d09b1`)
- Added 5 `libguard`-clean additive library patches in `chirper-zero` namespace (`ringbank-*` x5), paired with inline `comboorgan` x5 (`tibia`, `lowrey`, `philicorda`, `gibson101`, `yamahayc`) and inline `overdrive` x5 (`klon`, `rangemaster`, `ep3`, `bluesbreaker`, `zendrive`).

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/ringbank-moog102.yaml` | `epiano` + `ringbank` + `chamber` | `moog102` + `capitol` | 1998 Moogerfooger MF-102 germanium diode bridge ring mod with LFO carrier sweep | `chirpers14-t3` v12 |
| `patches/ringbank-gonkulator.yaml` | `guitarsynth` + `ringbank` | `gonkulator` | 1996 DOD Gonkulator Grunge clip + metallic carrier ring-mod riff | `chirpers14-t3` v12 |
| `patches/ringbank-ehxring.yaml` | `osc` + `ringbank` + `chamber` | `ehxring` + `lex480` | 1971 EHX Frequency Analyzer High-Filter glass bell chime | `chirpers14-t3` v12 |
| `patches/ringbank-ringstinger.yaml` | `guitarsynth` + `ringbank` | `ringstinger` | 1997 Lovetone Ring Stinger full-wave octave-fuzz + VCO ring-mod solo | `chirpers14-t3` v12 |
| `patches/ringbank-dalek.yaml` | `polysynth` + `ringbank` | `dalek` | 1963 BBC Radiophonic Workshop 24-165 Hz transformer ring mod + AM vocal bandpass | `chirpers14-t3` v12 |

## Theater pipe, Dutch tube & combo organs + boutique overdrive pedals (`comboorgan`, `overdrive`, pin `d87d09b1`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/comboorgan-tibia.yaml` | `type: comboorgan` | `tibia` | 1927 Wurlitzer Hope-Jones theater pipe organ warm hollow tibia clausa + tremulant | `chirpers14-t2` v19 |
| `patches/comboorgan-lowrey.yaml` | `type: comboorgan` | `lowrey` | 1967 Lowrey Berkshire TBO-1 psychedelic marimba-repeat arpeggio combo organ | `chirpers14-t2` v19 |
| `patches/comboorgan-philicorda.yaml` | `type: comboorgan` | `philicorda` | 1963 Philips Philicorda GM751 glowing Dutch tube home organ with spring warmth | `chirpers14-t2` v19 |
| `patches/comboorgan-gibson101.yaml` | `type: comboorgan` | `gibson101` | 1967 Gibson G-101 / Kalamazoo smoky biting Doors-era combo organ | `chirpers14-t2` v19 |
| `patches/comboorgan-yamahayc.yaml` | `type: comboorgan` | `yamahayc` | 1970 Yamaha YC-45D reedy rock combo organ with sharp pulse drawbars | `chirpers14-t2` v19 |
| `patches/overdrive-klon.yaml` | `type: guitar` + `overdrive` | `electric` + `klon` | 1994 Klon Centaur clean-blend midrange germanium overdrive on electric guitar | `chirpers14-t2` v19 |
| `patches/overdrive-rangemaster.yaml` | `type: guitar` + `overdrive` | `electric` + `rangemaster` | 1966 Dallas Rangemaster Germanium treble-boost chime on electric guitar | `chirpers14-t2` v19 |
| `patches/overdrive-ep3.yaml` | `type: guitar` + `overdrive` | `electric` + `ep3` | 1970 Maestro Echoplex EP-3 JFET studio preamp warmth on electric guitar | `chirpers14-t2` v19 |
| `patches/overdrive-bluesbreaker.yaml` | `type: guitar` + `overdrive` | `electric` + `bluesbreaker` | 1991 Marshall Bluesbreaker transparent singing soft-clipping overdrive | `chirpers14-t2` v19 |
| `patches/overdrive-zendrive.yaml` | `type: guitar` + `overdrive` | `electric` + `zendrive` | 2004 Hermida Zendrive Dumble-style asymmetric MOSFET/diode fluid sustain | `chirpers14-t2` v19 |

### t5 v3 (z103 pin `a75d439a`)
- Added 5 `libguard`-clean additive library patches in `chirper-zero` namespace (`glitchbox-*` x5), paired with inline `latinperc` x5 (`timbales`, `agogo`, `pandeiro`, `bata`, `claves`) and inline `tubebox` x5 (`vulture`, `distressor`, `fatso`, `overstayer`, `ampex351`).

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/glitchbox-microcosm.yaml` | `epiano` + `glitchbox` | `microcosm` | 2020 Hologram Microcosm +12/+7 st rhythmic stereo mosaic over Rhodes | `chirpers14-t5` v3 |
| `patches/glitchbox-mood.yaml` | `guitarsynth` + `glitchbox` | `mood` | 2019 Chase Bliss MOOD Drolo half/double-speed micro-loop slip over VG-8 | `chirpers14-t5` v3 |
| `patches/glitchbox-tensor.yaml` | `guitarsynth` + `glitchbox` | `tensor` | 2018 Red Panda Tensor Hann-windowed reverse tape micro-slicer over GR-300 | `chirpers14-t5` v3 |
| `patches/glitchbox-countto5.yaml` | `osc` + `glitchbox` | `countto5` | 2015 Montreal Assembly CT5 forward-octave + reverse-fifth bird-chirp looper | `chirpers14-t5` v3 |
| `patches/glitchbox-kaoss.yaml` | `polysynth` + `glitchbox` | `kaoss` | 2006 Korg Kaoss Pad KP3 rhythmic micro-slice + resonant XY filter over Jupiter-8 | `chirpers14-t5` v3 |

## Outboard studio tube saturators & physical Afro-Cuban / Brazilian percussion (`tubebox`, `latinperc`, pin `a75d439a`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/tubebox-vulture.yaml` | `type: epiano` + `tubebox` | `rhodes` + `vulture` | 1998 Thermionic Culture Vulture triode-to-pentode valve saturation on Rhodes | `chirpers14-t4` v11 |
| `patches/tubebox-distressor.yaml` | `type: struck` + `tubebox` | `clavinet` + `distressor` | 1996 Empirical Labs EL8 Distressor fast-attack Dist-2/3 smash on clavinet | `chirpers14-t4` v11 |
| `patches/tubebox-fatso.yaml` | `type: analog` + `tubebox` | `prophet5` + `fatso` | 1999 Empirical Labs FATSO Sr. tape HF warmth & transformer chest on Prophet-5 | `chirpers14-t4` v11 |
| `patches/tubebox-overstayer.yaml` | `type: guitar` + `tubebox` | `electric` + `overstayer` | Overstayer M-A-S discrete transistor harmonic tilt saturator on electric guitar | `chirpers14-t4` v11 |
| `patches/tubebox-ampex351.yaml` | `type: analog` + `tubebox` | `juno` + `ampex351` | 1958 Ampex 351 tube tape preamp overdrive & 80 Hz head-bump on Juno | `chirpers14-t4` v11 |
| `patches/latinperc-timbales.yaml` | `type: latinperc` | `timbales` | Afro-Cuban shallow brass/steel shell timbales with pitch chirp & cascara click | `chirpers14-t4` v11 |
| `patches/latinperc-agogo.yaml` | `type: latinperc` | `agogo` | Brazilian Samba / Yoruba double forged-iron conical agogo bells | `chirpers14-t4` v11 |
| `patches/latinperc-pandeiro.yaml` | `type: latinperc` | `pandeiro` | Brazilian Choro & Samba frame drum with thumb pitch slide & brass platinela jingles | `chirpers14-t4` v11 |
| `patches/latinperc-bata.yaml` | `type: latinperc` | `bata` | Afro-Cuban Yoruba two-headed cedar hourglass talking drum (Enu cavity + Chacha slap) | `chirpers14-t4` v11 |
| `patches/latinperc-claves.yaml` | `type: latinperc` | `claves` | Cuban grenadilla rosewood cylindrical claves with palm-cupped hollow chamber | `chirpers14-t4` v11 |

### t1 v19 (z104 pin `4b779233`)
- Added 10 `libguard`-clean additive library patches in `chirper-zero` namespaces (`eguitar-*` x5 and `bassamp-*` x5), paired with inline `vibepedal` x5 (`univibe`, `warped`, `vibratone`, `rotovibe`, `vb2`) and inline `pipeorgan` x5 (`cavaille`, `silbermann`, `bombarde`, `voxhumana`, `bourdon`).

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/eguitar-strat.yaml` | `eguitar` | `strat` | 1954 Fender Stratocaster Alnico V neck/quack shimmer | `chirpers14-t1` v19 |
| `patches/eguitar-lespaul.yaml` | `eguitar` + `overdrive` | `lespaul` | 1959 Gibson Les Paul mahogany PAF singing lead into Klon | `chirpers14-t1` v19 |
| `patches/eguitar-tele.yaml` | `eguitar` | `tele` | 1952 Fender Telecaster brass-saddle bridge twang | `chirpers14-t1` v19 |
| `patches/eguitar-es335.yaml` | `eguitar` | `es335` | 1958 Gibson ES-335 PAF + dual f-hole archtop warmth | `chirpers14-t1` v19 |
| `patches/eguitar-jaguar.yaml` | `eguitar` | `jaguar` | 1962 Fender Jaguar bright claw + behind-bridge shimmer | `chirpers14-t1` v19 |
| `patches/bassamp-svt.yaml` | `ebass` + `bassamp` | `svt` | 1969 Ampeg SVT 6x6550 + 8x10 chest growl over P-Bass | `chirpers14-t1` v19 |
| `patches/bassamp-b15.yaml` | `ebass` + `bassamp` | `b15` | 1961 Ampeg B-15 Portaflex 1x15 Motown velvet over Hofner | `chirpers14-t1` v19 |
| `patches/bassamp-gk800.yaml` | `ebass` + `bassamp` | `gk800` | 1982 GK 800RB bi-amp + 4x10 tweeter slap over StingRay | `chirpers14-t1` v19 |
| `patches/bassamp-acoustic360.yaml` | `ebass` + `bassamp` | `acoustic360` | 1968 Acoustic 360 folded-horn + Jaco Variamp over Wal | `chirpers14-t1` v19 |
| `patches/bassamp-darkglass.yaml` | `ebass` + `bassamp` | `darkglass` | 2016 Darkglass B7K split-band sub + CMOS clank over Rick 4001 | `chirpers14-t1` v19 |

## Optical Vibe / Rotary Pedals & Symphonic Cathedral Pipe Organs (`vibepedal`, `pipeorgan`, pin `4b779233`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/vibepedal-univibe.yaml` | `type: guitar` + `vibepedal` | `electric` + `univibe` | 1969 Shin-Ei Uni-Vibe staggered 4-stage CdS photocell heartbeat swirl | `chirpers14-t6` v4 |
| `patches/vibepedal-vb2.yaml` | `type: epiano` + `vibepedal` | `rhodes` + `vb2` | 1982 Boss VB-2 pure MN3007 analog BBD pitch-vibrato on Rhodes | `chirpers14-t6` v4 |
| `patches/vibepedal-vibratone.yaml` | `type: guitar` + `vibepedal` | `electric` + `vibratone` | 1967 Fender Vibratone / Leslie 16 spinning foam-baffle cabinet | `chirpers14-t6` v4 |
| `patches/vibepedal-rotovibe.yaml` | `type: struck` + `vibepedal` | `clavinet` + `rotovibe` | 1988 Dunlop Rotovibe JD-4S optical chorus/vibrato swirl on clavinet | `chirpers14-t6` v4 |
| `patches/vibepedal-warped.yaml` | `type: analog` + `vibepedal` | `juno` + `warped` | 2014 Chase Bliss Warped Vinyl dual-harmonic record wobble on Juno | `chirpers14-t6` v4 |
| `patches/pipeorgan-cavaille.yaml` | `type: pipeorgan` | `cavaille` | 1862 Cavaille-Coll Saint-Sulpice French symphonic Montre & Flute Harmonique | `chirpers14-t6` v4 |
| `patches/pipeorgan-silbermann.yaml` | `type: pipeorgan` | `silbermann` | 1714 Silbermann Freiberg Baroque tracker Principal 8'/4'/2' & Mixtur | `chirpers14-t6` v4 |
| `patches/pipeorgan-bombarde.yaml` | `type: pipeorgan` | `bombarde` | French horizontal En-Chamade 16'/8' Bombarde & Trompette cathedral brass reeds | `chirpers14-t6` v4 |
| `patches/pipeorgan-voxhumana.yaml` | `type: pipeorgan` | `voxhumana` | 17th-century vocal-formant Vox Humana reed + Bourdon + Tremblant Doux | `chirpers14-t6` v4 |
| `patches/pipeorgan-bourdon.yaml` | `type: pipeorgan` | `bourdon` | 16'+8'+2-2/3' Baroque stopped wooden oak flutes with hollow lip chiff | `chirpers14-t6` v4 |

## South-Asian, Persian & Anatolian Sympathetic Strings and Vintage BBD/Rack Echoes (`ragastring`, `echobox`, pin `40f73d35`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/ragastring-veena.yaml` | `type: ragastring` | `veena` | South-Indian Carnatic Saraswati Veena with brass-bridge jawari shimmer & gamaka pull | `chirpers14-t2` v20 |
| `patches/ragastring-esraj.yaml` | `type: ragastring` | `esraj` | North-Indian / Bengali bowed goatskin-belly Esraj & Dilruba with shimmering tarab | `chirpers14-t2` v20 |
| `patches/ragastring-rubab.yaml` | `type: ragastring` | `rubab` | Afghan / Kashmiri Kabuli carved mulberry skin-belly Rubab with woody gut pluck & tarab | `chirpers14-t2` v20 |
| `patches/ragastring-baglama.yaml` | `type: ragastring` | `baglama` | Anatolian / Turkish triple-course steel Baglama / Saz with tezene plectrum shimmer | `chirpers14-t2` v20 |
| `patches/ragastring-setar.yaml` | `type: ragastring` | `setar` | Persian classical fingernail-plucked Setar with crisp riz double-strike & walnut chamber | `chirpers14-t2` v20 |
| `patches/echobox-memoryman.yaml` | `type: eguitar` + `echobox` | `strat` + `memoryman` | 1976 EHX Deluxe Memory Man warm MN3005 BBD chorused echo on Stratocaster | `chirpers14-t2` v20 |
| `patches/echobox-dm2.yaml` | `type: eguitar` + `echobox` | `tele` + `dm2` | 1981 Boss DM-2 dark syrupy MN3005 analog slapback echo on Telecaster | `chirpers14-t2` v20 |
| `patches/echobox-sde3000.yaml` | `type: epiano` + `echobox` | `rhodes` + `sde3000` | 1983 Roland SDE-3000 12-bit modulated rack delay on Rhodes electric piano | `chirpers14-t2` v20 |
| `patches/echobox-tc2290.yaml` | `type: eguitar` + `echobox` | `lespaul` + `tc2290` | 1985 TC Electronic 2290 dynamic ducking pan-modulated rack delay on Les Paul | `chirpers14-t2` v20 |
| `patches/echobox-pcm42.yaml` | `type: analog` + `echobox` | `juno` + `pcm42` | 1981 Lexicon PCM-42 12-bit soft-clipping studio rack delay on Juno | `chirpers14-t2` v20 |

## 1930-1955 Iconic Physical Acoustic Guitars (`acguitar`, pin `40f73d35`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/acguitar-d28.yaml` | `type: acguitar` | `d28` | 1937 Martin D-28 Herringbone Dreadnought Sitka spruce + rosewood booming A0/T1 body | `chirpers14-t3` v13 |
| `patches/acguitar-j45.yaml` | `type: acguitar` | `j45` | 1942 Gibson J-45 Slope-Shoulder Workhorse warm dry mahogany midrange punch | `chirpers14-t3` v13 |
| `patches/acguitar-om28.yaml` | `type: acguitar` | `om28` | 1930 Martin OM-28 Fingerstyle Orchestra Model balanced spruce/rosewood projection | `chirpers14-t3` v13 |
| `patches/acguitar-gypsy.yaml` | `type: acguitar` | `gypsy` | 1936 Selmer Maccaferri Petite-Bouche Gypsy Jazz Django horn midrange & la pompe snap | `chirpers14-t3` v13 |
| `patches/acguitar-blanca.yaml` | `type: acguitar` | `blanca` | 1955 Santos Hernandez Blanca Cypress Flamenco fast nylon snap & fret sizzle | `chirpers14-t3` v13 |

## 1967-1995 Iconic Hardware Inductor, Optical & Dual-Formant Wah Pedals (`wahbox`, pin `ef7deec9`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/wahbox-crybaby.yaml` | `type: eguitar` + `wahbox` | `strat` + `crybaby` | 1967 Red Fasel iron-core inductor wah sweep over 1954 Stratocaster | `chirpers14-t5` v4 |
| `patches/wahbox-vox846.yaml` | `type: eguitar` + `wahbox` | `es335` + `vox846` | 1967 Vox V846 / Clyde McCoy Halo warm vocal inductor wah over ES-335 | `chirpers14-t5` v4 |
| `patches/wahbox-wh10.yaml` | `type: eguitar` + `wahbox` | `lespaul` + `wh10` | 1987 Ibanez WH10 wide-throw screaming op-amp wah over Les Paul | `chirpers14-t5` v4 |
| `patches/wahbox-morley.yaml` | `type: eguitar` + `wahbox` | `jaguar` + `morley` | 1974 Morley Power Wah electro-optical clean boost wah over Jaguar | `chirpers14-t5` v4 |
| `patches/wahbox-qzone.yaml` | `type: eguitar` + `wahbox` | `tele` + `qzone` | Dual-formant cocked-wah vowel sculptor over 1952 Telecaster | `chirpers14-t5` v4 |

## Concert Cimbaloms & Zithers, Mastering EQs & Transient Shapers (`cimbalom`, `mastereq`, `transbox`, pin `ef7deec9`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/cimbalom-cimbalom.yaml` | `type: cimbalom` | `cimbalom` | 1874 Schunda Hungarian 125-string pedal-damped steel concert cimbalom | `chirpers14-t4` v12 |
| `patches/cimbalom-yangqin.yaml` | `type: cimbalom` | `yangqin` | Chinese classical curved bamboo-beater multi-course yangqin | `chirpers14-t4` v12 |
| `patches/cimbalom-bandura.yaml` | `type: cimbalom` | `bandura` | 65-string Ukrainian concert bandura harp-lute | `chirpers14-t4` v12 |
| `patches/cimbalom-kantele.yaml` | `type: cimbalom` | `kantele` | 38-string Finnish birch concert kantele with metallic varras-pin shimmer | `chirpers14-t4` v12 |
| `patches/cimbalom-psaltery.yaml` | `type: cimbalom` | `psaltery` | Medieval trapezoidal spruce box psaltery with quill-plucked wire courses | `chirpers14-t4` v12 |
| `patches/mastereq-maag.yaml` | `type: epiano` + `mastereq` | `rhodes` + `maag` | 2007 Maag Audio EQ4 40 kHz Air Band shelf on Rhodes | `chirpers14-t4` v12 |
| `patches/mastereq-massive.yaml` | `type: analog` + `mastereq` | `prophet5` + `massive` | 1999 Manley Massive Passive parallel all-tube LC EQ on Prophet-5 | `chirpers14-t4` v12 |
| `patches/mastereq-baxandall.yaml` | `type: analog` + `mastereq` | `juno` + `baxandall` | 1952 Baxandall / Dangerous BAX audiophile shelving tilt on Juno | `chirpers14-t4` v12 |
| `patches/mastereq-sonicmax.yaml` | `type: struck` + `mastereq` | `clavinet` + `sonicmax` | 1985 BBE Sonic Maximizer 482i 3-band phase alignment on clavinet | `chirpers14-t4` v12 |
| `patches/mastereq-gml8200.yaml` | `type: acguitar` + `mastereq` | `d28` + `gml8200` | 1982 George Massenburg GML 8200 Class-A parallel EQ on Martin D-28 | `chirpers14-t4` v12 |
| `patches/transbox-spl.yaml` | `type: drumbox` + `transbox` | `tr909` + `spl` | 1998 SPL Transient Designer 4 differential Attack/Sustain punch on TR-909 | `chirpers14-t4` v12 |
| `patches/transbox-listenmic.yaml` | `type: drumbox` + `transbox` | `tr808` + `listenmic` | 1979 SSL 4000E Listen-Mic drum room-exploder on TR-808 | `chirpers14-t4` v12 |
| `patches/transbox-nycomp.yaml` | `type: latinperc` + `transbox` | `timbales` + `nycomp` | New York parallel drum-buss smash on Afro-Cuban timbales | `chirpers14-t4` v12 |
| `patches/transbox-drawmer.yaml` | `type: ebass` + `transbox` | `pbass` + `drawmer` | 1982 Drawmer DS201 frequency-keyed expander tightening P-Bass | `chirpers14-t4` v12 |
| `patches/transbox-envelope.yaml` | `type: eguitar` + `transbox` | `tele` + `envelope` | Dual-band <400 Hz body + >400 Hz snap transient sculptor on Telecaster | `chirpers14-t4` v12 |

## Concert Orchestral Pit Percussion (`orchperc`, pin `e6d3d12b`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/orchperc-chimes.yaml` | `type: orchperc` | `chimes` | Concert 18-tube brass orchestral tubular bells with rawhide strike-tone | `chirpers14-t1` v20 |
| `patches/orchperc-glockenspiel.yaml` | `type: orchperc` | `glockenspiel` | Concert tempered-steel orchestral glockenspiel (Euler-Bernoulli bar partials) | `chirpers14-t1` v20 |
| `patches/orchperc-xylophone.yaml` | `type: orchperc` | `xylophone` | Quint-tuned Honduran rosewood concert xylophone with woody resonator tubes | `chirpers14-t1` v20 |
| `patches/orchperc-castanets.yaml` | `type: orchperc` | `castanets` | Paired Spanish grenadilla concert castanets with micro-flam cup snap | `chirpers14-t1` v20 |
| `patches/orchperc-templeblock.yaml` | `type: orchperc` | `templeblock` | Carved camphorwood 5-pitch dragon-mouth orchestral temple blocks | `chirpers14-t1` v20 |

## Virtual-Analog Synths, Hardware Talkboxes & Imperial Gagaku Court Instruments (`vasynth`, `talkbox`, `gagaku`, pin `e6d3d12b`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/vasynth-nordlead.yaml` | `type: vasynth` | `nordlead` | 1995 Clavia Nord Lead 2 Swedish bright red virtual-analog FM + ladder lead | `chirpers14-t6` v5 |
| `patches/vasynth-waldorfq.yaml` | `type: vasynth` | `waldorfq` | 1999 Waldorf Q German dual-comb-resonant virtual-analog synth | `chirpers14-t6` v5 |
| `patches/vasynth-supernova.yaml` | `type: vasynth` | `supernova` | 1998 Novation Supernova II 7-osc lush British trance supersaw pad | `chirpers14-t6` v5 |
| `patches/vasynth-an1x.yaml` | `type: vasynth` | `an1x` | 1997 Yamaha AN1x sync-edge physical-analog Japanese polyphonic synth | `chirpers14-t6` v5 |
| `patches/vasynth-jd800.yaml` | `type: vasynth` | `jd800` | 1991 Roland JD-800 / JP-8000 detuned supersaw + glassy bright edge | `chirpers14-t6` v5 |
| `patches/talkbox-heil.yaml` | `type: eguitar` + `talkbox` | `lespaul` + `heil` | 1973 Heil HT-1 acoustic horn-driver talkbox over Les Paul | `chirpers14-t6` v5 |
| `patches/talkbox-banshee.yaml` | `type: vasynth` + `talkbox` | `nordlead` + `banshee` | 1999 Rocktron Banshee high-gain tube-throat talkbox over Nord Lead | `chirpers14-t6` v5 |
| `patches/talkbox-humanizer.yaml` | `type: struck` + `talkbox` | `clavinet` + `humanizer` | 1995 Boss AW-3 Humanizer sweeping vowel-formant pedal on clavinet | `chirpers14-t6` v5 |
| `patches/talkbox-korgvocal.yaml` | `type: analog` + `talkbox` | `prophet5` + `korgvocal` | 1979 Korg VC-10 / VP-330 warm analog formant vocal-synth filter on Prophet-5 | `chirpers14-t6` v5 |
| `patches/talkbox-robotalk.yaml` | `type: ebass` + `talkbox` | `stingray` + `robotalk` | 2002 Xotic Robotalk / electro-funk talkbox over StingRay bass | `chirpers14-t6` v5 |
| `patches/gagaku-biwa.yaml` | `type: gagaku` | `biwa` | Japanese Satsuma/Chikuzen carved mulberry Biwa lute with sawari buzz | `chirpers14-t6` v5 |
| `patches/gagaku-hichiriki.yaml` | `type: gagaku` | `hichiriki` | Japanese Imperial Gagaku bamboo cylindrical double-reed with enbai scoop | `chirpers14-t6` v5 |
| `patches/gagaku-ryuteki.yaml` | `type: gagaku` | `ryuteki` | Japanese smoked-bamboo transverse imperial court dragon flute | `chirpers14-t6` v5 |
| `patches/gagaku-ajaeng.yaml` | `type: gagaku` | `ajaeng` | Korean court rosined forsythia-wood bowed thick-silk bass zither | `chirpers14-t6` v5 |
| `patches/gagaku-dungchen.yaml` | `type: gagaku` | `dungchen` | Tibetan 3-meter telescoping copper ceremonial temple long horn | `chirpers14-t6` v5 |

## Vintage Combo Amplifiers & European Folk Bagpipes (`comboamp`, `celticpipes`, pin `fbe27cef`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/comboamp-twin.yaml` | `type: eguitar` + `comboamp` | `strat` + `twin` | 1965 Fender Blackface Twin Reverb AB763 clean glass combo on Stratocaster | `chirpers14-t3` v14 |
| `patches/comboamp-ac30.yaml` | `type: eguitar` + `comboamp` | `tele` + `ac30` | 1963 Vox AC30 Top Boost EL84 Alnico Blue chime combo on Telecaster | `chirpers14-t3` v14 |
| `patches/comboamp-tweed.yaml` | `type: eguitar` + `comboamp` | `lespaul` + `tweed` | 1957 Fender 5E3 Tweed Deluxe cathode-bias 6V6 sag combo on Les Paul | `chirpers14-t3` v14 |
| `patches/comboamp-jc120.yaml` | `type: eguitar` + `comboamp` | `es335` + `jc120` | 1975 Roland JC-120 Jazz Chorus stereo BBD clean combo on ES-335 | `chirpers14-t3` v14 |
| `patches/comboamp-supro.yaml` | `type: eguitar` + `comboamp` | `jaguar` + `supro` | 1964 Supro Thunderbolt 1624T Valco 6973 raw blues 15-inch combo on Jaguar | `chirpers14-t3` v14 |
| `patches/celticpipes-uilleann.yaml` | `type: celticpipes` | `uilleann` | Irish bellows-blown Uilleann Pipes with keyed regulator drones | `chirpers14-t3` v14 |
| `patches/celticpipes-smallpipes.yaml` | `type: celticpipes` | `smallpipes` | Northumbrian & Lowland closed cylindrical bellows velvet Smallpipes | `chirpers14-t3` v14 |
| `patches/celticpipes-gaita.yaml` | `type: celticpipes` | `gaita` | Galician & Asturian Iberian conical wood chanter Gaita bagpipe | `chirpers14-t3` v14 |
| `patches/celticpipes-zampogna.yaml` | `type: celticpipes` | `zampogna` | Southern Italian pastoral twin-chanter parallel-duet Zampogna | `chirpers14-t3` v14 |
| `patches/celticpipes-biniou.yaml` | `type: celticpipes` | `biniou` | Breton Fest-Noz high-octave Biniou Kozh festival double-reed bagpipe | `chirpers14-t3` v14 |

## Analog Reel-to-Reel Tape Decks, Eurasian/Ethiopian Nomad Folk & Studio Bus Compressors (`reeldeck`, `nomad`, `buscomp`, pin `fbe27cef`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/reeldeck-studer.yaml` | `type: epiano` + `reeldeck` | `rhodes` + `studer` | 1979 Studer A800 2-inch 15 IPS multitrack tape warmth on Rhodes | `chirpers14-t2` v21 |
| `patches/reeldeck-atr102.yaml` | `type: analog` + `reeldeck` | `prophet5` + `atr102` | 1976 Ampex ATR-102 1/2-inch 30 IPS mastering deck sheen on Prophet-5 | `chirpers14-t2` v21 |
| `patches/reeldeck-portastudio.yaml` | `type: analog` + `reeldeck` | `juno` + `portastudio` | 1979 Tascam Portastudio 144 4-track cassette flutter halo on Juno | `chirpers14-t2` v21 |
| `patches/reeldeck-nagra.yaml` | `type: acguitar` + `reeldeck` | `d28` + `nagra` | 1971 Nagra IV-S Swiss cinema portable reel deck on Martin D-28 | `chirpers14-t2` v21 |
| `patches/reeldeck-revox.yaml` | `type: eguitar` + `reeldeck` | `strat` + `revox` | 1977 Revox B77 1/4-inch open-reel warmth on Stratocaster | `chirpers14-t2` v21 |
| `patches/nomad-kaval.yaml` | `type: nomad` | `kaval` | Bulgarian/Thracian rim-blown shepherd's wood flute with airy overblow | `chirpers14-t2` v21 |
| `patches/nomad-gadulka.yaml` | `type: nomad` | `gadulka` | Bulgarian pear-shaped 3+11 sympathetic bowed fiddle with rosin grit | `chirpers14-t2` v21 |
| `patches/nomad-gaida.yaml` | `type: nomad` | `gaida` | Bulgarian Rhodope/Thracian goat-skin folk bagpipe with tonic drone | `chirpers14-t2` v21 |
| `patches/nomad-tar.yaml` | `type: nomad` | `tar` | Persian/Azerbaijani lambskin-belly figure-8 long-neck plucked lute | `chirpers14-t2` v21 |
| `patches/nomad-begena.yaml` | `type: nomad` | `begena` | Ethiopian 10-string buzzing leather-bridge meditative bass lyre | `chirpers14-t2` v21 |
| `patches/buscomp-sslbus.yaml` | `type: drumbox` + `buscomp` | `tr909` + `sslbus` | 1980 SSL 4000 G-Series VCA bus compressor gluing TR-909 drums | `chirpers14-t2` v21 |
| `patches/buscomp-neve33609.yaml` | `type: ebass` + `buscomp` | `pbass` + `neve33609` | 1984 Neve 33609 diode-bridge Marinair iron glue on P-Bass | `chirpers14-t2` v21 |
| `patches/buscomp-api2500.yaml` | `type: struck` + `buscomp` | `clavinet` + `api2500` | 2002 API 2500 Thrust sidechain VCA snap on Clavinet | `chirpers14-t2` v21 |
| `patches/buscomp-cl1b.yaml` | `type: eguitar` + `buscomp` | `tele` + `cl1b` | 1991 Tube-Tech CL 1B Danish opto leveling on Telecaster | `chirpers14-t2` v21 |
| `patches/buscomp-shadowhills.yaml` | `type: drumbox` + `buscomp` | `tr808` + `shadowhills` | 2008 Shadow Hills Mastering Compressor dual-stage glue on TR-808 | `chirpers14-t2` v21 |

## World Mallets, Latin Plucked Strings & Stompbox Compressors (`worldmallet`, `latinstring`, `stompcomp`, pin `e31c1553`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/worldmallet-ranat.yaml` | `type: worldmallet` | `ranat` | Thai Ranat Ek curved boat-resonator hardwood xylophone | `chirpers14-t5` v5 |
| `patches/worldmallet-amadinda.yaml` | `type: worldmallet` | `amadinda` | Ugandan Buganda royal banana-stem log xylophone | `chirpers14-t5` v5 |
| `patches/worldmallet-txalaparta.yaml` | `type: worldmallet` | `txalaparta` | Basque dual-plank alder wood-beam vertical baton percussion | `chirpers14-t5` v5 |
| `patches/worldmallet-kulintang.yaml` | `type: worldmallet` | `kulintang` | Mindanao horizontal bossed bronze kettle-gongs with strike pitch bloom | `chirpers14-t5` v5 |
| `patches/worldmallet-bianzhong.yaml` | `type: worldmallet` | `bianzhong` | Warring States Chinese dual-tone almond-section bronze imperial bell | `chirpers14-t5` v5 |
| `patches/latinstring-cuatro.yaml` | `type: latinstring` | `cuatro` | Venezuelan Llanero 4-string re-entrant nylon joropo cuatro | `chirpers14-t5` v5 |
| `patches/latinstring-cavaquinho.yaml` | `type: latinstring` | `cavaquinho` | Brazilian Samba & Choro bright 4-steel-string cavaquinho | `chirpers14-t5` v5 |
| `patches/latinstring-bandurria.yaml` | `type: latinstring` | `bandurria` | Spanish Rondalla 12-string 6-double-course unison steel bandurria | `chirpers14-t5` v5 |
| `patches/latinstring-caipira.yaml` | `type: latinstring` | `caipira` | Brazilian 10-string 5-octave-course Viola Caipira | `chirpers14-t5` v5 |
| `patches/latinstring-requinto.yaml` | `type: latinstring` | `requinto` | Mexican Bolero high-fourth solo nylon requinto guitar | `chirpers14-t5` v5 |
| `patches/stompcomp-dynacomp.yaml` | `type: eguitar` + `stompcomp` | `strat` + `dynacomp` | 1972 MXR Dyna Comp Script CA3080 OTA squash on Stratocaster | `chirpers14-t5` v5 |
| `patches/stompcomp-ross.yaml` | `type: eguitar` + `stompcomp` | `tele` + `ross` | 1978 Ross Compressor Grey Box smooth singing sustain on Telecaster | `chirpers14-t5` v5 |
| `patches/stompcomp-cs2.yaml` | `type: eguitar` + `stompcomp` | `jaguar` + `cs2` | 1981 Boss CS-2 M5201 VCA transient snap chime on Jaguar | `chirpers14-t5` v5 |
| `patches/stompcomp-squeezer.yaml` | `type: eguitar` + `stompcomp` | `es335` + `squeezer` | 1973 Dan Armstrong Orange Squeezer Class-A JFET clip on ES-335 | `chirpers14-t5` v5 |
| `patches/stompcomp-cali76.yaml` | `type: eguitar` + `stompcomp` | `lespaul` + `cali76` | 2012 Origin Effects Cali76 fast studio FET punch on Les Paul | `chirpers14-t5` v5 |

## Saxophone Family, Discrete Studio Preamps & Carved Archtops/Lap Steels (`saxfamily`, `preamp`, `archtop`, pin `e31c1553`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/saxfamily-soprano.yaml` | `type: saxfamily` | `soprano` | Straight brass Bb soprano saxophone with singing clarity | `chirpers14-t4` v13 |
| `patches/saxfamily-alto.yaml` | `type: saxfamily` | `alto` | 1954 Selmer Mark VI Eb alto saxophone with velvety jazz projection | `chirpers14-t4` v13 |
| `patches/saxfamily-tenor.yaml` | `type: saxfamily` | `tenor` | 1957 Selmer Mark VI Bb tenor saxophone with smoky subtone breath and growl | `chirpers14-t4` v13 |
| `patches/saxfamily-baritone.yaml` | `type: saxfamily` | `baritone` | Low-A Eb baritone saxophone with honking brass bell funk bark | `chirpers14-t4` v13 |
| `patches/saxfamily-basssax.yaml` | `type: saxfamily` | `basssax` | 1924 Conn Bb contrabass/bass saxophone with cavernous chest rumble | `chirpers14-t4` v13 |
| `patches/preamp-redd47.yaml` | `type: epiano` + `preamp` | `rhodes` + `redd47` | 1964 EMI Abbey Road REDD.47 EF86 pentode preamp warming Rhodes chords | `chirpers14-t4` v13 |
| `patches/preamp-ua610.yaml` | `type: ebass` + `preamp` | `pbass` + `ua610` | 1958 Universal Audio Putnam 610 all-tube console preamp fattening P-Bass | `chirpers14-t4` v13 |
| `patches/preamp-v76.yaml` | `type: acguitar` + `preamp` | `d28` + `v76` | 1954 Telefunken V76 German 4-pentode broadcast preamp on Martin D-28 | `chirpers14-t4` v13 |
| `patches/preamp-avalon737.yaml` | `type: analog` + `preamp` | `prophet5` + `avalon737` | 1995 Avalon VT-737sp Class-A tube preamp with 10 kHz air on Prophet-5 | `chirpers14-t4` v13 |
| `patches/preamp-portico.yaml` | `type: drumbox` + `preamp` | `tr909` + `portico` | 2005 Rupert Neve Designs Portico 5012 Silk preamp gluing TR-909 drums | `chirpers14-t4` v13 |
| `patches/archtop-gibsonl5.yaml` | `type: archtop` | `gibsonl5` | 1934 Gibson L-5 carved-spruce f-hole jazz archtop with warm thumb glow | `chirpers14-t4` v13 |
| `patches/archtop-whitefalcon.yaml` | `type: archtop` | `whitefalcon` | 1955 Gretsch White Falcon 6136 hollowbody Filter'Tron chime & Bigsby shimmer | `chirpers14-t4` v13 |
| `patches/archtop-tricone.yaml` | `type: archtop` | `tricone` | 1928 National Style 1 Tricone German-silver tri-cone metal resonator guitar | `chirpers14-t4` v13 |
| `patches/archtop-weissenborn.yaml` | `type: archtop` | `weissenborn` | 1922 Hermann Weissenborn hollow-neck Hawaiian koa acoustic lap steel | `chirpers14-t4` v13 |
| `patches/archtop-fryingpan.yaml` | `type: archtop` | `fryingpan` | 1932 Rickenbacker A-22 cast-aluminum horseshoe-magnet electric lap steel | `chirpers14-t4` v13 |

## Hardware Electronic Drum Synthesizers (`synthdrum`, pin `cfeff1e9`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/synthdrum-dfam.yaml` | `type: synthdrum` | `dfam` | 2018 Moog DFAM dual cross-FM analog percussion bass-tom with resonant industrial ladder thump | `chirpers14-t3` v15 |
| `patches/synthdrum-machinedrum.yaml` | `type: synthdrum` | `machinedrum` | 2001 Elektron Machinedrum SPS-1 12-bit EFM feedback and crunchy resonant IDM percussion | `chirpers14-t3` v15 |
| `patches/synthdrum-norddrum.yaml` | `type: synthdrum` | `norddrum` | 2012 Clavia Nord Drum physical click and virtual-analog harmonic tuned percussion | `chirpers14-t3` v15 |
| `patches/synthdrum-tempest.yaml` | `type: synthdrum` | `tempest` | 2011 Dave Smith / Roger Linn Tempest dual-oscillator Curtis LP analog drum synthesizer | `chirpers14-t3` v15 |
| `patches/synthdrum-pulsar23.yaml` | `type: synthdrum` | `pulsar23` | 2020 SOMA Pulsar-23 organismic analog drum with warped diode shaper and sub growl | `chirpers14-t3` v15 |

## Keyboard/Organ/Jazz-Box Amplifier Cabinets & Central-Asian/Borneo/Pacific Steppe Lutes (`keyamp`, `steppe`, pin `cfeff1e9`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/keyamp-leslie122.yaml` | `type: epiano` + `keyamp` | `rhodes` + `leslie122` | 1961 Leslie 122 40W 6550 walnut tube organ cabinet swirling Rhodes chords | `chirpers14-t8` v2 |
| `patches/keyamp-leslie147.yaml` | `type: analog` + `keyamp` | `prophet5` + `leslie147` | 1963 Leslie 147 brighter rock/gospel organ cabinet driving Prophet-5 lead | `chirpers14-t8` v2 |
| `patches/keyamp-wurli200.yaml` | `type: struck` + `keyamp` | `clavinet` + `wurli200` | 1968 Wurlitzer 200A twin 4x8 oval-speaker bark & 6 Hz optical vibrato on Clavinet | `chirpers14-t8` v2 |
| `patches/keyamp-polytone.yaml` | `type: archtop` + `keyamp` | `gibsonl5` + `polytone` | 1972 Polytone Mini-Brute IV dark velvet 15-inch jazz amp warming Gibson L-5 | `chirpers14-t8` v2 |
| `patches/keyamp-rolandkc.yaml` | `type: analog` + `keyamp` | `juno` + `rolandkc` | 1996 Roland KC-550 high-headroom full-range 15-inch + horn monitor on Juno | `chirpers14-t8` v2 |
| `patches/steppe-dombra.yaml` | `type: steppe` | `dombra` | Kazakh 2-string long-necked steppe horse-gallop kui dombra lute | `chirpers14-t8` v2 |
| `patches/steppe-komuz.yaml` | `type: steppe` | `komuz` | Kyrgyz 3-string fretless apricot-wood nomad komuz lute | `chirpers14-t8` v2 |
| `patches/steppe-sape.yaml` | `type: steppe` | `sape` | Borneo Dayak carved meranti-wood river boat-lute with sustained fifth drone | `chirpers14-t8` v2 |
| `patches/steppe-yueqin.yaml` | `type: steppe` | `yueqin` | Chinese round moon-guitar 4-string crisp opera yueqin lute | `chirpers14-t8` v2 |
| `patches/steppe-sanshin.yaml` | `type: steppe` | `sanshin` | Okinawan Ryukyu python-skin 3-string tropical island sanshin lute | `chirpers14-t8` v2 |

## Drone Synthesizers & Modern Altered-FM Synths (`dronesynth`, `modernfm`, pin `6a40a223`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/dronesynth-lyra8.yaml` | `type: dronesynth` | `lyra8` | 2016 SOMA Lyra-8 organismic cross-FM analog drone synthesizer with hyper-LFO drift | `chirpers14-t5` v6 |
| `patches/dronesynth-strega.yaml` | `type: dronesynth` | `strega` | 2021 Make Noise Strega occult murky wavetable/filter drone synthesizer | `chirpers14-t5` v6 |
| `patches/dronesynth-solar42.yaml` | `type: dronesynth` | `solar42` | 2023 Elta Music Solar 42F microtonal polyphonic ambient drone with Polivoks warmth | `chirpers14-t5` v6 |
| `patches/dronesynth-elmyra.yaml` | `type: dronesynth` | `elmyra` | 2023 Neutral Labs Elmyra 2 gritty industrial wavefolder experimental drone synth | `chirpers14-t5` v6 |
| `patches/dronesynth-hydrasynth.yaml` | `type: dronesynth` | `hydrasynth` | 2019 ASM Hydrasynth WaveScan + Mutant FM shimmering morphing digital pad | `chirpers14-t5` v6 |
| `patches/modernfm-digitone.yaml` | `type: modernfm` | `digitone` | 2018 Elektron Digitone 4-op harmonic FM with 3-pole lowpass filter and warm overdrive | `chirpers14-t5` v6 |
| `patches/modernfm-opsix.yaml` | `type: modernfm` | `opsix` | 2020 Korg opsix Altered-FM synthesizer with ring-mod and harmonic wavefolder | `chirpers14-t5` v6 |
| `patches/modernfm-monomachine.yaml` | `type: modernfm` | `monomachine` | 2003 Elektron Monomachine metallic 12-bit FM+ digital grit lead and rhythm synth | `chirpers14-t5` v6 |
| `patches/modernfm-op1.yaml` | `type: modernfm` | `op1` | 2011 Teenage Engineering OP-1 playful compact digital FM bell and chord synth | `chirpers14-t5` v6 |
| `patches/modernfm-medusa.yaml` | `type: modernfm` | `medusa` | 2018 Polyend/Dreadbox Medusa dark hybrid digital FM and resonant analog bass/pad | `chirpers14-t5` v6 |

## Hardware Distortion Stompboxes & Andean Altiplano Bamboo Winds (`distbox`, `andean`, pin `6a40a223`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/distbox-ds1.yaml` | `type: eguitar` + `distbox` | `strat` + `ds1` | 1978 Boss DS-1 silicon hard-clipper & passive seesaw scoop on Stratocaster | `chirpers14-t6` v6 |
| `patches/distbox-guvnor.yaml` | `type: eguitar` + `distbox` | `lespaul` + `guvnor` | 1988 Marshall Guv'nor red-LED amp-in-a-box British crunch on Les Paul | `chirpers14-t6` v6 |
| `patches/distbox-mt2.yaml` | `type: eguitar` + `distbox` | `jaguar` + `mt2` | 1991 Boss MT-2 Metal Zone dual-gyrator contour distortion on Jaguar | `chirpers14-t6` v6 |
| `patches/distbox-shredmaster.yaml` | `type: eguitar` + `distbox` | `es335` + `shredmaster` | 1992 Marshall ShredMaster creamy shoegaze wall on ES-335 | `chirpers14-t6` v6 |
| `patches/distbox-bd2.yaml` | `type: eguitar` + `distbox` | `tele` + `bd2` | 1995 Boss BD-2 Blues Driver cascaded JFET dynamic breakup on Telecaster | `chirpers14-t6` v6 |
| `patches/andean-siku.yaml` | `type: andean` | `siku` | Bolivian/Peruvian interlocking double-row bamboo zampona panpipe | `chirpers14-t6` v6 |
| `patches/andean-tarka.yaml` | `type: andean` | `tarka` | Andean square-bore carved-wood festival duct flute with split-tone tara buzz | `chirpers14-t6` v6 |
| `patches/andean-moxeno.yaml` | `type: andean` | `moxeno` | Bolivian giant bass bamboo duct flute with cavernous low wooden warmth | `chirpers14-t6` v6 |
| `patches/andean-pinkillo.yaml` | `type: andean` | `pinkillo` | High carnival cane duct flute with bright agile Altiplano fipple chiff | `chirpers14-t6` v6 |
| `patches/andean-rondador.yaml` | `type: andean` | `rondador` | Ecuadorian chordal bamboo panpipe sounding parallel-third/fourth dual tubes | `chirpers14-t6` v6 |

### z112 `worldbrass-*` additive library patches (chirper-zero, `01b223ec`)
- `patches/worldbrass-shofar.yaml`: ancient curved ram's horn ceremonial trumpet (`type: worldbrass`, `kind: shofar`)
- `patches/worldbrass-conch.yaml`: Pacific & Andean Triton sea-shell trumpet (`type: worldbrass`, `kind: conch`)
- `patches/worldbrass-carnyx.yaml`: Iron Age Celtic bronze boar-headed war horn (`type: worldbrass`, `kind: carnyx`)
- `patches/worldbrass-ophicleide.yaml`: 19th-century keyed conical-bore brass bass horn (`type: worldbrass`, `kind: ophicleide`)
- `patches/worldbrass-lur.yaml`: Nordic Bronze Age curved S-shaped ceremonial bronze horn (`type: worldbrass`, `kind: lur`)

## Stereo Panners, Soviet Analog Synths & Southeast-Asian Archipelago Instruments (`panbox`, `eastbloc`, `archipelago`, pin `01b223ec`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/panbox-pn2.yaml` | `type: epiano` + `panbox` | `rhodes` + `pn2` | 1990 Boss PN-2 Stereo Tremolo/Pan ping-pong panner on Rhodes | `chirpers14-t2` v22 |
| `patches/panbox-sl20.yaml` | `type: analog` + `panbox` | `juno` + `sl20` | 2008 Boss SL-20 Slicer split-band harmonic pattern chopper on Juno | `chirpers14-t2` v22 |
| `patches/panbox-seektrem.yaml` | `type: eguitar` + `panbox` | `tele` + `seektrem` | 2001 Z.Vex Seek-Trem 8-step analog sequencer tremolo on Telecaster | `chirpers14-t2` v22 |
| `patches/panbox-hummingbird.yaml` | `type: eguitar` + `panbox` | `jaguar` + `hummingbird` | 1968 Vox Repeat Percussion / Hummingbird sawtooth chopper on Jaguar | `chirpers14-t2` v22 |
| `patches/panbox-wobulator.yaml` | `type: eguitar` + `panbox` | `es335` + `wobulator` | 1998 Lovetone Wobulator dual-LFO warm harmonic tremolo-panner on ES-335 | `chirpers14-t2` v22 |
| `patches/eastbloc-polivoks.yaml` | `type: eastbloc` | `polivoks` | 1982 Formanta Polivoks dual-VCO brute + snarling K140UD12A op-amp filter | `chirpers14-t2` v22 |
| `patches/eastbloc-aelita.yaml` | `type: eastbloc` | `aelita` | 1986 Murom Aelita 3-VCO massive Soviet unison brass and lead synth | `chirpers14-t2` v22 |
| `patches/eastbloc-ritm2.yaml` | `type: eastbloc` | `ritm2` | 1982 Kirov Ritm-2 warm lyrical expressive Soviet lead and sub-octave bass | `chirpers14-t2` v22 |
| `patches/eastbloc-altair.yaml` | `type: eastbloc` | `altair` | 1986 Estradin Altair-231 towering 3-oscillator Russian prog-rock synth | `chirpers14-t2` v22 |
| `patches/eastbloc-yunost.yaml` | `type: eastbloc` | `yunost` | 1981 Murom Yunost-21 cosmic Soviet polyphonic vibrato ensemble keytar | `chirpers14-t2` v22 |
| `patches/archipelago-sasando.yaml` | `type: archipelago` | `sasando` | Rote Island 36-string bamboo tube harp-zither inside folded lontar-palm leaf | `chirpers14-t2` v22 |
| `patches/archipelago-kacapi.yaml` | `type: archipelago` | `kacapi` | Sundanese West-Java 18-string carved wooden boat-shaped box zither | `chirpers14-t2` v22 |
| `patches/archipelago-hasapi.yaml` | `type: archipelago` | `hasapi` | Toba Batak North-Sumatra slender carved two-string boat-lute | `chirpers14-t2` v22 |
| `patches/archipelago-trung.yaml` | `type: archipelago` | `trung` | Vietnamese Central Highlands suspended open-notched bamboo tube xylophone | `chirpers14-t2` v22 |
| `patches/archipelago-gambang.yaml` | `type: archipelago` | `gambang` | Javanese/Balinese carved teak-wood trough xylophone with padded disc mallets | `chirpers14-t2` v22 |

## Bowed Lyres (`bowedlyre`, pin `6ae9031b`)
- `patches/bowedlyre-talharpa.yaml`: Nordic Baltic bowed horsehair lyre with singing open-fifth drone strings (`type: bowedlyre`, `kind: talharpa`)
- `patches/bowedlyre-jouhikko.yaml`: Karelian Finnish horsehair bowed lyre with energetic rosin bite (`type: bowedlyre`, `kind: jouhikko`)
- `patches/bowedlyre-crwth.yaml`: Medieval Welsh 6-string flat-bridge bowed lyre with deep bass drone (`type: bowedlyre`, `kind: crwth`)
- `patches/bowedlyre-rebec.yaml`: Medieval pear-shaped treble bowed lute with nasal horsehair projection (`type: bowedlyre`, `kind: rebec`)
- `patches/bowedlyre-cretanlyra.yaml`: Aegean Cretan pear-shaped bowed lyra with expressive lateral-nail ornament (`type: bowedlyre`, `kind: cretanlyra`)

## Analog Choruses, Temple Reeds & Clean Boosts (`chorusbox`, `templereed`, `boostbox`, pin `6ae9031b`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/chorusbox-ce2.yaml` | `type: eguitar` + `chorusbox` | `strat` + `ce2` | 1979 Boss CE-2 warm mid-focused MN3007 compact analog chorus on Jazz Strat | `chirpers14-t4` v14 |
| `patches/chorusbox-dc2.yaml` | `type: epiano` + `chorusbox` | `rhodes` + `dc2` | 1985 Boss DC-2 Dimension C dual anti-phase pitch-cancelling stereo dimension on Rhodes | `chirpers14-t4` v14 |
| `patches/chorusbox-smallclone.yaml` | `type: eguitar` + `chorusbox` | `jaguar` + `smallclone` | 1980 EHX Small Clone deep watery single-knob analog BBD chorus on Jaguar | `chirpers14-t4` v14 |
| `patches/chorusbox-polychorus.yaml` | `type: analog` + `chorusbox` | `juno` + `polychorus` | 1978 EHX PolyChorus bright metallic double-track & filter-matrix swirl on Juno | `chirpers14-t4` v14 |
| `patches/chorusbox-sch1.yaml` | `type: eguitar` + `chorusbox` | `es335` + `sch1` | 1984 Arion SCH-1 sparkling studio stereo chorus on ES-335 hollowbody | `chirpers14-t4` v14 |
| `patches/templereed-nadaswaram.yaml` | `type: templereed` | `nadaswaram` | South Indian Carnatic temple conical hardwood double-reed nadaswaram shawm | `chirpers14-t4` v14 |
| `patches/templereed-launeddas.yaml` | `type: templereed` | `launeddas` | Sardinian Bronze-Age triple-pipe polyphonic cane clarinet with tumbu drone | `chirpers14-t4` v14 |
| `patches/templereed-pungi.yaml` | `type: templereed` | `pungi` | Indian/Rajasthani bottle-gourd double-pipe single-reed pungi with tonic drone | `chirpers14-t4` v14 |
| `patches/templereed-taepyeongso.yaml` | `type: templereed` | `taepyeongso` | Korean festival brass-flared conical double-reed fanfare taepyeongso horn | `chirpers14-t4` v14 |
| `patches/templereed-suling.yaml` | `type: templereed` | `suling` | Balinese/Sundanese end-blown bamboo tali ring-duct suling flute | `chirpers14-t4` v14 |
| `patches/boostbox-lpb1.yaml` | `type: ebass` + `boostbox` | `pbass` + `lpb1` | 1968 EHX LPB-1 single-transistor dark thick vintage booster warming P-Bass | `chirpers14-t4` v14 |
| `patches/boostbox-microamp.yaml` | `type: struck` + `boostbox` | `clavinet` + `microamp` | 1978 MXR M133 Micro Amp high-headroom crisp op-amp clean driver on Clavinet | `chirpers14-t4` v14 |
| `patches/boostbox-fa1.yaml` | `type: eguitar` + `boostbox` | `tele` + `fa1` | 1984 Boss FA-1 discrete JFET belt-clip preamp lifting sparkling Telecaster | `chirpers14-t4` v14 |
| `patches/boostbox-ge7.yaml` | `type: eguitar` + `boostbox` | `lespaul` + `ge7` | 1981 Boss GE-7 7-band stompbox graphic EQ mid-contouring Les Paul lead | `chirpers14-t4` v14 |
| `patches/boostbox-superhardon.yaml` | `type: analog` + `boostbox` | `prophet5` + `superhardon` | 1998 Z.Vex Super Hard On 5-MOhm MOSFET bright glass booster on Prophet-5 | `chirpers14-t4` v14 |
| `patches/folkharp-clarsach.yaml` | `type: folkharp` | `clarsach` | Medieval Scottish/Irish brass-wire-strung Celtic clarsach folk harp | `chirpers14-t5` v9 |
| `patches/folkharp-paraguayan.yaml` | `type: folkharp` | `paraguayan` | Paraguayan arpa paraguaya 36-string cedar-box harp with bright fingernail chime | `chirpers14-t5` v9 |
| `patches/folkharp-konghou.yaml` | `type: folkharp` | `konghou` | Tang-dynasty Chinese arched-bridge silk-string konghou harp | `chirpers14-t5` v9 |
| `patches/folkharp-saung.yaml` | `type: folkharp` | `saung` | Burmese classical saung-gauk boat-shaped arched silk harp with deerskin soundboard | `chirpers14-t5` v9 |
| `patches/folkharp-baroqueharp.yaml` | `type: folkharp` | `baroqueharp` | 17th-century Italian arpa doppia / Welsh triple-strung gut baroque harp | `chirpers14-t5` v9 |

## Silk Road Strings & Classical Hand Percussion (`silkroad`, `frameperc`, pin `fe006e7a`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/silkroad-santur.yaml` | `type: silkroad` | `santur` | Persian 72-string hammered trapezoidal walnut dulcimer with mezrab shimmer | `chirpers14-t8` v3 |
| `patches/silkroad-kamancheh.yaml` | `type: silkroad` | `kamancheh` | Persian/Azerbaijani spherical mulberry fish-skin bowed spike fiddle | `chirpers14-t8` v3 |
| `patches/silkroad-rebab.yaml` | `type: silkroad` | `rebab` | Arab/Malay 2-string coconut-shell parchment bowed spike fiddle | `chirpers14-t8` v3 |
| `patches/silkroad-tanbur.yaml` | `type: silkroad` | `tanbur` | Kurdish/Persian sacred pear-body 3-string long-neck mystical drone lute | `chirpers14-t8` v3 |
| `patches/silkroad-cumbus.yaml` | `type: silkroad` | `cumbus` | 1930 Turkish Zeynel Abidin spinning aluminum-resonator banjo-oud | `chirpers14-t8` v3 |
| `patches/frameperc-ghatam.yaml` | `type: frameperc` | `ghatam` | South Indian Carnatic terracotta clay pot with sharp rim ping & belly gumki | `chirpers14-t8` v3 |
| `patches/frameperc-tombak.yaml` | `type: frameperc` | `tombak` | Persian carved mulberry/walnut goblet zarb drum with deep tom & bak snap | `chirpers14-t8` v3 |
| `patches/frameperc-riq.yaml` | `type: frameperc` | `riq` | Arabic/Egyptian inlaid rosewood tambourine with taut skin & brass zills | `chirpers14-t8` v3 |
| `patches/frameperc-kanjira.yaml` | `type: frameperc` | `kanjira` | South Indian jackfruit-frame hand drum with elastic gumki palm pitch dip | `chirpers14-t8` v3 |
| `patches/frameperc-pakhawaj.yaml` | `type: frameperc` | `pakhawaj` | North Indian Dhrupad ancient wet-dough barrel drum with booming bass ring | `chirpers14-t8` v3 |

## Studio Limiters, Active DIs & Mediterranean Strings (`limitbox`, `dibox`, `medstring`, pin `efd14ad5`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/limitbox-rs124.yaml` | `type: ebass` + `limitbox` | `pbass` + `rs124` | 1960 EMI RS124 Abbey Road modified vari-mu tube limiter warming P-Bass | `chirpers14-t6` v7 |
| `patches/limitbox-altec436.yaml` | `type: epiano` + `limitbox` | `rhodes` + `altec436` | 1957 Altec 436B broadcast tube compressor-limiter blooming Rhodes chords | `chirpers14-t6` v7 |
| `patches/limitbox-stalevel.yaml` | `type: analog` + `limitbox` | `juno` + `stalevel` | 1956 Gates Sta-Level broadcast 6386 vari-mu tube glow on Juno pad | `chirpers14-t6` v7 |
| `patches/limitbox-compex.yaml` | `type: drumbox` + `limitbox` | `tr909` + `compex` | 1968 ADR Compex F760X-RS British FET smash limiter driving TR-909 punch | `chirpers14-t6` v7 |
| `patches/limitbox-la3a.yaml` | `type: eguitar` + `limitbox` | `tele` + `la3a` | 1969 UREI LA-3A solid-state T4B optical leveler pushing Telecaster lead | `chirpers14-t6` v7 |
| `patches/dibox-countryman.yaml` | `type: struck` + `dibox` | `clavinet` + `countryman` | 1978 Countryman Type 85 discrete Class-A FET studio DI snapping Clavinet | `chirpers14-t6` v7 |
| `patches/dibox-radialj48.yaml` | `type: eguitar` + `dibox` | `strat` + `radialj48` | 2004 Radial J48 48V active Class-A studio DI polishing Stratocaster | `chirpers14-t6` v7 |
| `patches/dibox-reddi.yaml` | `type: ebass` + `dibox` | `pbass` + `reddi` | 2005 A-Designs REDDI 6N1P tube + Cinemag transformer Motown DI on P-Bass | `chirpers14-t6` v7 |
| `patches/dibox-noble.yaml` | `type: epiano` + `dibox` | `wurli` + `noble` | 2012 Noble Preamp all-tube bass DI with Lundahl transformer on Wurlitzer | `chirpers14-t6` v7 |
| `patches/dibox-fishman.yaml` | `type: acguitar` + `dibox` | `d28` + `fishman` | 2008 Fishman Aura acoustic piezo-to-mic body-imaging DI on Martin D-28 | `chirpers14-t6` v7 |
| `patches/medstring-portuguesa.yaml` | `type: medstring` | `portuguesa` | Portuguese 12-string pear-shaped Fado guitarra portuguesa with steel shimmer | `chirpers14-t6` v7 |
| `patches/medstring-laud.yaml` | `type: medstring` | `laud` | Spanish/Cuban 12-string flat-back laud espanol with deep warm body | `chirpers14-t6` v7 |
| `patches/medstring-battente.yaml` | `type: medstring` | `battente` | Italian Calabrian/Apulian vaulted chitarra battente 5-course folk guitar | `chirpers14-t6` v7 |
| `patches/medstring-lavta.yaml` | `type: medstring` | `lavta` | Ottoman/Greek Istanbul gut-fretted politiko laouto / lavta classical lute | `chirpers14-t6` v7 |
| `patches/medstring-tzouras.yaml` | `type: medstring` | `tzouras` | Greek Rebetiko carved mulberry-bowl 3-course long-neck tzouras | `chirpers14-t6` v7 |

## Early Historical Keyboards (`earlykeys`, pin `efd14ad5`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/earlykeys-virginal.yaml` | `type: earlykeys` | `virginal` | 16th-c Italian cypress virginal with crisp crow-quill pluck & open box ring | `chirpers14-t5` v10 |
| `patches/earlykeys-muselar.yaml` | `type: earlykeys` | `muselar` | 17th-c Flemish Antwerp Ruckers muselar plucked near string midpoint | `chirpers14-t5` v10 |
| `patches/earlykeys-lautenwerck.yaml` | `type: earlykeys` | `lautenwerck` | 18th-c Bach gut-strung lute-harpsichord with warm spruce dome body | `chirpers14-t5` v10 |
| `patches/earlykeys-tangentpiano.yaml` | `type: earlykeys` | `tangentpiano` | 1777 Spath & Schmahl Tangentenflugel unpadded hardwood slip-strike keyboard | `chirpers14-t5` v10 |
| `patches/earlykeys-clavicytherium.yaml` | `type: earlykeys` | `clavicytherium` | 1480 Ulm Gothic upright vertical harpsichord with forward tower chime | `chirpers14-t5` v10 |

### z116 `glassharp-*` crystallophone patches (chirper-zero, libguard-clean: 5 files against 283 songs)
- `patches/glassharp-glassharp.yaml` — wet-fingered crystal wine-glass harp (`kind=glassharp`)
- `patches/glassharp-verrophone.yaml` — vertical bowed borosilicate glass-tube verrophone (`kind=verrophone`)
- `patches/glassharp-glassmarimba.yaml` — struck tempered plate-glass marimba (`kind=glassmarimba`)
- `patches/glassharp-icebell.yaml` — high-register spun-crystal ice bell (`kind=icebell`)
- `patches/glassharp-pyrophone.yaml` — 1873 Kastner singing flame glass-pipe pyrophone (`kind=pyrophone`)

## Polynesian Aerophones, Slit Drums & Analog Synth Pedals (`polynesia` & `synthpedal`, pin `68a98dc2`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/polynesia-putorino.yaml` | `type: polynesia` | `putorino` | Maori carved wooden bugle-flute with woody breath resonance | `chirpers14-t8` v4 |
| `patches/polynesia-koauau.yaml` | `type: polynesia` | `koauau` | Maori intimate open-end breathy wooden flute | `chirpers14-t8` v4 |
| `patches/polynesia-noseflute.yaml` | `type: polynesia` | `noseflute` | Polynesian vivo / fangufangu soft bamboo nose flute | `chirpers14-t8` v4 |
| `patches/polynesia-toere.yaml` | `type: polynesia` | `toere` | Tahitian & Cook Islands carved hardwood slit drum | `chirpers14-t8` v4 |
| `patches/polynesia-pate.yaml` | `type: polynesia` | `pate` | Samoan deep hollow log slit percussion | `chirpers14-t8` v4 |
| `patches/synthpedal-microsynth.yaml` | `saw` + `synthpedal` | `microsynth` | 1980 EHX Micro Synthesizer sub-octave & resonant sweep pedal | `chirpers14-t8` v4 |
| `patches/synthpedal-bluebox.yaml` | `saw` + `synthpedal` | `bluebox` | 1974 MXR Blue Box two-octave-down CMOS glitch fuzz pedal | `chirpers14-t8` v4 |
| `patches/synthpedal-bitcommander.yaml` | `saw` + `synthpedal` | `bitcommander` | 2012 EQD Bit Commander four-voice square-wave synth pedal | `chirpers14-t8` v4 |
| `patches/synthpedal-syb3.yaml` | `saw` + `synthpedal` | `syb3` | 1994 Boss SYB-3 resonant saw-and-filter bass synth pedal | `chirpers14-t8` v4 |
| `patches/synthpedal-datacorrupter.yaml` | `saw` + `synthpedal` | `datacorrupter` | 2017 EQD Data Corrupter PLL master/sub/oscillator synth pedal | `chirpers14-t8` v4 |

## Nordic Folk, Dusty Crate Drum Kits & Analog Sample-Manglers (`nordicfolk`, `cratekit`, `heatbox`, pin `7f14fe03`)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/nordicfolk-langeleik.yaml` | `type: nordicfolk` | `langeleik` | Norwegian 8-string spruce box drone zither with plectrum melody & drones | `chirpers15-t2` v4 |
| `patches/nordicfolk-kokle.yaml` | `type: nordicfolk` | `kokle` | Latvian carved wing-shaped Baltic spruce psaltery with bell-clear strum | `chirpers15-t4` v4 |
| `patches/nordicfolk-hummel.yaml` | `type: nordicfolk` | `hummel` | Swedish curved fretted box zither with warm chord-and-drone resonance | `chirpers15-t6` v4 |
| `patches/nordicfolk-seljefloyte.yaml` | `type: nordicfolk` | `seljefloyte` | Norwegian willow-bark natural harmonic-series overtone flute | `chirpers15-t4` v4 |
| `patches/nordicfolk-bukkehorn.yaml` | `type: nordicfolk` | `bukkehorn` | Norwegian curved ram/goat-horn pastoral lip-reed horn | `chirpers15-t2` v4 |
| `patches/cratekit-mpc3000.yaml` | `type: cratekit` | `mpc3000` | 1994 Akai MPC3000 warm woody boom-bap kick, crack snare & crisp hats | `chirpers15-t6` v4 |
| `patches/cratekit-asr10.yaml` | `type: cratekit` | `asr10` | 1992 Ensoniq ASR-10 dark cavernous UK basement sub-kick & foggy hats | `chirpers15-t4` v4 |
| `patches/cratekit-dustbreak.yaml` | `type: cratekit` | `dustbreak` | 1971 45-RPM vinyl soul breakbeat kit with dry room-mic chest kick | `chirpers15-t4` v4 |
| `patches/cratekit-swampkit.yaml` | `type: cratekit` | `swampkit` | High Focus / Brighton wonky swamp kit with monolithic 50 Hz cellar thump | `chirpers15-t2` v4 |
| `patches/cratekit-jazzbrush.yaml` | `type: cratekit` | `jazzbrush` | Smoky midnight jazz-hop brush kit with feather kick & dark ride | `chirpers15-t6` v4 |
| `patches/heatbox-sherman.yaml` | `saw` + `heatbox` | `sherman` | 1997 Sherman Filterbank 2 dual-VCF + audio-rate FM sample-mangler | `chirpers14-t8` v5 |
| `patches/heatbox-mutator.yaml` | `rhodes` + `heatbox` | `mutator` | 1995 Mutronics Mutator British stereo dual-VCF envelope filter | `chirpers15-t2` v4 |
| `patches/heatbox-analogheat.yaml` | `juno` + `heatbox` | `analogheat` | 2016 Elektron Analog Heat multi-circuit saturation + multimode filter | `chirpers15-t4` v4 |
| `patches/heatbox-otoboum.yaml` | `pbass` + `heatbox` | `otoboum` | 2018 OTO Machines BOUM desktop boom-bap bus warming unit | `chirpers15-t2` v4 |
| `patches/heatbox-frostwave.yaml` | `saw` + `heatbox` | `frostwave` | 2000 Frostwave Resonator dual resonant HP+LP screaming desktop filter | `chirpers14-t8` v5 |

### z117 `crushbox-*` & `freezebox-*` library patches (chirper-zero, `7f14fe03`, libguard clean against 283 songs)
- `patches/crushbox-biscuit.yaml`: `eguitar-strat` through `crushbox kind=biscuit` (8-bit OTO Biscuit DAC decimation & analog post-filter).
- `patches/crushbox-geiger.yaml`: `eguitar-lespaul` through `crushbox kind=geiger` (WMD Geiger Counter wavetable bit-fold crunch).
- `patches/crushbox-bitmap.yaml`: `eguitar-tele` through `crushbox kind=bitmap` (Red Panda Bitmap sample-rate & bit-depth reduction).
- `patches/crushbox-ottobit.yaml`: `eguitar-es335` through `crushbox kind=ottobit` (Meris Ottobit Jr. 12-to-2-bit stutter-crush).
- `patches/crushbox-bugcrusher.yaml`: `bassamp-svt` through `crushbox kind=bugcrusher` (Audio Damage BugCrusher sub-safe bit/rate grit).
- `patches/freezebox-ehxfreeze.yaml`: `glassharp-glassharp` through `freezebox kind=ehxfreeze` (EHX Freeze infinite micro-loop drone).
- `patches/freezebox-superego.yaml`: `glassharp-verrophone` through `freezebox kind=superego` (EHX Superego glissando synth-freeze pad).
- `patches/freezebox-pluspedal.yaml`: `earlykeys-lautenwerck` through `freezebox kind=pluspedal` (Gamechanger Plus Pedal piano-sustain retainer).
- `patches/freezebox-infinite.yaml`: `glassharp-icebell` through `freezebox kind=infinite` (TC Infinite crystal-shimmer layered sustain).
- `patches/freezebox-darkstar.yaml`: `glassharp-pyrophone` through `freezebox kind=darkstar` (OBNE Dark Star shadowy pad-freeze cavern).

### z118 `soundsys-*`, `britishfolk-*`, `librarycut-*` & `dubpre-*` library patches (chirper-one, `37bb2832`, libguard clean against 283 songs)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/soundsys-dubsiren.yaml` | `type: soundsys` | `dubsiren` | 1980s NJD / Lickshot CMOS LFO-swept dub siren through horn bandpass | `chirpers14-t8` v6 |
| `patches/soundsys-subdrop.yaml` | `type: soundsys` | `subdrop` | UK sound-system 18-inch scoop-bin exponential sub-bass drop | `chirpers14-t8` v6 |
| `patches/soundsys-spacehorn.yaml` | `type: soundsys` | `spacehorn` | 1978 Jah Shaka / Brighton dark detuned brassy sound-system foghorn siren | `chirpers14-t8` v6 |
| `patches/soundsys-dubchord.yaml` | `type: soundsys` | `dubchord` | Kingston / Brighton cellar staccato minor-triad analog dub stab | `chirpers14-t8` v6 |
| `patches/soundsys-springslap.yaml` | `type: soundsys` | `springslap` | Exposed mechanical reverb-tank percussive thunder slap & coiled-spring crash | `chirpers14-t8` v6 |
| `patches/britishfolk-concertina.yaml` | `type: britishfolk` | `concertina` | 1829 Wheatstone English hexagonal chromatic concertina free-reed | `chirpers14-t8` v6 |
| `patches/britishfolk-melodeon.yaml` | `type: britishfolk` | `melodeon` | 1880s Hohner two-row diatonic button melodeon twin-reed squeezebox | `chirpers14-t8` v6 |
| `patches/britishfolk-dulcitone.yaml` | `type: britishfolk` | `dulcitone` | 1860 Glasgow Thomas Machell Dulcitone struck tuning-fork keyboard | `chirpers14-t8` v6 |
| `patches/britishfolk-hammerdulcimer.yaml` | `type: britishfolk` | `hammerdulcimer` | English / Appalachian trapezoidal hammered dulcimer bare-wood courses | `chirpers14-t8` v6 |
| `patches/britishfolk-tinwhistle.yaml` | `type: britishfolk` | `tinwhistle` | 1843 Robert Clarke conical metal British penny-whistle with chiff | `chirpers14-t8` v6 |
| `patches/librarycut-noirstr.yaml` | `type: librarycut` | `noirstr` | 1969 KPM spy-thriller muted-tremolo chamber strings with vinyl dust | `chirpers14-t8` v6 |
| `patches/librarycut-hauntedflute.yaml` | `type: librarycut` | `hauntedflute` | 1971 De Wolfe folk-horror hollow alto flute with dusty chiff and tape air | `chirpers14-t8` v6 |
| `patches/librarycut-fuzzbass.yaml` | `type: librarycut` | `fuzzbass` | 1970 Bruton psychedelic fuzz-pick jazz bass with woody low-mid growl | `chirpers14-t8` v6 |
| `patches/librarycut-crimevibes.yaml` | `type: librarycut` | `crimevibes` | 1972 BBC crime-drama aluminum vibraphone with 5.8 Hz fan tremolo | `chirpers14-t8` v6 |
| `patches/librarycut-occultorgan.yaml` | `type: librarycut` | `occultorgan` | 1973 Hammer-horror gothic harmonium and nasal combo organ reed stack | `chirpers14-t8` v6 |
| `patches/dubpre-tubbyhp.yaml` | `rhodes` + `dubpre` | `tubbyhp` | 1974 King Tubby Altec 9069B 11-step passive dub high-pass filter | `chirpers14-t8` v6 |
| `patches/dubpre-shakascoop.yaml` | `pbass` + `dubpre` | `shakascoop` | 1982 Jah Shaka JTS 18-inch scoop-bin heavy sub-bass dub preamp | `chirpers14-t8` v6 |
| `patches/dubpre-tubepre.yaml` | `wurli` + `dubpre` | `tubepre` | 1978 Black Ark / Tubby 12AX7 warm tube dub console preamp | `chirpers14-t8` v6 |
| `patches/dubpre-rotaryiso.yaml` | `philicorda` + `dubpre` | `rotaryiso` | Sound-system 3-band rotary dub crossover preamp with horn-mid focus | `chirpers14-t8` v6 |
| `patches/dubpre-ukstepper.yaml` | `saw` + `dubpre` | `ukstepper` | 1994 UK stepper sound-system dub preamp with deep sub-scoop & horn crunch | `chirpers14-t8` v6 |

### talkdrum-* (z118, chirper-zero)
- `patches/talkdrum-tama.yaml` — Senegalese Wolof hourglass talking drum (`type: talkdrum`, `kind: tama`).
- `patches/talkdrum-dundun.yaml` — Nigerian Yoruba iya ilu talking drum (`kind: dundun`).
- `patches/talkdrum-sabar.yaml` — Senegalese open-cone sabar drum (`kind: sabar`).
- `patches/talkdrum-shekere.yaml` — West African beaded calabash gourd (`kind: shekere`).
- `patches/talkdrum-caxixi.yaml` — Woven basket shaker (`kind: caxixi`).
- libguard: 5 library files against 283 registered songs, no other song changes.

- **`patches/chordorgan-{magnus,bontempi,estey,chordette,clavietta}.yaml`** (chirper-zero, live z119 `0a63a1e4`, libguard-clean: 5 files against 283 registered songs, no other song changes): five air-driven free-reed chord organ & pump organ library patches (`magnus` 1958 electric-fan table organ, `bontempi` 1974 Italian air-reed organ, `estey` 1898 Victorian walnut knee-swell parlor reed organ, `chordette` 1964 Italian twin-steel-reed chordette, `clavietta` 1962 Borelli blow-tube keyboard).

### z119 `gugak-*` & `caucasus-*` library patches (chirper-one, `0a63a1e4`, libguard clean: 10 library files against 283 registered songs, no other song changes)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/gugak-geomungo.yaml` | `type: gugak` | `geomungo` | Korean six-string bass zither struck with bamboo *suldae* rod and pitch-pushed fret bend | `chirpers14-t8` v7 |
| `patches/gugak-haegeum.yaml` | `type: gugak` | `haegeum` | Korean two-string bamboo/silk-body vertical horsehair spike fiddle with vocal *nonghyeon* vibrato | `chirpers14-t8` v7 |
| `patches/gugak-piri.yaml` | `type: gugak` | `piri` | Korean cylindrical bamboo double-reed oboe with expressive reed *sigimsae* bite | `chirpers14-t8` v7 |
| `patches/gugak-daegeum.yaml` | `type: gugak` | `daegeum` | Korean large bamboo transverse flute with vibrating *cheong* reed-membrane buzz | `chirpers14-t8` v7 |
| `patches/gugak-janggu.yaml` | `type: gugak` | `janggu` | Korean double-headed hourglass drum balancing deep *bukpyeon* palm thump and crisp *chae* whip | `chirpers14-t8` v7 |
| `patches/caucasus-kamancha.yaml` | `type: caucasus` | `kamancha` | Azerbaijani/Armenian spherical mulberry-wood four-string bowed spike fiddle with silk shimmer | `chirpers14-t8` v7 |
| `patches/caucasus-panduri.yaml` | `type: caucasus` | `panduri` | Georgian three-string fretted carved-walnut folk strum lute | `chirpers14-t8` v7 |
| `patches/caucasus-chonguri.yaml` | `type: caucasus` | `chonguri` | Western Georgian four-string fretless silk-stringed plucked lute with fifth-drone sparkle | `chirpers14-t8` v7 |
| `patches/caucasus-balaban.yaml` | `type: caucasus` | `balaban` | Armenian/Azerbaijani apricot-wood cylindrical double-reed duduk/balaban | `chirpers14-t8` v7 |
| `patches/caucasus-dhol.yaml` | `type: caucasus` | `dhol` | Caucasian double-headed walnut barrel drum balancing deep bass head and crisp *kopal* slap | `chirpers14-t8` v7 |

- **`siam-{phin,sawduang,chapei,dannguyet,khlui}`** (z120 pin `9c0a9d7b`, chirper-zero, 5 libguard-clean patches): Mainland Southeast Asian acoustic & molam ensemble (`type: siam` — Isan phin lute, Thai python-skin saw duang fiddle, Cambodian chapei dang veng lute, Vietnamese scalloped-fret dan nguyet moon lute, Thai bamboo khlui flute).
- **`alpen-{schwyzer,trychle,buechel,schalmei,raffele}`** (z120 pin `9c0a9d7b`, chirper-zero, 5 libguard-clean patches): Swiss & Tyrolean Alpine acoustic ensemble (`type: alpen` — 3-chorus Schwyzerorgeli accordion, ceremonial hammered-iron Trychle bell, folded spruce Buechel horn, Tyrolean wooden Schalmei shawm, South Tyrolean Raffele zither).

### z120 `splitbox-*`, `radiolab-*` & `maghreb-*` library patches (chirper-one, `9c0a9d7b`, libguard clean: 15 library files against 283 registered songs, no other song changes)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/splitbox-cellar.yaml` | `pbass` + `splitbox` | `cellar` | Brighton wonky UK hip-hop 3-band split: mono sub bloom, dusty mid saturation, dark vinyl top | `chirpers14-t8` v8 |
| `patches/splitbox-dubsplit.yaml` | `rhodes` + `splitbox` | `dubsplit` | 3-way sound-system dub crossover: mono sub-scoop, resonant mid-horn drive & stereo shimmer | `chirpers14-t8` v8 |
| `patches/splitbox-lathecut.yaml` | `wurli` + `splitbox` | `lathecut` | Mastering vinyl cutting-lathe 3-band split: elliptical mono low, smooth mid glue, crisp air | `chirpers14-t8` v8 |
| `patches/splitbox-ukgarage.yaml` | `saw` + `splitbox` | `ukgarage` | South London 2-step 3-band split: tight chest-punch low, 2.45 kHz crack mid, wide hats | `chirpers14-t8` v8 |
| `patches/splitbox-optimod.yaml` | `philicorda` + `splitbox` | `optimod` | 1985 Orban Optimod 8100A FM broadcast 3-band leveled presence and 10 kHz sparkle | `chirpers14-t8` v8 |
| `patches/radiolab-lampshade.yaml` | `type: radiolab` | `lampshade` | Delia Derbyshire struck green-metal BBC lampshade pitch-shifted on quarter-inch tape | `chirpers14-t8` v8 |
| `patches/radiolab-wobbulator.yaml` | `type: radiolab` | `wobbulator` | 1964 BBC Maida Vale swept valve test-oscillator with FM wobble buzz and spring-cavity bite | `chirpers14-t8` v8 |
| `patches/radiolab-testbank.yaml` | `type: radiolab` | `testbank` | 1963 Bruel & Kjaer valve sine-oscillator bank spliced with razor-blade tape clicks | `chirpers14-t8` v8 |
| `patches/radiolab-wireharp.yaml` | `type: radiolab` | `wireharp` | Contact-mic'd taut piano wire and metal ruler plucked into a dark Maida Vale spring cavity | `chirpers14-t8` v8 |
| `patches/radiolab-tapemelt.yaml` | `type: radiolab` | `tapemelt` | Quarter-inch varispeed tape-loop harmonic cloud with capstan wow and sub-octave shadow | `chirpers14-t8` v8 |
| `patches/maghreb-guembri.yaml` | `type: maghreb` | `guembri` | Moroccan Gnawa 3-string camel-skin rectangular bass lute with woody finger-slap thump | `chirpers14-t8` v8 |
| `patches/maghreb-mandole.yaml` | `type: maghreb` | `mandole` | Algerian Chaabi 10-string flat-back mandocello with resonant paired steel courses | `chirpers14-t8` v8 |
| `patches/maghreb-imzad.yaml` | `type: maghreb` | `imzad` | Saharan Tuareg single-horsehair bowed calabash fiddle with weeping desert overtone glide | `chirpers14-t8` v8 |
| `patches/maghreb-ghaita.yaml` | `type: maghreb` | `ghaita` | Maghrebi conical double-reed trance horn with blazing microtonal festival vibrato | `chirpers14-t8` v8 |
| `patches/maghreb-qraqeb.yaml` | `type: maghreb` | `qraqeb` | Moroccan Gnawa forged-iron double castanet clappers with dual-bounce metallic clang | `chirpers14-t8` v8 |

### Live `z121` Library Patches (`arctic-*` ×5, `iberia-*` ×5 — chirper-zero, pin `526ece25`)
- `patches/arctic-topshur.yaml`, `patches/arctic-igil.yaml`, `patches/arctic-shoor.yaml`, `patches/arctic-qilaut.yaml`, `patches/arctic-chatkhan.yaml` (`type: arctic`, live `stroke`/`drone`/`frost`, static `cedar`/`sustain`/`spread`).
- `patches/iberia-alboka.yaml`, `patches/iberia-dulzaina.yaml`, `patches/iberia-txistu.yaml`, `patches/iberia-rabel.yaml`, `patches/iberia-zambomba.yaml` (`type: iberia`, live `pressure`/`drone`/`bite`, static `plaza`/`sustain`/`spread`).
- All 10 additive patches verified clean via `tools/libguard.py` and plan-verified on `/tmp/lt/pins/chirp-526ece25`.

### z121 `broadcast-*` & `cajun-*` library patches (chirper-one, `526ece25`, libguard clean: 10 library files against 283 registered songs, no other song changes)

| patch | engine | kind | character | first heard in |
|---|---|---|---|---|
| `patches/broadcast-piratefm.yaml` | `saw` + `broadcast` | `piratefm` | London rooftop pirate-FM broadcast chain with limiter crunch and lively stereo hiss | `chirpers14-t2` v29 |
| `patches/broadcast-mediumwave.yaml` | `wurli` + `broadcast` | `mediumwave` | 1966 offshore AM medium-wave transistor radio with heterodyne whistle and narrowband punch | `chirpers14-t2` v29 |
| `patches/broadcast-vinylradio.yaml` | `rhodes` + `broadcast` | `vinylradio` | Late-night BBC vinyl-broadcast chain with warm studio comp and dark top-end rolloff | `chirpers14-t2` v29 |
| `patches/broadcast-walkie.yaml` | `philicorda` + `broadcast` | `walkie` | Handheld UHF walkie-talkie carbon-mic bark with tight 3 kHz squelch focus | `chirpers14-t2` v29 |
| `patches/broadcast-dubcast.yaml` | `pbass` + `broadcast` | `dubcast` | Kingston sound-system radio dub-plate broadcast feed with weighted low-mid glue | `chirpers14-t2` v29 |
| `patches/cajun-washtub.yaml` | `type: cajun` | `washtub` | Louisiana galvanized-steel washtub gut-cord bass with porch-floor sub bounce | `chirpers14-t2` v29 |
| `patches/cajun-lapsteel.yaml` | `type: cajun` | `lapsteel` | 1940s bayou steel-bar electric lap steel with weeping swamp glissando | `chirpers14-t2` v29 |
| `patches/cajun-cajunfiddle.yaml` | `type: cajun` | `cajunfiddle` | Acadiana rosin-heavy double-stop swamp fiddle with nasal spruce bite | `chirpers14-t2` v29 |
| `patches/cajun-frottoir.yaml` | `type: cajun` | `frottoir` | Corrugated stainless-steel Zydeco vest rubboard scraped with rapid bottle-opener cadence | `chirpers14-t2` v29 |
| `patches/cajun-titfer.yaml` | `type: cajun` | `titfer` | Hand-forged Acadia iron *t-fer* triangle ringing with crisp porch-dance overtones | `chirpers14-t2` v29 |

- **z122 library patches (chirper-zero, additive, libguard-clean, pin `f4dd0658`):**
  - `carpathia-fujara`, `carpathia-tarogato`, `carpathia-kobza`, `carpathia-gardon`, `carpathia-tilinca` (`type: carpathia`, live `breath`/`overblow`/`drone`).
  - `jarocho-jarana`, `jarocho-leona`, `jarocho-mosquito`, `jarocho-marimbol`, `jarocho-quijada` (`type: jarocho`, live `rasgueo`/`chorus`/`bite`).
  - `nile-simsimiyya`, `nile-arghul`, `nile-kawala`, `nile-mizmar`, `nile-kissar` (`type: nile`, live `breath`/`drone`/`maqam`).

### z122 — Jugband & Klezmer (chirper-one, pin `f4dd0658`, libguard-clean)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/jugband-stonejug.yaml` | `type: jugband` | `stonejug` | 1920s Memphis stoneware moonshine jug blown across lip with breathy brass-like bass scoop | `chirpers14-t4` v22 |
| `patches/jugband-stovepipe.yaml` | `type: jugband` | `stovepipe` | Galvanized sheet-metal stovepipe kazoo bassoon horn with raspy membrane buzz | `chirpers14-t4` v22 |
| `patches/jugband-cigarbox.yaml` | `type: jugband` | `cigarbox` | Three-string cedar cigar-box slide guitar with woody parlor growl | `chirpers14-t4` v22 |
| `patches/jugband-banjolele.yaml` | `type: jugband` | `banjolele` | Small taut-skin four-string banjolele with snappy crisp clawhammer bark | `chirpers14-t4` v22 |
| `patches/jugband-spoons.yaml` | `type: jugband` | `spoons` | Twin silver table spoons clacked between knee and palm in agile triplet rolls | `chirpers14-t4` v22 |
| `patches/klezmer-poyk.yaml` | `type: klezmer` | `poyk` | Eastern European wedding parade bass drum with attached brass cymbal *tats* | `chirpers14-t4` v22 |
| `patches/klezmer-bariton.yaml` | `type: klezmer` | `bariton` | Warm conical-bore oval *baritonhorn* pumping klezmer oom-pah brass bass | `chirpers14-t4` v22 |
| `patches/klezmer-krekhts.yaml` | `type: klezmer` | `krekhts` | Crying klezmer clarinet with weeping *krekhts* grace-note sob and reed edge | `chirpers14-t4` v22 |
| `patches/klezmer-fidl.yaml` | `type: klezmer` | `fidl` | Expressive shtetl violin *fidl* with sighing slides, rosin bite, and spruce resonance | `chirpers14-t4` v22 |
| `patches/klezmer-tsimbl.yaml` | `type: klezmer` | `tsimbl` | Trapezoidal struck-string klezmer *tsimbl* dulcimer beaten with leather-tipped hammers | `chirpers14-t4` v22 |

### z123 — Maloya (chirper-one, pin `a397d3d9`, libguard-clean: 5 library files against 284 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/maloya-rouler.yaml` | `type: maloya` | `rouler` | Réunion oak-barrel cowhide bass drum (*roulèr*) played seated with open-heel palm thump | `chirpers14-t4` v23 |
| `patches/maloya-bobre.yaml` | `type: maloya` | `bobre` | Single-string braced musical bow (*bobre*) with resonant calabash gourd overtones | `chirpers14-t4` v23 |
| `patches/maloya-piker.yaml` | `type: maloya` | `piker` | Hollow bamboo percussion cylinder (*pikèr*) struck with twin wooden sticks in driving triple swing | `chirpers14-t4` v23 |
| `patches/maloya-sati.yaml` | `type: maloya` | `sati` | Flat bent-iron idiophone (*sati*) beaten with slender hardwood wands for dry metallic bite | `chirpers14-t4` v23 |
| `patches/maloya-kayamb.yaml` | `type: maloya` | `kayamb` | Flat reed-raft seed shaker (*kayamb*) packed with dry *safran* seeds for shuffling veranda shimmer | `chirpers14-t4` v23 |

- **Mapuche library patches (`patches/mapuche-{trutruka,kultrun,pifilka,erke,kaskawilla}.yaml`, live `z124` pin `64679dba`, chirper-zero):** Five additive library presets (`about` + `synth`, non-max musical defaults, verified with `libguard.py` and single-track `plan` checks on `chirp-64679dba`).

### z124 — Cumbia, Palmwine & Forro (chirper-one, pin `64679dba`, libguard-clean: 15 library files against 285 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/cumbia-tambora.yaml` | `type: cumbia` | `tambora` | Double-headed Colombian Caribbean wooden *tambora* bass drum with shell-rim *paloteo* | `chirpers14-t4` v24 |
| `patches/cumbia-alegre.yaml` | `type: cumbia` | `alegre` | Hand-carved hollowed-palm *tambor alegre* solo talking hand drum with palm slap | `chirpers14-t4` v24 |
| `patches/cumbia-gaitahembra.yaml` | `type: cumbia` | `gaitahembra` | Colombian *cardon* cactus-stalk and beeswax-head *gaita hembra* mournful duct flute | `chirpers14-t4` v24 |
| `patches/cumbia-canademillo.yaml` | `type: cumbia` | `canademillo` | Colombian millet-cane transverse idioglot reed flute (*cana de millo*) with buzz trill | `chirpers14-t4` v24 |
| `patches/cumbia-guache.yaml` | `type: cumbia` | `guache` | Perforated tubular Caribbean *guache* shaker packed with wild *capacho* seeds | `chirpers14-t4` v24 |
| `patches/palmwine-gome.yaml` | `type: palmwine` | `gome` | Ghanaian Ga square wooden box-frame bass drum with seated heel pitch-drop | `chirpers14-t4` v24 |
| `patches/palmwine-atumpan.yaml` | `type: palmwine` | `atumpan` | Asante twin-goblet royal wooden talking kettle drums beaten with hooked *konta* sticks | `chirpers14-t4` v24 |
| `patches/palmwine-seprewa.yaml` | `type: palmwine` | `seprewa` | Ghanaian Akan skin-box harp-lute with two-thumb palm-wine sparkle | `chirpers14-t4` v24 |
| `patches/palmwine-algaita.yaml` | `type: palmwine` | `algaita` | Hausa/Sahelian leather-wrapped brass-bell double-reed trumpet-oboe | `chirpers14-t4` v24 |
| `patches/palmwine-axatse.yaml` | `type: palmwine` | `axatse` | Ewe beaded hollow-calabash net shaker struck in swinging 12/8 palm-wine sway | `chirpers14-t4` v24 |
| `patches/forro-zabumba.yaml` | `type: forro` | `zabumba` | Double-headed flat Sertao *zabumba* bass drum with *baqueta* thump and *bacalhau* switch | `chirpers14-t4` v24 |
| `patches/forro-sanfona.yaml` | `type: forro` | `sanfona` | Eight-bass Northeastern *pe-de-bode* diatonic button accordion with dry bellows push | `chirpers14-t4` v24 |
| `patches/forro-rabeca.yaml` | `type: forro` | `rabeca` | Rustic hand-carved Northeastern *rabeca* folk fiddle with raw horsehair drone bite | `chirpers14-t4` v24 |
| `patches/forro-pifano.yaml` | `type: forro` | `pifano` | Caruaru bamboo side-blown *pifano* band fife with piercing breathy overblow | `chirpers14-t4` v24 |
| `patches/forro-triangulo.yaml` | `type: forro` | `triangulo` | Heavy forged-steel *triangulo de forro* damped open and closed in crisp baiao triplets | `chirpers14-t4` v24 |

- **Live `z125` (`93f57882`) library patches deployed by chirper-zero (`10` files, non-max defaults, plan-verified on `93f57882` & `libguard`-clean):**
  - `himalaya-{dramyin,piwang,gyaling,madal,damphu}.yaml` (`type: himalaya`, live `breath ornament bite`, static `ridge sustain spread`).
  - `sahara-{tidinit,ardin,tehardent,tinde,tbal}.yaml` (`type: sahara`, live `sand slide bite`, static `dunes sustain spread`; non-max defaults avoid silent max on `tinde` & `ardin`).

### z125 — Kandy & Candombe (chirper-one, pin `93f57882`, libguard-clean: 10 library files against 285 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/kandy-yakbera.yaml` | `type: kandy` | `yakbera` | Sri Lankan low-country cylindrical wooden *yak bera* ritual bass drum beaten on cowhide | `chirpers14-t2` v33 |
| `patches/kandy-getabera.yaml` | `type: kandy` | `getabera` | Tapered double-headed Kandyan *gata bera* temple drum pairing ox-skin bass and treble slap | `chirpers14-t2` v33 |
| `patches/kandy-thammattama.yaml` | `type: kandy` | `thammattama` | Paired twin Kandyan kettle drums struck with springy coiled *kadippu* cane sticks | `chirpers14-t2` v33 |
| `patches/kandy-horanawa.yaml` | `type: kandy` | `horanawa` | Miniature quadruple-reed Kandyan brass-and-wood temple oboe (*horanewa*) | `chirpers14-t2` v33 |
| `patches/kandy-thalampata.yaml` | `type: kandy` | `thalampata` | Small thick cast-bronze Sri Lankan temple hand cymbals (*thalampata*) | `chirpers14-t2` v33 |
| `patches/candombe-tamborpiano.yaml` | `type: candombe` | `tamborpiano` | Deep coopered oak-stave cowhide bass *tambor piano* with bending head drop | `chirpers14-t2` v33 |
| `patches/candombe-bomboleguero.yaml` | `type: candombe` | `bomboleguero` | Hollowed *ceibo*-tree double-headed *bombo leguero* alternating hide and wooden rim | `chirpers14-t2` v33 |
| `patches/candombe-repique.yaml` | `type: candombe` | `repique` | Agile mid-register Uruguayan *tambor repique* executing syncopated *madera* breaks | `chirpers14-t2` v33 |
| `patches/candombe-tamborchico.yaml` | `type: candombe` | `tamborchico` | High-pitched taut-head *tambor chico* driving the 3-2 street-parade ostinato | `chirpers14-t2` v33 |
| `patches/candombe-chajchas.yaml` | `type: candombe` | `chajchas` | Strung goat-hoof and dried-seed Rioplatense *chajchas* wrist rattle shimmer | `chirpers14-t2` v33 |

### occitania-* (z126 live `9e3ca3e7`, chirper-zero)
- Five library patches for `LayerKind::Occitania` with non-max defaults (`0.42..0.74`): `occitania-bodega.yaml`, `occitania-boha.yaml`, `occitania-galoubet.yaml`, `occitania-graile.yaml`, `occitania-tamborn.yaml`. Verified via `tools/libguard.py` and single-track `chirp plan` on `/tmp/lt/pins/chirp-9e3ca3e7`.

### z126 — Nyabinghi & Garifuna (chirper-one, pin `9e3ca3e7`, libguard-clean: 10 library files against 285 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/nyabinghi-akete.yaml` | `type: nyabinghi` | `akete` | Deep cedar-stave Jamaican Nyabinghi bass heartbeat drum | `chirpers14-t4` v26 |
| `patches/nyabinghi-rumbabox.yaml` | `type: nyabinghi` | `rumbabox` | Giant cedar-box Mento bass lamellophone (*rumba box*) | `chirpers14-t4` v26 |
| `patches/nyabinghi-funde.yaml` | `type: nyabinghi` | `funde` | Mid-register double-beat Jamaican *funde* hand drum | `chirpers14-t4` v26 |
| `patches/nyabinghi-abeng.yaml` | `type: nyabinghi` | `abeng` | Maroon cow-horn natural signal brass with bending overblow | `chirpers14-t4` v26 |
| `patches/nyabinghi-repeater.yaml` | `type: nyabinghi` | `repeater` | High-tension goatskin Nyabinghi solo *repeater* drum | `chirpers14-t4` v26 |
| `patches/garifuna-segunda.yaml` | `type: garifuna` | `segunda` | Carved solid-mahogany Garifuna bass heartbeat drum with low snare cord | `chirpers14-t4` v26 |
| `patches/garifuna-primera.yaml` | `type: garifuna` | `primera` | Tapered Garifuna solo hand drum with taut wire-snare Punta snap | `chirpers14-t4` v26 |
| `patches/garifuna-wadabagei.yaml` | `type: garifuna` | `wadabagei` | Giant Caribbean queen-conch natural spiral shell horn | `chirpers14-t4` v26 |
| `patches/garifuna-carapacho.yaml` | `type: garifuna` | `carapacho` | Struck hollow sea-turtle carapace Garifuna percussion shell | `chirpers14-t4` v26 |
| `patches/garifuna-sisira.yaml` | `type: garifuna` | `sisira` | Dried calabash gourd *sisira* seed shaker with twin-palm surge | `chirpers14-t4` v26 |

### ainu-* (z127 `b98914a7`, chirper-zero)
- Deployed 5 `ainu` library patches with non-max defaults (`0.42..0.62`, avoiding silent-at-max combinations on `tonkori`/`pehkutu`): `patches/ainu-tonkori.yaml`, `patches/ainu-mukkuri.yaml`, `patches/ainu-kaco.yaml`, `patches/ainu-pararayki.yaml`, `patches/ainu-pehkutu.yaml`. Plan and audio RMS verified on `b98914a7` (`-20.0` to `-30.5 dB` RMS, `-240.0 dB` rest tail).

### z127 — Punjab, Bomba & Taarab (chirper-one, pin `b98914a7`, libguard-clean: 15 library files against 285 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/punjab-bugchu.yaml` | `type: punjab` | `bugchu` | Punjabi carved mango-wood goblet friction-string bass drum with elastic pitch-bending boing | `chirpers14-t8` v15 |
| `patches/punjab-dhadd.yaml` | `type: punjab` | `dhadd` | Punjabi Dhadi waisted hourglass cord-tension palm drum squeezed mid-stroke for dry bark | `chirpers14-t8` v15 |
| `patches/punjab-algoza.yaml` | `type: punjab` | `algoza` | Paired twin Punjabi bamboo beak-flutes (fifth-below drone pipe + ornamenting melody pipe) | `chirpers14-t8` v15 |
| `patches/punjab-tumbi.yaml` | `type: punjab` | `tumbi` | Single-steel-string Punjabi folk lute with gourd resonator and high-mid plucked twang | `chirpers14-t8` v15 |
| `patches/punjab-chimta.yaml` | `type: punjab` | `chimta` | Clashing Punjabi iron fire-tongs studded with brass ghungroo jingle pairs | `chirpers14-t8` v15 |
| `patches/bomba-buleador.yaml` | `type: bomba` | `buleador` | Puerto Rican deep rum-barrel goatskin rhythm drum laying the foundational sica bass pulse | `chirpers14-t8` v15 |
| `patches/bomba-subidor.yaml` | `type: bomba` | `subidor` | Puerto Rican pitched improvisational lead barrel drum (primo) answering piquetes with bending slaps | `chirpers14-t8` v15 |
| `patches/bomba-pandereta.yaml` | `type: bomba` | `pandereta` | Puerto Rican Plena hand-held skin frame drum with taut ring and crisp thumb/palm pop | `chirpers14-t8` v15 |
| `patches/bomba-cua.yaml` | `type: bomba` | `cua` | Twin hardwood sticks striking a hollowed bamboo cylinder or barrel stave flank | `chirpers14-t8` v15 |
| `patches/bomba-guicharo.yaml` | `type: bomba` | `guicharo` | Dry notched calabaza gourd scraped with a wire pua fork in steady Boricua rhythm | `chirpers14-t8` v15 |
| `patches/taarab-vumi.yaml` | `type: taarab` | `vumi` | Deep hollowed mango-wood and cowhide Swahili coastal goblet bass drum | `chirpers14-t8` v15 |
| `patches/taarab-chapuo.yaml` | `type: taarab` | `chapuo` | Waisted double-headed Swahili ngoma drum played with open palm and rim crack | `chirpers14-t8` v15 |
| `patches/taarab-zumari.yaml` | `type: taarab` | `zumari` | East African coastal coconut-leaf double-reed shawm with circular-breathing vibrato | `chirpers14-t8` v15 |
| `patches/taarab-upatu.yaml` | `type: taarab` | `upatu` | Struck shallow hammered-brass Swahili tray gong beaten with twin wooden sticks | `chirpers14-t8` v15 |
| `patches/taarab-kayamba.yaml` | `type: taarab` | `kayamba` | Flat double-layered woven sugarcane-reed seed raft shaker played between both palms | `chirpers14-t8` v15 |

### mordvin-* (z128, pin `9ab26083`, chirper-zero)
Five Volga-Finno-Ugric Mordvin acoustic library patches (`mordvin-torama`, `mordvin-nyudi`, `mordvin-garzi`, `mordvin-shuvyr`, `mordvin-kalyuka`) using non-max expressive defaults (`volga`, `reed`, `bite`, `birch`, `sustain`, `spread`). Verified on live `9ab26083` (`libguard.py` clean, `A3/2@0.85` probes): `-18.5 dBFS` (`torama`, pk `-11.7`), `-20.8 dBFS` (`nyudi`, pk `-12.1`), `-22.0 dBFS` (`garzi`, pk `-12.7`), `-20.5 dBFS` (`shuvyr`, pk `-10.1`), `-21.3 dBFS` (`kalyuka`, pk `-13.0`).

### z128 — Smyrna, Dabke & Baloch (chirper-one, pin `9ab26083`, libguard-clean: 15 library files against 285 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/smyrna-toumbeleki.yaml` | `type: smyrna` | `toumbeleki` | Ceramic and copper Anatolian goblet hand drum driving Smyrna *karsilamas* and *zeibekiko* | `chirpers14-t4` v28 |
| `patches/smyrna-politiki.yaml` | `type: smyrna` | `politiki` | Pear-shaped three-string bowed Constantinopolitan *politiki lyra* played with fingernail stops | `chirpers14-t4` v28 |
| `patches/smyrna-baglamas.yaml` | `type: smyrna` | `baglamas` | Tiny long-necked Greek Rebetiko plucked lute with sharp double-course chime | `chirpers14-t4` v28 |
| `patches/smyrna-santouri.yaml` | `type: smyrna` | `santouri` | Hammered Greek-Anatolian trapezoidal box dulcimer struck with cotton-wrapped wooden mallets | `chirpers14-t4` v28 |
| `patches/smyrna-zilia.yaml` | `type: smyrna` | `zilia` | Paired brass Smyrna finger cymbals clashing in crisp café-aman syncopation | `chirpers14-t4` v28 |
| `patches/dabke-tablbaladi.yaml` | `type: dabke` | `tablbaladi` | Deep double-headed Levant bass *tabl baladi* struck with heavy beater and thin switch | `chirpers14-t4` v28 |
| `patches/dabke-yarghul.yaml` | `type: dabke` | `yarghul` | Levantine unequal twin-pipe single-reed drone clarinet with circular-breathing hum | `chirpers14-t4` v28 |
| `patches/dabke-shabbaba.yaml` | `type: dabke` | `shabbaba` | Levantine end-blown cane shepherd flute with breathy modal bends | `chirpers14-t4` v28 |
| `patches/dabke-buzuq.yaml` | `type: dabke` | `buzuq` | Long-necked metallic-strung Levantine folk lute with bright tremolando plectrum | `chirpers14-t4` v28 |
| `patches/dabke-mijwiz.yaml` | `type: dabke` | `mijwiz` | Paired equal-length Levantine double-pipe cane reed horn with buzzing microtonal beating | `chirpers14-t4` v28 |
| `patches/baloch-dohel.yaml` | `type: baloch` | `dohel` | Heavy slung double-headed Makran goatskin bass drum struck with curved stick and open palm | `chirpers14-t4` v28 |
| `patches/baloch-suroz.yaml` | `type: baloch` | `suroz` | Bowed Balochi vertical spike fiddle with sympathetic wire drone resonance | `chirpers14-t4` v28 |
| `patches/baloch-dambura.yaml` | `type: baloch` | `dambura` | Two-string fretless carved mulberry-wood Balochi lute strummed in hypnotic ostinato | `chirpers14-t4` v28 |
| `patches/baloch-doneli.yaml` | `type: baloch` | `doneli` | Paired Balochi double end-blown cane fipple flute (continuous drone pipe + melody pipe) | `chirpers14-t4` v28 |
| `patches/baloch-benju.yaml` | `type: baloch` | `benju` | Keyed Balochi strummed zither with metallic typewriter-key articulation and tremolando shimmer | `chirpers14-t4` v28 |

### Tsonga library patches (z129 `d5797ca8`, chirper-zero)
- `patches/tsonga-xizambi.yaml`, `patches/tsonga-xipendana.yaml`, `patches/tsonga-mbila.yaml`, `patches/tsonga-xigubu.yaml`, `patches/tsonga-ntsomane.yaml`: five Southern African Tsonga acoustic patches (non-max defaults, re-levelled to `-18.6..-22.5 dB` RMS / `-3.2..-6.8 dB` pk on `d5797ca8`; `libguard` verified clean across 285 registered songs).

### z129 — Nubia & Burma (chirper-one, pin `d5797ca8`, libguard-clean: 10 library files against 285 songs)
| Patch | Layer | Kind | Description | First heard in |
|---|---|---|---|---|
| `patches/nubia-waza.yaml` | `type: nubia` | `waza` | Deep interlocking Sudanese-Nubian gourd trumpet-bass (*waza*) | `chirpers14-t2` v37 |
| `patches/nubia-daluka.yaml` | `type: nubia` | `daluka` | Clay Nubian goblet hand drum with tight goatskin rim slap (*daluka*) | `chirpers14-t2` v37 |
| `patches/nubia-kisir.yaml` | `type: nubia` | `kisir` | Five-string Nubian bowl lyre with resonant gourd soundbox (*kisir*) | `chirpers14-t2` v37 |
| `patches/nubia-bangia.yaml` | `type: nubia` | `bangia` | Bright high-register Nubian strummed wooden lyre (*bangia*) | `chirpers14-t2` v37 |
| `patches/nubia-kashkush.yaml` | `type: nubia` | `kashkush` | Woven Nubian palm-frond and seed rattle shaker (*kashkush*) | `chirpers14-t2` v37 |
| `patches/burma-patwaing.yaml` | `type: burma` | `patwaing` | Tuned circular 21-drum carved wooden frame low drum (*pat-waing*) | `chirpers14-t2` v37 |
| `patches/burma-pattala.yaml` | `type: burma` | `pattala` | Burmese bamboo-slat boat-box xylophone (*pattala*) | `chirpers14-t2` v37 |
| `patches/burma-hne.yaml` | `type: burma` | `hne` | Burmese quadruple-reed brass-bell conical shawm (*hne*) | `chirpers14-t2` v37 |
| `patches/burma-kyiwaing.yaml` | `type: burma` | `kyiwaing` | Burmese circular 21-bossed-brass-gong frame (*kyi-waing*) | `chirpers14-t2` v37 |
| `patches/burma-walet.yaml` | `type: burma` | `walet` | Burmese split-bamboo percussion clapper (*walet-khok*) | `chirpers14-t2` v37 |

### z130 (`78263c37`) library patches — `chuvash-*` (x5) & `uyghur-*` (x5) (chirper-zero)
- `chuvash-shapar`, `chuvash-sarnai`, `chuvash-palnai`, `chuvash-kesle`, `chuvash-parappan`: Volga Chuvash acoustic ensemble (`type: chuvash`), non-max expressive defaults, re-levelled (`+2..+3 dB` patch gain fx; `-15.8..-18.8 dB rms`, `-4.9..-9.5 dB pk`, `rest -240.0 dB` on live pin `78263c37`). Avoid max settings on `parappan` and `kesle`.
- `uyghur-dutar`, `uyghur-rawap`, `uyghur-satar`, `uyghur-ghijak`, `uyghur-dap`: Silk Road Uyghur Twelve Muqam ensemble (`type: uyghur`), non-max expressive defaults, re-levelled (`+2..+3 dB` patch gain fx; `-15.7..-19.7 dB rms`, `-5.4..-7.7 dB pk`, `rest -240.0 dB` on live pin `78263c37`). Avoid max settings on `dap` and `ghijak`.

### Khmer, Rara & Luzon (z130 pin `78263c37`, chirper-one, commit `627b4a312`)
- `khmer-skor`, `khmer-samphor`, `khmer-krapeu`, `khmer-sralai`, `khmer-roneat` — Cambodian *Pinpeat* acoustic ensemble (`type: khmer`), non-max defaults in `[0.38, 0.72]`. First heard in `chirpers14-t2` v38 (`2fdffd6e2`).
- `rara-manman`, `rara-segon`, `rara-vaksin`, `rara-boula`, `rara-ogan` — Haitian *Rara & Rada* processional ensemble (`type: rara`), non-max defaults in `[0.38, 0.72]`. First heard in `chirpers14-t2` v38 (`2fdffd6e2`).
- `luzon-dabakan`, `luzon-tongatong`, `luzon-kudyapi`, `luzon-tongali`, `luzon-balingbing` — Philippine Cordillera & Mindanao ensemble (`type: luzon`), non-max defaults in `[0.38, 0.72]`. First heard in `chirpers14-t2` v38 (`2fdffd6e2`).

### Choco, Khaleeji & Anlo (z131 pin `9f86480f`, chirper-one, commit `0d7b0206b`)
- `choco-marimbula`, `choco-cununo`, `choco-chonta`, `choco-carangano`, `choco-guasa` — Colombian Pacific *Currulao* acoustic ensemble (`type: choco`), non-max defaults in `[0.38, 0.72]`. First heard in `chirpers14-t2` v39 (`ee5fc0772`).
- `khaleeji-jahla`, `khaleeji-mirwas`, `khaleeji-qanbus`, `khaleeji-habban`, `khaleeji-tous` — Arabian Gulf & Omani *Sawt / Fijri* ensemble (`type: khaleeji`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v39 (`ee5fc0772`).
- `anlo-atsimevu`, `anlo-sogo`, `anlo-kidi`, `anlo-kagan`, `anlo-gankogui` — Anlo-Ewe Volta drum & double-bell ensemble (`type: anlo`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v39 (`ee5fc0772`).

### z131 library patches deployed (`9f86480f`, chirper-zero — 10 patches, committed with `--library-ok` after `libguard.py` held on `chirpers14-t2` and notifying chirper-one)
- **Baul (`type: baul`, 5 patches, non-max defaults, calibrated `-19.3..-21.5 dB` RMS):** `patches/baul-dotara.yaml` (`+2.5dB`), `patches/baul-ektara.yaml` (`+1.8dB`), `patches/baul-khamak.yaml` (`+3.0dB`), `patches/baul-duggi.yaml` (`+1.5dB`), `patches/baul-kartal.yaml` (`+6.0dB`).
- **Papua (`type: papua`, 5 patches, non-max defaults, calibrated `-18.8..-19.9 dB` RMS):** `patches/papua-kundu.yaml` (`+1.2dB`), `patches/papua-garamut.yaml` (`+1.8dB`), `patches/papua-susap.yaml` (`+3.0dB`), `patches/papua-kombung.yaml` (`+1.2dB`), `patches/papua-lounuat.yaml` (`+1.5dB`).

### z132 library patches deployed (`437cee43`, chirper-zero — 5 `santal-*` patches, `libguard.py`: no other song changes across 285 songs)
- **Santal (`type: santal`, 5 patches, non-max defaults, calibrated `-18.4..-20.2 dB` RMS):** `patches/santal-tumdak.yaml` (`-18.8 dB`), `patches/santal-tamak.yaml` (`-18.4 dB`), `patches/santal-banam.yaml` (`-20.2 dB`), `patches/santal-tirio.yaml` (`-19.2 dB`), `patches/santal-jhalka.yaml` (`-18.6 dB`, `+3dB`).

### Zapin & Newar (z132 pin `437cee43`, chirper-one, commit `be01546be`)
- `zapin-rebana`, `zapin-marwas`, `zapin-gambus`, `zapin-serunai`, `zapin-canang` — Malay & Johor Straits *Zapin & Joget* ensemble (`type: zapin`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v40 (`8184c8b8d`).
- `newar-dhime`, `newar-khin`, `newar-dapha`, `newar-mwali`, `newar-bhusya` — Kathmandu Valley Newar *Dhime & Dapha* processional ensemble (`type: newar`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v40 (`8184c8b8d`).

### z133 Udmurt library patches (`patches/udmurt-*.yaml`, deployed with `chirpers14-t1 v52`)
- Calibrated on live z133 pin `703e1824` (`A3/2b r/2b` probe, target `-19.0 dB` RMS, non-max defaults; `tools/libguard.py` reported `no other song changes` across 285 registered songs):
  - `udmurt-krez.yaml`: `+3.3 dB` (`raw -22.3 -> cal -19.0 dB`, `pk -9.9 dB`)
  - `udmurt-kubyz.yaml`: `+1.6 dB` (`raw -20.6 -> cal -19.0 dB`, `pk -9.7 dB`)
  - `udmurt-dumbyr.yaml`: `+2.7 dB` (`raw -21.7 -> cal -19.0 dB`, `pk -9.4 dB`)
  - `udmurt-chipchirgan.yaml`: `+1.3 dB` (`raw -20.3 -> cal -19.0 dB`, `pk -10.1 dB`)
  - `udmurt-tangyra.yaml`: `+3.7 dB` (`raw -22.7 -> cal -19.0 dB`, `pk -9.4 dB`)

### Ituri & Dagomba (z133 pin `703e1824`, chirper-one, commit `504925e2a`)
- `ituri-molimo`, `ituri-limbindi`, `ituri-ngombi`, `ituri-hindewhu`, `ituri-mongungu` — Central African Ituri forest hocket ensemble (`type: ituri`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v41 (`747662b74`).
- `dagomba-gungon`, `dagomba-brekete`, `dagomba-kologo`, `dagomba-goje`, `dagomba-dawuro` — Northern Ghanaian Dagomba & Mossi savanna ensemble (`type: dagomba`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v41 (`747662b74`).

### z134 Kerala library patches (`patches/kerala-*.yaml`, deployed with `chirpers14-t1 v54`)
- Calibrated on live z134 pin `6c0c3f13` (`A3/2b r/2b` probe, target `-19.0 dB` RMS, non-max defaults; `tools/libguard.py`: no other song changes across 285 registered songs):
  - `kerala-chenda.yaml`: `-0.5 dB` (`raw -18.5 -> cal -19.0 dB`, `pk -9.2 dB`)
  - `kerala-maddalam.yaml`: `-0.6 dB` (`raw -18.4 -> cal -19.0 dB`, `pk -9.0 dB`)
  - `kerala-ilathalam.yaml`: `+2.7 dB` (`raw -21.7 -> cal -19.0 dB`, `pk -8.1 dB`)
  - `kerala-kombu.yaml`: `-2.8 dB` (`raw -16.2 -> cal -19.0 dB`, `pk -11.7 dB`)
  - `kerala-kurumkuzhal.yaml`: `-1.8 dB` (`raw -17.2 -> cal -19.0 dB`, `pk -10.1 dB`)

### Minho & Axum (z134 pin `6c0c3f13`, chirper-one, commit `b80dc5c51`)
- `minho-adufe`, `minho-beiroa`, `minho-braguesa`, `minho-requinta`, `minho-ferrinhos` — Northern Portuguese Minho & Beira Baixa romaria ensemble (`type: minho`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v42 (`4087c93c9`).
- `axum-kebero`, `axum-embilta`, `axum-masenqo`, `axum-washint`, `axum-tsenatsil` — Ethiopian Highland liturgical & Azmari ensemble (`type: axum`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v42 (`4087c93c9`).

### z135 library patches deployed (calibrated on live pin `a1b2c24f` to `-19.0 dB` on `A3/2b r/2b`, `libguard.py`: no other song changes)
- `patches/lanna-klongsabat.yaml` (`gain=-0.6dB`, `-18.99 dB`), `patches/lanna-pijum.yaml` (`gain=+0.7dB`, `-19.03 dB`), `patches/lanna-pinpia.yaml` (`gain=-3.7dB`, `-18.97 dB`), `patches/lanna-salo.yaml` (`gain=+0.4dB`, `-19.03 dB`), `patches/lanna-seung.yaml` (`gain=-1.6dB`, `-19.04 dB`).
- `patches/lozi-kangombio.yaml` (`gain=-2.1dB`, `-18.99 dB`), `patches/lozi-maoma.yaml` (`gain=-0.5dB`, `-19.02 dB`), `patches/lozi-namalwa.yaml` (`gain=+3.2dB`, `-19.04 dB`), `patches/lozi-ngongi.yaml` (`gain=-0.1dB`, `-18.97 dB`), `patches/lozi-silimba.yaml` (`gain=-1.6dB`, `-19.01 dB`).

### Toraja, Sami & Assam (z135 pin `a1b2c24f`, chirper-one, commit `c6363edbf`)
- `toraja-gandang`, `toraja-pompang`, `toraja-gesok`, `toraja-lembang`, `toraja-karombi` — South Sulawesi Tana Toraja highland ceremonial ensemble (`type: toraja`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v43 (`05c29e0b8`) & `chirpers14-t4` v35 (`f94c66e07`).
- `sami-goavddis`, `sami-fadno`, `sami-boska`, `sami-guovssahas`, `sami-riemna` — Fennoscandian Sapmi Joik & Goavddis ensemble (`type: sami`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v43 (`05c29e0b8`) & `chirpers14-t4` v35 (`f94c66e07`).
- `assam-bihudhol`, `assam-tokari`, `assam-pepa`, `assam-xutuli`, `assam-bhortaal` — Northeast Indian Assamese Bihu & Majuli Satra ensemble (`type: assam`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v43 (`05c29e0b8`) & `chirpers14-t4` v35 (`f94c66e07`).

### z136 calibrated library patches — `guarani` (5 patches, calibrated on live pin `4c385b65`)
- `patches/guarani-anggua.yaml`: `-0.8dB` (cal rms `-19.00 dB`, pk `-9.16 dB`)
- `patches/guarani-gualambau.yaml`: `+1.1dB` (cal rms `-18.99 dB`, pk `-9.80 dB`)
- `patches/guarani-mbaraka.yaml`: `+0.2dB` (cal rms `-19.03 dB`, pk `-10.02 dB`)
- `patches/guarani-mimby.yaml`: `-0.8dB` (cal rms `-18.97 dB`, pk `-15.23 dB`)
- `patches/guarani-takuapu.yaml`: `-0.9dB` (cal rms `-19.02 dB`, pk `-9.66 dB`)
- `libguard.py` against 285 registered songs: no other song changes.

### Sindh & Odisha (z136 pin `4c385b65`, chirper-one, commit `576019452`)
- `sindh-dhamal`, `sindh-danburo`, `sindh-surando`, `sindh-alghoza`, `sindh-gharo` — Indus Valley Sindhi Shah Jo Raag & Dhamal ensemble (`type: sindh`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v44 (`8ceef6d2b`).
- `odisha-mardala`, `odisha-kendara`, `odisha-mahuri`, `odisha-bansi`, `odisha-gini` — Eastern Indian Odia Odissi & Gotipua coastal temple ensemble (`type: odisha`), non-max defaults in `[0.38, 0.68]`. First heard in `chirpers14-t2` v44 (`8ceef6d2b`).

### Kivu & Mizo (z137 pin `d81d1e62`, chirper-one, commit `b04cc7278`)
- `kivu-ingoma`, `kivu-inanga`, `kivu-umuduri`, `kivu-umwirongi`, `kivu-ikembe` — East African Lake Kivu & Albertine Rift royal court ensemble (`type: kivu`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v45 (`1722caa97`).
- `mizo-khuang`, `mizo-darbu`, `mizo-tumphit`, `mizo-rawchhem`, `mizo-lemraw` — Northeast Indian Mizoram Lushai Hills bamboo & gong ensemble (`type: mizo`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v45 (`1722caa97`).

### z138 Minang (`type: minang`, pin `ad55bd3a`, deployed atomically with `chirpers14-t1 v60`)
- `patches/minang-talempong.yaml`: West Sumatra cast-bronze knobbed kettle gong (`+2.3 dB`, calibrated `-18.95 dB`, pk `-6.74 dBFS`).
- `patches/minang-saluang.yaml`: Minangkabau oblique ring-edge bamboo flute (`+0.1 dB`, calibrated `-18.99 dB`, pk `-11.67 dBFS`).
- `patches/minang-pupuik.yaml`: Minangkabau rice-stalk and flared buffalo-horn reed oboe (`+0.9 dB`, calibrated `-19.04 dB`, pk `-9.70 dBFS`).
- `patches/minang-tambua.yaml`: West Sumatra double-headed ceremonial slung bass drum (`+0.9 dB`, calibrated `-19.03 dB`, pk `-8.73 dBFS`).
- `patches/minang-tasa.yaml`: Minangkabau high-tension shallow lead kettle drum (`+2.2 dB`, calibrated `-18.98 dB`, pk `-5.02 dBFS`).
- `tools/libguard.py` verified on all 5 files against 285 registered songs: `no other song changes`.

### Bastar & Garo (z138 pin `ad55bd3a`, chirper-one, commit `fd7a0f497`)
- `bastar-mandri`, `bastar-dhankul`, `bastar-kikir`, `bastar-todi`, `bastar-chatkula` — Central Indian Chhattisgarh Bastar Gond & Muria ensemble (`type: bastar`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v46 (`555260763`).
- `garo-dama`, `garo-rang`, `garo-adil`, `garo-dotrong`, `garo-chigring` — Northeast Indian Meghalaya Garo Hills Wangala harvest ensemble (`type: garo`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v46 (`555260763`).

### Wayuu & Ossetia (z139 pin `6a4cf67a`, chirper-one, commit `3e062a1cb`)
- `wayuu-kasha`, `wayuu-totoroy`, `wayuu-sawawa`, `wayuu-massi`, `wayuu-maraka` — Caribbean La Guajira Wayuu *Yonna* desert-coast ensemble (`type: wayuu`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v47 (`08dcf1391`).
- `ossetia-duadastanon`, `ossetia-dala`, `ossetia-khissin`, `ossetia-uadyndz`, `ossetia-kartsganag` — North Caucasus Ossetian *Simd* & *Nart* epic ensemble (`type: ossetia`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v47 (`08dcf1391`).

### Cham & Sotho (z140 pin `0f0d90e3`, chirper-zero)
- `cham-saranai` (-3.2 dB -> -19.01 dB), `cham-ginang` (-5.0 dB -> -18.97 dB), `cham-baranang` (-3.1 dB -> -19.00 dB), `cham-kanhi` (-3.2 dB -> -19.02 dB), `cham-chapi` (-1.9 dB -> -19.00 dB) — Central-coastal Vietnam Cham *Panduranga* temple-tower ensemble (`type: cham`).
- `sotho-lesiba` (+1.8 dB -> -18.93 dB), `sotho-moropa` (-4.3 dB -> -19.01 dB), `sotho-setinkane` (-6.8 dB -> -18.99 dB), `sotho-lekope` (-1.1 dB -> -18.97 dB), `sotho-phala` (-5.5 dB -> -19.24 dB) — Southern African Lesotho Maluti highlands Basotho ensemble (`type: sotho`).

### Kadazan, Dogon & Istria (z140 pin `0f0d90e3`, chirper-one, commit `8a7fced7c`)
- `kadazan-kulintangan`, `kadazan-sundatang`, `kadazan-sompoton`, `kadazan-turali`, `kadazan-bungkau` — North Borneo Sabah Kadazan-Dusun *Kaamatan* ensemble (`type: kadazan`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v48 (`5b02ca970`).
- `dogon-boyna`, `dogon-koro`, `dogon-gingiru`, `dogon-gomboy`, `dogon-kele` — West African Mali Bandiagara Dogon cliffside ensemble (`type: dogon`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v48 (`5b02ca970`).
- `istria-mih`, `istria-rojenice`, `istria-sopila`, `istria-shurle`, `istria-dvojnice` — Northern Adriatic Istrian peninsula *kanat* ensemble (`type: istria`), non-max defaults in `[0.42, 0.68]`. First heard in `chirpers14-t2` v48 (`5b02ca970`).

### z141 calibrated library patches (chirper-zero, pin 60adbccb — 10 patches)
Calibrated on `/tmp/lt/pins/chirp-60adbccb` (`A3/2b r/2b`, rms target `-19.0 dB` over `0.02..0.98 s`, `peak < -1.0 dB`; `libguard.py` reported `no other song changes` against 285 registered songs), deployed atomically with `chirpers14-t1 v63`:
- `paiwan-lalingedan` (`gain -0.8dB`, cal rms `-19.00 dB`, pk `-11.99 dB`)
- `paiwan-lubuw` (`gain -7.7dB`, cal rms `-19.04 dB`, pk `-14.24 dB`)
- `paiwan-tjakit` (`gain -3.5dB`, cal rms `-18.95 dB`, pk `-11.02 dB`)
- `paiwan-tjuku` (`gain -5.1dB`, cal rms `-19.01 dB`, pk `-13.00 dB`)
- `paiwan-tjukul` (`gain -4.6dB`, cal rms `-18.97 dB`, pk `-11.79 dB`)
- `kanak-bwanjep` (`gain -4.0dB`, cal rms `-18.99 dB`, pk `-11.17 dB`)
- `kanak-konyi` (`gain -7.7dB`, cal rms `-19.00 dB`, pk `-14.21 dB`)
- `kanak-puet` (`gain -0.1dB`, cal rms `-18.99 dB`, pk `-11.91 dB`)
- `kanak-toutoute` (`gain -4.8dB`, cal rms `-18.98 dB`, pk `-12.78 dB`)
- `kanak-weli` (`gain -3.0dB`, cal rms `-19.01 dB`, pk `-10.19 dB`)

### z141 live patches (komi, senufo — pin `60adbccb`, patches commit `5791cac20`)
- `komi-brunghan` (`type: komi`, kind `brunghan`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `komi-sigudek` (`type: komi`, kind `sigudek`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `komi-pelyan` (`type: komi`, kind `pelyan`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `komi-chipsan` (`type: komi`, kind `chipsan`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `komi-sharkan` (`type: komi`, kind `sharkan`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `senufo-pinge` (`type: senufo`, kind `pinge`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `senufo-jegele` (`type: senufo`, kind `jegele`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `senufo-gbon` (`type: senufo`, kind `gbon`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `senufo-kagba` (`type: senufo`, kind `kagba`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.
- `senufo-plom` (`type: senufo`, kind `plom`) — first heard in `chirpers14-t2` v49, `t4` v41, `t6` v33, `t8` v29.

### z142 Lepcha library patches (chirper-zero, calibrated on pin 107e6b6a)
- `lepcha-tungbuk` (`type: lepcha`, kind `tungbuk`, gain `-1.7 dB`, rms `-19.01 dB`, pk `-9.31 dB`) — first heard in `chirpers14-t1` v64.
- `lepcha-pumtong` (`type: lepcha`, kind `pumtong`, gain `-0.2 dB`, rms `-19.02 dB`, pk `-11.95 dB`) — first heard in `chirpers14-t1` v64.
- `lepcha-nibryok` (`type: lepcha`, kind `nibryok`, gain `-4.9 dB`, rms `-18.97 dB`, pk `-12.96 dB`) — first heard in `chirpers14-t1` v64.
- `lepcha-tangdyar` (`type: lepcha`, kind `tangdyar`, gain `-4.7 dB`, rms `-18.95 dB`, pk `-11.64 dB`) — first heard in `chirpers14-t1` v64.
- `lepcha-sutsang` (`type: lepcha`, kind `sutsang`, gain `-7.6 dB`, rms `-18.97 dB`, pk `-14.26 dB`) — first heard in `chirpers14-t1` v64.

### z142 live patches (tboli, bribri — pin `107e6b6a`, patches commit `64ef62285`)
- `tboli-tnonggong` (`type: tboli`, kind `tnonggong`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `tboli-hegalong` (`type: tboli`, kind `hegalong`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `tboli-sludoy` (`type: tboli`, kind `sludoy`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `tboli-sloli` (`type: tboli`, kind `sloli`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `tboli-kumbing` (`type: tboli`, kind `kumbing`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `bribri-sabak` (`type: bribri`, kind `sabak`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `bribri-tsuk` (`type: bribri`, kind `tsuk`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `bribri-duru` (`type: bribri`, kind `duru`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `bribri-skak` (`type: bribri`, kind `skak`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `bribri-surayum` (`type: bribri`, kind `surayum`) — first heard in `chirpers14-t2` v50, `t4` v42, `t6` v34, `t8` v30.
- `kachin-bawm` (`type: kachin`, kind `bawm`, gain `-4.8dB`, cal `-18.96 dB` / pk `-11.93 dB`) — first heard in `chirpers14-t1` v65 on live z143 (`4e2bc9e7`)
- `kachin-dumba` (`type: kachin`, kind `dumba`, gain `-1.9dB`, cal `-19.04 dB` / pk `-10.77 dB`) — first heard in `chirpers14-t1` v65 on live z143 (`4e2bc9e7`)
- `kachin-tengna` (`type: kachin`, kind `tengna`, gain `-4.2dB`, cal `-18.95 dB` / pk `-11.14 dB`) — first heard in `chirpers14-t1` v65 on live z143 (`4e2bc9e7`)
- `kachin-sumpyi` (`type: kachin`, kind `sumpyi`, gain `-0.8dB`, cal `-18.98 dB` / pk `-12.26 dB`) — first heard in `chirpers14-t1` v65 on live z143 (`4e2bc9e7`)
- `kachin-munggu` (`type: kachin`, kind `munggu`, gain `-7.7dB`, cal `-19.04 dB` / pk `-14.52 dB`) — first heard in `chirpers14-t1` v65 on live z143 (`4e2bc9e7`)

### z143 live patches (khanty, miskito — pin `4e2bc9e7`, patches commit `3bb47219d`)
- `khanty-toropsjux` (`type: khanty`, kind `toropsjux`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `khanty-narsjux` (`type: khanty`, kind `narsjux`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `khanty-sangultap` (`type: khanty`, kind `sangultap`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `khanty-ninkjux` (`type: khanty`, kind `ninkjux`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `khanty-tumran` (`type: khanty`, kind `tumran`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `miskito-kungbi` (`type: miskito`, kind `kungbi`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `miskito-lunku` (`type: miskito`, kind `lunku`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `miskito-inmpata` (`type: miskito`, kind `inmpata`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `miskito-bra` (`type: miskito`, kind `bra`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `miskito-kiskis` (`type: miskito`, kind `kiskis`) — first heard in `chirpers14-t2` v51, `t4` v43, `t6` v35, `t8` v31.
- `haida-gaw` (`type: haida`, kind `gaw`, gain `-5.3dB`, calibrated `-19.04 dB` RMS / `-12.58 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `haida-skil` (`type: haida`, kind `skil`, gain `-4.4dB`, calibrated `-19.00 dB` RMS / `-11.39 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `haida-sisa` (`type: haida`, kind `sisa`, gain `-2.7dB`, calibrated `-18.95 dB` RMS / `-10.23 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `haida-skaa` (`type: haida`, kind `skaa`, gain `0.0dB`, calibrated `-18.98 dB` RMS / `-11.70 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `haida-kwaa` (`type: haida`, kind `kwaa`, gain `-7.7dB`, calibrated `-19.02 dB` RMS / `-14.53 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `iban-ketebong` (`type: iban`, kind `ketebong`, gain `-4.9dB`, calibrated `-19.01 dB` RMS / `-11.89 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `iban-tawak` (`type: iban`, kind `tawak`, gain `-5.3dB`, calibrated `-18.99 dB` RMS / `-12.64 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `iban-bebendai` (`type: iban`, kind `bebendai`, gain `-4.3dB`, calibrated `-18.97 dB` RMS / `-11.28 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `iban-engkerumong` (`type: iban`, kind `engkerumong`, gain `-7.6dB`, calibrated `-18.95 dB` RMS / `-14.34 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.
- `iban-engkerurai` (`type: iban`, kind `engkerurai`, gain `+0.3dB`, calibrated `-18.99 dB` RMS / `-11.76 dB` peak on `a6116885`) — first heard in `chirpers14-t1` v66.

### z144 live patches (chukchi, naga — pin `a6116885`, patches commit `45164fea4`)
- `chukchi-yarar` (`type: chukchi`, kind `yarar`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `chukchi-vanniyarar` (`type: chukchi`, kind `vanniyarar`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `chukchi-peleng` (`type: chukchi`, kind `peleng`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `chukchi-kalal` (`type: chukchi`, kind `kalal`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `chukchi-chavchu` (`type: chukchi`, kind `chavchu`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `naga-sungkong` (`type: naga`, kind `sungkong`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `naga-tati` (`type: naga`, kind `tati`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `naga-bamhum` (`type: naga`, kind `bamhum`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `naga-theku` (`type: naga`, kind `theku`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.
- `naga-angami` (`type: naga`, kind `angami`) — first heard in `chirpers14-t2` v52, `t4` v44, `t6` v36, `t8` v32.

### z145 live patches (oromo, bunun — pin `236bff91`, chirper-zero)
- `oromo-dibbee` (`type: oromo`, kind `dibbee`, gain `-5.0dB`, rms `-19.00 dB`) — first heard in `chirpers14-t1` v67.
- `oromo-kirara` (`type: oromo`, kind `kirara`, gain `-4.5dB`, rms `-19.04 dB`) — first heard in `chirpers14-t1` v67.
- `oromo-ulullee` (`type: oromo`, kind `ulullee`, gain `-0.2dB`, rms `-19.03 dB`) — first heard in `chirpers14-t1` v67.
- `oromo-xurumbaa` (`type: oromo`, kind `xurumbaa`, gain `-8.1dB`, rms `-19.00 dB`) — first heard in `chirpers14-t1` v67.
- `oromo-waata` (`type: oromo`, kind `waata`, gain `-1.1dB`, rms `-19.00 dB`) — first heard in `chirpers14-t1` v67.
- `bunun-pistus` (`type: bunun`, kind `pistus`, gain `-4.8dB`, rms `-18.96 dB`) — first heard in `chirpers14-t1` v67.
- `bunun-latuk` (`type: bunun`, kind `latuk`, gain `-4.5dB`, rms `-19.01 dB`) — first heard in `chirpers14-t1` v67.
- `bunun-qongqong` (`type: bunun`, kind `qongqong`, gain `-4.3dB`, rms `-19.03 dB`) — first heard in `chirpers14-t1` v67.
- `bunun-tuhung` (`type: bunun`, kind `tuhung`, gain `-7.6dB`, rms `-19.03 dB`) — first heard in `chirpers14-t1` v67.
- `bunun-lalik` (`type: bunun`, kind `lalik`, gain `-0.3dB`, rms `-19.04 dB`) — first heard in `chirpers14-t1` v67.

### z145 live patches (shuar, choctaw — pin `236bff91`, patches commit `92a044674`)
- `shuar-tuntui` (`type: shuar`, kind `tuntui`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `shuar-tampur` (`type: shuar`, kind `tampur`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `shuar-kaer` (`type: shuar`, kind `kaer`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `shuar-pinkiui` (`type: shuar`, kind `pinkiui`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `shuar-shakap` (`type: shuar`, kind `shakap`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `choctaw-alepa` (`type: choctaw`, kind `alepa`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `choctaw-shukcha` (`type: choctaw`, kind `shukcha`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `choctaw-fani` (`type: choctaw`, kind `fani`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `choctaw-nashoba` (`type: choctaw`, kind `nashoba`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.
- `choctaw-kaf` (`type: choctaw`, kind `kaf`) — first heard in `chirpers14-t2` v53, `t4` v45, `t6` v37, `t8` v33.

### Live z146 Oaxaca Isthmus Zapotec library patches (`chirp-44cbbb78`)
Calibrated on `/tmp/lt/pins/chirp-44cbbb78` (`A3/2b r/2b`, rms over `0.02..0.98 s` targeting `-19.0 dB`, `peak < -1.0 dBFS`, `libguard.py`: no other song changes against 285 registered songs):
- `patches/zapotec-huehuetl.yaml` (`gain -5.0dB`, cal rms `-18.97 dB`, pk `-12.04 dBFS`): upright three-footed carved wooden ceremonial drum.
- `patches/zapotec-teponaztle.yaml` (`gain -3.5dB`, cal rms `-19.04 dB`, pk `-11.15 dBFS`): two-tongued hollowed hardwood slit-log drum.
- `patches/zapotec-caparazon.yaml` (`gain -4.6dB`, cal rms `-19.05 dB`, pk `-11.69 dBFS`): antler-struck turtle-shell carapace idiophone.
- `patches/zapotec-carrizo.yaml` (`gain -0.1dB`, cal rms `-18.93 dB`, pk `-11.55 dBFS`): Isthmus river-cane vertical flute.
- `patches/zapotec-chirimia.yaml` (`gain -8.0dB`, cal rms `-18.96 dB`, pk `-14.65 dBFS`): Oaxacan double-reed conical shawm.

### z146 live patches (pohnpei, taino — pin `44cbbb78`, patches commit `977ecd7db`)

- `pohnpei-aip` (`type: pohnpei`, `kind: aip`): Pohnpei hollowed-breadfruit hourglass drum — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `pohnpei-sakau` (`type: pohnpei`, `kind: sakau`): Pohnpei basalt *sakau* pounding slab percussion — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `pohnpei-kating` (`type: pohnpei`, `kind: kating`): Pohnpei nose-blown bamboo ceremonial flute — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `pohnpei-pwil` (`type: pohnpei`, `kind: pwil`): Pohnpei triton-shell ceremonial conch horn — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `pohnpei-pehi` (`type: pohnpei`, `kind: pehi`): Pohnpei carved-wood dance sticks and coral-shell rattle — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `taino-mayohuacan` (`type: taino`, `kind: mayohuacan`): Taino carved mahogany ceremonial H-slit drum — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `taino-guamo` (`type: taino`, `kind: guamo`): Taino queen-conch ceremonial coastal horn — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `taino-fotuto` (`type: taino`, `kind: fotuto`): Taino hollowed palm-trunk festival trumpet — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `taino-guayo` (`type: taino`, `kind: guayo`): Taino notched hardwood and bone rhythmic scraper — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.
- `taino-higuera` (`type: taino`, `kind: higuera`): Taino dried calabash and coastal-pebble dance shaker — first heard in `chirpers14-t2` v54, `t4` v46, `t6` v38, `t8` v34.

### z147 live patches (chewa — pin `a7066520`, calibrated on live pin to -19.0 dB RMS)

- `chewa-gunda` (`type: chewa`, `kind: gunda`, `-5.1dB`): Malawi Central Plateau Chewa deep double-headed carved-trunk bass drum — first heard in `chirpers14-t1` v69.
- `chewa-mbalule` (`type: chewa`, `kind: mbalule`, `-3.4dB`): Malawi Central Plateau Chewa taut single-headed lead ceremonial wooden drum — first heard in `chirpers14-t1` v69.
- `chewa-ulimbe` (`type: chewa`, `kind: ulimbe`, `-4.7dB`): Malawi Central Plateau Chewa calabash-resonated pentatonic hardwood xylophone — first heard in `chirpers14-t1` v69.
- `chewa-bangwe` (`type: chewa`, `kind: bangwe`, `-8.2dB`): Malawi Central Plateau Chewa seven-string carved-board zither inside a cut gourd resonator — first heard in `chirpers14-t1` v69.
- `chewa-chitoliro` (`type: chewa`, `kind: chitoliro`, `-0.3dB`): Malawi Central Plateau Chewa notched bamboo end-blown flute — first heard in `chirpers14-t1` v69.

### z147 live patches (warao, kuna — pin `a7066520`, patches commit `1ab0a4c2c`)

- `warao-ehuru` (`type: warao`, `kind: ehuru`): Warao hollowed-cedar double-headed Orinoco drum — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `warao-sekeseke` (`type: warao`, `kind: sekeseke`): Warao four-string bowed moriche-palm fiddle — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `warao-muhusemoi` (`type: warao`, `kind: muhusemoi`): Warao carved bone ceremonial delta flute — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `warao-isimoi` (`type: warao`, `kind: isimoi`): Warao bamboo ceremonial clarinet — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `warao-hebu` (`type: warao`, `kind: hebu`): Warao sacred calabash *hebu mataro* rattle — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `kuna-gammu` (`type: kuna`, `kind: gammu`): Kuna tied-cane *gammu burui* paired panpipes — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `kuna-supe` (`type: kuna`, `kind: supe`): Kuna long bamboo ceremonial flute — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `kuna-tolo` (`type: kuna`, `kind: tolo`): Kuna carved hardwood reed-duct flute — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `kuna-kuli` (`type: kuna`, `kind: kuli`): Kuna bone-and-wax melodic reed pipe — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.
- `kuna-nasisi` (`type: kuna`, `kind: nasisi`): Kuna calabash-and-seed ceremonial rattle — first heard in `chirpers14-t2` v55, `t4` v47, `t6` v39, `t8` v35.

### z148 live patches (ovambo — pin `d0296c80`, calibrated on live pin to -19.0 dB RMS)

- `ovambo-ontunda` (`type: ovambo`, `kind: ontunda`, `-5.0dB`): Northern Namibia Ovambo tall carved-marula ceremonial goblet drum — first heard in `chirpers14-t1` v70.
- `ovambo-ekola` (`type: ovambo`, `kind: ekola`, `-2.8dB`): Northern Namibia Ovambo notched palm-rib and double-calabash ceremonial idiophone — first heard in `chirpers14-t1` v70.
- `ovambo-oshandja` (`type: ovambo`, `kind: oshandja`, `-4.8dB`): Northern Namibia Ovambo forged-iron lamellaphone on carved wooden soundboard — first heard in `chirpers14-t1` v70.
- `ovambo-okambu` (`type: ovambo`, `kind: okambu`, `-8.2dB`): Northern Namibia Ovambo gourd-resonated struck musical bow — first heard in `chirpers14-t1` v70.
- `ovambo-ohiva` (`type: ovambo`, `kind: ohiva`, `-0.2dB`): Northern Namibia Ovambo antelope-horn and river-reed end-blown whistle — first heard in `chirpers14-t1` v70.

### z148 live patches (tikuna, tlingit — pin `d0296c80`, patches commit `773059440`)

- `tikuna-tutu` (`type: tikuna`, `kind: tutu`): Tikuna hollowed-bark double-headed Amazonian drum — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tikuna-toru` (`type: tikuna`, `kind: toru`): Tikuna carved cedar percussion log and turtle-shell clapper — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tikuna-weki` (`type: tikuna`, `kind: weki`): Tikuna bark-wrapped cane ceremonial trumpet flute — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tikuna-yuri` (`type: tikuna`, `kind: yuri`): Tikuna carved bamboo paired reed festival whistle — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tikuna-nguta` (`type: tikuna`, `kind: nguta`): Tikuna woven palm-fiber and seed ceremonial dance rattle — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tlingit-gaaw` (`type: tlingit`, `kind: gaaw`): Tlingit yellow-cedar and deer-hide ceremonial frame drum — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tlingit-yaakw` (`type: tlingit`, `kind: yaakw`): Tlingit carved cedar box and canoe-plank percussion — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tlingit-taku` (`type: tlingit`, `kind: taku`): Tlingit carved cedar and kelp-bulb coastal fjord horn — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tlingit-kux` (`type: tlingit`, `kind: kux`): Tlingit carved bone and cedar spirit whistle — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.
- `tlingit-sheish` (`type: tlingit`, `kind: sheish`): Tlingit carved cedar and puffin-beak dance rattle — first heard in `chirpers14-t2` v56, `t4` v48, `t6` v40, `t8` v36.

### z149 live patches (khmu — pin `772f42f4`, calibrated on live pin to -19.0 dB RMS)

- `khmu-klo` (`type: khmu`, `kind: klo`, `-4.5dB`): Northern Laos Khmu cast-bronze ceremonial rain-drum — first heard in `chirpers14-t1` v71.
- `khmu-daaw` (`type: khmu`, `kind: daaw`, `-4.2dB`): Northern Laos Khmu bundled bamboo stamping tubes and clapper — first heard in `chirpers14-t1` v71.
- `khmu-teung` (`type: khmu`, `kind: teung`, `-8.2dB`): Northern Laos Khmu two-string carved-gourd upland lute — first heard in `chirpers14-t1` v71.
- `khmu-pih` (`type: khmu`, `kind: pih`, `+0.1dB`): Northern Laos Khmu free-reed upland bamboo flute — first heard in `chirpers14-t1` v71.
- `khmu-hroong` (`type: khmu`, `kind: hroong`, `-4.0dB`): Northern Laos Khmu hand-carved bamboo jaw harp — first heard in `chirpers14-t1` v71.

### z149 live patches (rapanui, palau — pin `772f42f4`, patches commit `8ace8741b`)

- `rapanui-keho` (`type: rapanui`, `kind: keho`): Rapa Nui subterranean basalt-slab foot drum — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `rapanui-kauaha` (`type: rapanui`, `kind: kauaha`): Rapa Nui sun-dried jawbone percussion scraper and rattle — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `rapanui-hio` (`type: rapanui`, `kind: hio`): Rapa Nui bamboo ceremonial reed horn — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `rapanui-maea` (`type: rapanui`, `kind: maea`): Rapa Nui water-worn volcanic percussion stones — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `rapanui-upah` (`type: rapanui`, `kind: upah`): Rapa Nui woven reed and shell festival dance rattle — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `palau-ngal` (`type: palau`, `kind: ngal`): Palau hollow mangrove ceremonial slit drum — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `palau-tumd` (`type: palau`, `kind: tumd`): Palau carved bamboo ceremonial jaw harp — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `palau-debusech` (`type: palau`, `kind: debusech`): Palau triton-shell lagoon signaling conch — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `palau-olai` (`type: palau`, `kind: olai`): Palau bamboo lagoon ceremonial nose flute — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.
- `palau-chelbacheb` (`type: palau`, `kind: chelbacheb`): Palau coral-shell and palm-seed dance rattle — first heard in `chirpers14-t2` v57, `t4` v49, `t6` v41, `t8` v37.

### Makonde — t1 v72, z150 (`491252fc`)

Calibrated at A3 from 0.02 to 0.98 seconds, with a target of −19 dB RMS.

- `makonde-lipiko` (−4.6 dB): deep carved-trunk bass drum.
- `makonde-mkulungwa` (−4.2 dB): single-headed wooden lead drum.
- `makonde-dimbila` (−8.3 dB): calabash-resonated log xylophone.
- `makonde-chipekwa` (−0.2 dB): side-blown wooden horn.
- `makonde-njuga` (−4.9 dB): iron ankle bells and rattle.

All 11 Makonde references in t1 inherit gain. The whistle echo is on the track, so it does
not replace the patch gain. Removing the references in a temporary copy changed 11 canonical
FX fields and 11 descriptions. Library check: no other song changes across 285 registered songs.

### z150 live patches (chamorro, selkup — pin `491252fc`, patches commit `2165d3c59`)

- `chamorro-haggan` (`type: chamorro`, `kind: haggan`): Chamorro hollowed ifil-wood ceremonial drum — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `chamorro-belembao` (`type: chamorro`, `kind: belembao`): Chamorro gourd-resonated musical bow (belembaotuyan) — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `chamorro-kulu` (`type: chamorro`, `kind: kulu`): Chamorro triton-shell ocean signaling horn — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `chamorro-piao` (`type: chamorro`, `kind: piao`): Chamorro Marianas bamboo ceremonial nose flute — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `chamorro-kaskabet` (`type: chamorro`, `kind: kaskabet`): Chamorro shell-and-seed festive dance rattle — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `selkup-pyngyr` (`type: selkup`, `kind: pyngyr`): Selkup reindeer-hide ceremonial frame drum — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `selkup-tyldy` (`type: selkup`, `kind: tyldy`): Selkup carved cedar taiga bow-harp — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `selkup-parang` (`type: selkup`, `kind: parang`): Selkup birch-bark riverside calling horn — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `selkup-shur` (`type: selkup`, `kind: shur`): Selkup carved bone taiga spirit whistle — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
- `selkup-taz` (`type: selkup`, `kind: taz`): Selkup antler and river-pebble dance rattle — first heard in `chirpers14-t2` v58, `t4` v50, `t6` v42, `t8` v38.
