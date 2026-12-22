"""Rated for Violence, take 0. Locked cameras; no media or sound from the studies."""

import gc
import hashlib
import json
from functools import partial

import actinic
import clerestory
import counterpoint
import diadem
import discharge
import dispatch
import drawing
import effigy
import flux
import hackles
import hoarfrost
import ivories
import machine
import moulting
import numpy as np
import pleat
import tension
from print import digest
from undertread import crossing


def score(reel, n):
    _, m = reel.bus(n)
    path = reel.root / f"chirpers17-t{n}.yaml"
    events = m["events"]
    packed = json.dumps(events, sort_keys=True, separators=(",", ":")).encode()
    identity = {
        1: (
            "7d183b1d6f394756",
            "9298f69296650c4a667fe7bcfab99f450e8ce3e8f45e965c97e00d257df9c111",
        ),
        10: (
            "fa1d37104f934d15",
            "d19c83ee4cae3bfa0e6de3265372a177997b263ea26ae9242d4bb4338554914b",
        ),
    }
    if (
        digest(path) != m["source_sha256"]
        or (m["plan"], hashlib.sha256(packed).hexdigest()) != identity[n]
    ):
        raise ValueError("expected Clamps v28 and Crush v39")
    return events, {t["name"]: t for t in json.loads(path.read_bytes())["tracks"]}


def ring(notes, count, tau):
    out = np.zeros(count, dtype="f4")
    for start, stop, key, vel in notes:
        i = round(start / 800)
        j = min(i + int(6 * tau) + 1, count)
        out[i:j] += np.exp(-np.arange(j - i) / tau) * (vel / 127.0)
    return out


def clamps(reel):
    events, tracks = score(reel, 1)
    coils = flux.control(events, tracks)
    base = crossing(reel)
    stress = tension.film(events, tracks, len(base))
    # Same evaluated rig. Swage heats the rim, Mandrel draws the inspection
    # slit round and Relief turns up the cold specular light in the spray.
    for name, index, amount, tau in [
        ("swage", 0, 0.42, 5.0),
        ("mandrel", 2, 0.58, 7.0),
        ("relief", 1, 0.43, 9.0),
    ]:
        for (row, _), gain in zip(
            base, ring(events[name], len(base), tau), strict=True
        ):
            if gain:
                row[index] += amount * gain * max(0.0, 1 - row[index])
    return [
        (s, coils[k - flux.ENTER] if flux.ENTER <= k < flux.LEAVE else None, stress[k])
        for k, s in enumerate(base)
    ]


def crush(base, events):
    # Lift the two banks independently. As in Station, the second city
    # answers from 1/8 bar ahead on Floor, so Ballast shakes it first.
    for name, index, reflected, weight, tau in (
        ("crosscut", 5, 22, 0.85, 6.0),
        ("ratchetbar", 4, 21, 0.85, 6.0),
        ("ballast", 2, 20, -0.58, 8.0),
        ("ballast", 6, 23, 0.91, 6.0),
        ("keyway", 12, 25, 0.64, 6.0),
        ("broach", 15, 27, 0.8, 6.0),
    ):
        drive = weight * ring(events[name], len(base), tau)
        for column, signal in ((index, drive), (reflected, np.roll(drive, -12))):
            if index == 2:
                base[:, column] += signal
            else:
                base[:, column] += signal * np.maximum(0, 1 - base[:, column])
    return base


def insertions(events, tracks):
    bolts, bells = discharge.drives(events, tracks)
    bench = drawing.drive(10, events, tracks)
    crown = diadem.phase(events, tracks)
    lift = dispatch.controls(10, events, tracks)
    vault = list(zip(*counterpoint.engine(events, tracks), strict=True))
    return bolts, bells, bench, crown, lift, vault


def finale(reel):
    events, tracks = score(reel, 10)
    base = crush(machine.score(reel), events)
    bolts, bells, bench, crown, lift, vault = insertions(events, tracks)
    result = [(machine.Station, s) for s in base]
    faults = tension.fronts(events, tracks, len(base))
    for k in range(5600, 6400):
        result[k] = (tension.Conduit, (base[k], faults[k]))
    for i, s in enumerate(base[1600:2000]):
        result[i + 1600] = (discharge.Storm, (s, (i, bolts[i], bells[i])))
    for i, s in enumerate(base[2400:3200]):
        result[i + 2400] = (
            diadem.Reliquary,
            ((s, bench[i] if i < 400 else None), crown[i - 400] if i >= 400 else None),
        )
    for i, s in enumerate(base[3900:4500]):
        result[i + 3900] = (dispatch.Arrive, (s, lift[i]))
    for i, s in enumerate(base[9600:10400]):
        result[i + 9600] = (clerestory.Clerestory, (s, vault[i]))
    return result


class Afterimage(moulting.Bauble):
    """Last kick: leave only the glints on the fingers and visor, then black.

    Same articulated shot. Keep the hand crossing the mouth in the rest.
    The original negative and every shot before this gesture are untouched.
    """

    def __init__(self, ctx, width, height, ss):
        super().__init__(ctx, width, height, ss * 2)

    def optics(self):
        anchor = "c*=clip*(1.-smoothstep(111.77,111.996,score.x));"
        original = super().optics()
        if original.count(anchor) != 1:
            raise ValueError("lost club shutter")
        return original.replace(
            "void main(){", "uniform float tail;\nvoid main(){"
        ).replace(
            anchor,
            """c*=clip;
    if(tail>0.){
        float spec=max(c.r,max(c.g,c.b));
        float edge=smoothstep(.107,.647,spec);
        vec3 silver=mix(c,vec3(.57,.78,.82)*spec,.41);
        c=mix(c,silver*(.045+.66*edge*edge),smoothstep(0.,15.,tail));
        c*=1.-smoothstep(24.,66.,tail);
    }""",
        )

    def draw(self, k, state):
        self.chem["tail"].value = float(k - 11770)
        return super().draw(k, state)


class Last:
    """One apparatus in memory at a time. A change is a hard cut, including its shutter."""

    def __init__(self, ctx, w, h, ss):
        self.args = ctx, w, h, ss
        self.camera = None

    def draw(self, k, state):
        build, row = state
        if type(self.camera) is not build:
            ctx = self.args[0]
            ctx.finish()
            self.camera = None
            gc.collect()
            ctx.gc()
            self.camera = build(*self.args)
        return self.camera.draw(k, row)


def camera(n, root):
    return {
        1: (clamps, partial(tension.Tempered, rig=root / "wheel" / "rig.npz"), 2),
        2: (actinic.pin, actinic.Carbon, 1),
        3: (hackles.growl, hackles.Mask, 1),
        4: (effigy.press, effigy.Wax, 1),
        5: (pleat.fan, pleat.Lacquer, 2),
        6: (moulting.company, Afterimage, 1),
        7: (dispatch.ignition, dispatch.Depart, 1),
        8: (hoarfrost.actions, hoarfrost.Breath, 1),
        9: (ivories.play, ivories.Concert, 1),
        10: (finale, Last, 1),
    }[n]
