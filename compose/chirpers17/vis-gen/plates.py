"""Glass negatives for Black Mass Transit. Coordinates in engraver's points, positive y up.

Channels are value, illumination, vermilion plate and opacity. There is no font or source image.
"""

from math import cos, pi, sin
from random import Random

from PIL import Image, ImageDraw

K = (4, 0, 0, 255)
IRON = (38, 0, 0, 255)
TONE = (91, 0, 0, 255)
LIGHT = (163, 0, 0, 255)
WHITE = (245, 0, 0, 255)
INK = (46, 0, 208, 255)
RED = (144, 65, 255, 255)
FIRE = (215, 245, 90, 255)
BONE = (225, 120, 0, 255)


class Print:
    def __init__(self, w, h, scale=2):
        self.image = Image.new("RGBA", (w * scale, h * scale))
        self.d = ImageDraw.Draw(self.image)
        self.u = scale
        self.r = Random(736)

    def pt(self, x, y):
        return round(x * self.u), round(y * self.u)

    def box(self, x, y, w, h, c):
        self.d.rectangle([self.pt(x, y), self.pt(x + w, y + h)], c)

    def line(self, p, c, w=1):
        self.d.line(
            [self.pt(x, y) for x, y in p],
            c,
            width=max(1, round(w * self.u)),
            joint="curve",
        )

    def poly(self, p, c):
        self.d.polygon([self.pt(x, y) for x, y in p], c)

    def oval(self, x, y, w, h, c):
        self.d.ellipse([self.pt(x - w, y - h), self.pt(x + w, y + h)], c)

    def disc(self, x, y, r, c):
        self.oval(x, y, r, r, c)

    def band(self, x, y, w, h, c, edge=TONE):
        self.box(x, y, w, h, c)
        self.box(x, y + h, w, 1, edge)

    def rivets(self, x, y, w, step=9):
        for j in range(0, w, step):
            self.disc(x + j, y, 1.75, K)
            self.disc(x + j, y + 0.78, 0.94, LIGHT)

    def portal(self, x, y, w, h, c):
        self.oval(x, y + h - w / 2, w / 2, w / 2, c)
        self.box(x - w / 2, y, w, h - w / 2, c)

    def brace(self, x, y, w, h, n, c, k=2):
        for i in range(n):
            a = x + i * w / n
            b = x + (i + 1) * w / n
            self.line([(a, y), (b, y + h)], c, k)
            self.line([(a, y + h), (b, y)], c, k)

    def cable(self, x, y, w, h, drop, c, k=1):
        self.line(
            [
                (x + w * t / 48, y + h * t / 48 - drop * t * (48 - t) / 576)
                for t in range(49)
            ],
            c,
            k,
        )

    def person(self, x, y, h, c, side=1):
        # Long oilskin, peaked collar, valise on the downstage side.
        s = h / 100

        def q(*rows):
            return [(x + s * a * side, y + s * b) for a, b in rows]

        for j in [-6, 6]:
            self.line(q((j, 34), (j * 0.81, 2), (j + 6, 1)), c, 4 * s)
        self.poly(
            q(
                (-16, 19),
                (-12, 48),
                (-10, 74),
                (-6, 81),
                (-3, 85),
                (3, 85),
                (8, 76),
                (14, 30),
                (18, 15),
                (2, 21),
                (-6, 17),
            ),
            c,
        )
        self.oval(x, y + 90 * s, 7 * s, 9 * s, c)
        self.line(q((-8, 93), (12, 93)), c, 2.8 * s)
        self.line(q((5, 71), (14, 49), (17, 42)), c, 3.3 * s)
        self.poly(q((8, 41), (24, 41), (24, 26), (8, 26)), c)
        self.line(q((-7, 80), (-10, 66), (-13, 33)), TONE, s * 0.92)
        self.line(q((2, 87), (6, 89)), RED, s * 1.2)

    def rose(self, x, y, r, c):
        for j in range(16):
            t = j * pi / 8
            self.line([(x, y), (x + r * cos(t), y + r * sin(t))], c, 1.5)
        for s in [0.28, 0.66, 1.0]:
            self.line(
                [
                    (x + s * r * cos(t * pi / 32), y + s * r * sin(t * pi / 32))
                    for t in range(65)
                ],
                c,
                1.6,
            )
        self.disc(x, y, r * 0.136, c)


def engine():
    p = Print(1024, 512, 3)
    # Running board, horn blocks, drag beam and the fluted ash pan.
    p.band(0, 120, 931, 36, K, WHITE)
    p.rivets(3, 146, 927, 14)
    p.band(3, 132, 949, 6, INK, RED)
    p.box(0, 63, 125, 57, IRON)
    for x in range(30, 941, 59):
        p.band(x, 87, 35, 33, K)
    for x in [48, 122, 817, 889]:
        for r, c in [
            (43, K),
            (38, TONE),
            (35, K),
            (23, IRON),
            (14, K),
            (7, LIGHT),
            (4, K),
        ]:
            p.disc(x, 46, r, c)
    p.box(0, 154, 868, 29, IRON)
    for x in range(18, 840, 58):
        p.band(x, 151, 40, 20, K)
        p.rivets(x + 5, 157, 32, 12)
    # Boiler with alternating satin, scale and solder. Narrow highlights on the rolled sheet.
    p.box(191, 173, 703, 150, K)
    p.oval(882, 248, 32, 76, K)
    for y in range(178, 322):
        lum = (
            12
            + 44 * (y - 178) / 144
            + 54 * max(0, 1 - abs(y - 282) / 17) ** 2
            + p.r.randrange(9)
        )
        p.box(224, y, 641, 1, (int(lum), 0, 0, 255))
    for x in range(237, 868, 78):
        for i in range(0, 132, 7):
            p.line([(x, 181 + i), (x + 67, 184 + i)], IRON, 0.56)
        p.box(x, 174, 14, 150, K)
        p.box(x + 2, 182, 4, 140, TONE)
        p.box(x + 9, 201, 2, 98, LIGHT)
        for j in range(11):
            p.disc(x + 8, 187 + j * 12, 1.4, IRON)
    for y in [183, 191, 228, 251, 289, 302, 319]:
        p.band(198, y, 689, 3, K, LIGHT if y in (251, 302) else TONE)
    p.line(
        [(105, 181), (235, 181), (267, 209), (742, 209), (772, 188), (924, 188)], K, 9
    )
    p.line(
        [(105, 184), (235, 184), (267, 212), (742, 212), (772, 191), (924, 191)], RED, 2
    )
    for x in range(274, 806, 46):
        p.box(x, 289, 4, 20, K)
    for x, r, h in [(328, 27, 43), (464, 47, 68), (636, 33, 45)]:
        p.oval(x, 325 + h * 0.64, r, h * 0.47, K)
        p.box(x - r, 323, 2 * r, 0.74 * h, K)
        p.band(x - r - 6, 319, r * 2 + 12, 11, IRON)
        p.box(x - r + 7, 335, 3, h * 0.51, LIGHT)
        p.band(x - r, 326 + h * 0.47, r * 2, 5, INK, RED)
        p.band(x - 8, 323 + h, 16, 9, K)
    # Split stack and high swept deflectors.
    p.poly(
        [
            (735, 307),
            (758, 389),
            (722, 419),
            (713, 447),
            (865, 447),
            (858, 419),
            (825, 389),
            (842, 307),
        ],
        K,
    )
    for x in range(744, 852, 6):
        p.line([(x, 420), (x, 444)], TONE, 1)
    for y, w in [(401, 81), (409, 101), (421, 142), (445, 158), (449, 162)]:
        p.band(792 - w / 2, y, w, 4, IRON, LIGHT)
    p.box(759, 362, 66, 6, INK)
    p.box(774, 334, 3, 54, TONE)
    p.poly([(735, 171), (746, 261), (914, 299), (946, 160)], K)
    for j in range(10):
        p.line([(747, 211 + j * 4), (902, 245 + j * 4)], IRON, 1)
    p.line([(744, 245), (907, 279), (927, 178)], RED, 3)
    for y in [185, 192, 200]:
        p.line([(753, y), (900, y + 29)], TONE, 2)
    p.band(891, 132, 83, 19, K)
    for j in range(9):
        p.line([(924 + j * 3, 130), (911 + j * 13, 22)], K, 6)
    p.line([(899, 21), (1017, 21), (962, 120)], IRON, 6)
    p.line([(895, 28), (1015, 28)], RED, 2)
    for y in [167, 276]:
        p.disc(924, y, 19, K)
        p.disc(924, y, 14, RED)
        p.disc(925, y, 10, FIRE)
        p.band(900, y + 17, 45, 6, K)
    # Cabin, railings and a single driver in a round-headed light.
    p.box(21, 172, 212, 222, K)
    for x in [50, 105, 160]:
        p.portal(x, 262, 49, 116, TONE)
        p.portal(x, 265, 45, 109, FIRE)
        p.box(x - 23, 337, 46, 3, K)
        p.box(x - 1, 335, 2, 38, K)
        for y in [272, 281, 288]:
            p.box(x - 21, y, 42, 1, RED)
    p.person(116, 228, 102, K, 1)
    p.box(25, 224, 200, 40, K)
    p.oval(122, 390, 135, 16, K)
    for j in range(4):
        p.band(2 + j * 4, 387 + j * 5, 248 - j * 5, 3, IRON)
    p.band(8, 239, 228, 11, INK, RED)
    p.rivets(15, 244, 210, 11)
    for j in range(4):
        p.band(175, 208 + j * 4, 36, 2, TONE)
    p.rose(95, 204, 26, TONE)
    for x in [12, 194, 216, 256, 284]:
        p.line([(x, 160), (x, 348)], IRON, 2)
    for x in [266, 287]:
        p.line([(x, 319), (x, 407)], K, 5)
        p.band(x - 6, 393, 12, 4, IRON)
    return p.image


def coach():
    p = Print(1024, 512, 3)
    p.band(0, 98, 1024, 42, K)
    p.band(12, 143, 1000, 205, IRON)
    p.band(22, 221, 985, 119, K)
    p.band(8, 135, 1009, 41, K)
    for x in [86, 866]:
        p.band(x - 68, 47, 212, 63, K)
        for i in [x, x + 75]:
            for radius, col in [
                (41, K),
                (37, TONE),
                (32, K),
                (17, IRON),
                (8, LIGHT),
                (4, K),
            ]:
                p.disc(i, 42, radius, col)
        p.brace(x - 55, 61, 180, 31, 4, IRON, 3)
    for x in range(68, 987, 89):
        p.portal(x, 190, 80, 147, TONE)
        p.portal(x, 194, 73, 139, K)
        p.portal(x, 198, 65, 130, FIRE)
        p.box(x - 31, 290, 63, 4, IRON)
        p.box(x - 2, 290, 4, 36, IRON)
        if x not in (513, 602):
            p.person(
                x + p.r.randrange(-13, 12),
                169,
                p.r.randrange(77, 112),
                K,
                p.r.choice([-1, 1]),
            )
        p.box(x - 40, 144, 79, 56, K)
        p.rivets(x - 27, 151, 56)
        p.band(x - 29, 162, 58, 23, IRON)
        p.line([(x - 26, 163), (x + 27, 163)], TONE)
        p.rose(x, 174, 9, K)
        p.band(x - 37, 194, 75, 5, INK, RED)
        for j in [37, 40]:
            p.box(x + j, 173, 1.3, 159, TONE)
    for y in [134, 139, 205, 342, 355]:
        p.band(12, y, 998, 5, K, RED if y in [139, 342] else TONE)
    p.oval(512, 363, 508, 18, K)
    p.band(12, 351, 999, 15, K)
    p.band(135, 368, 765, 23, K)
    for x in range(144, 892, 16):
        p.box(x, 375, 12, 9, BONE)
    for x in [5, 1016]:
        p.band(x - 2, 94, 4, 220, K)
        for y in range(100, 162, 13):
            p.box(x - 8, y, 18, 3, IRON)
    p.line([(3, 367), (1021, 367)], TONE, 2)
    return p.image


def stacks():
    p = Print(2048, 1024, 2)
    for row in range(2):
        x = -7
        while x < 2048:
            w = p.r.randint(31, 110)
            y = p.r.randint(160, 590) - row * 91
            col = IRON if row == 0 else K
            p.box(x, 0, w + 2, y, col)
            p.band(x - 3, y, w + 7, 7, col)
            p.box(x + w * 0.75, y, 4, 44, col)
            for j in range(1, int(w / 12)):
                for k in range(54, y - 27, 17):
                    lamp = p.r.choice([FIRE, K, K, IRON, TONE])
                    p.box(x + j * 12, k, 6, 11, lamp)
                    p.box(x + j * 12, k + 7, 6, 1, col)
            if p.r.random() < 0.42:
                height = p.r.randint(66, 246)
                p.poly([(x, y), (x + w * 0.54, y + height), (x + w, y)], col)
                p.line(
                    [(x + w * 0.54, y + height + 24), (x + w * 0.54, y + height - 30)],
                    col,
                    2,
                )
                p.disc(x + w * 0.54, y + height + 24, 2, RED)
                p.rose(x + w * 0.51, y + 15, w * 0.17, TONE)
            x += w
    for x in [153, 572, 989, 1699, 1811]:
        h = p.r.randrange(573, 892)
        p.poly([(x - 36, 0), (x - 16, h), (x + 17, h), (x + 44, 0)], K)
        p.box(x - 21, h - 48, 42, 10, INK)
        for j in range(0, h, 16):
            p.line([(x - 4, j), (x + 12, j)], TONE, 1)
        for j in range(3):
            p.band(x - 23, h - 14 + j * 6, 46, 5, K, TONE)
    for x, y in [(389, 937), (1374, 839)]:
        p.box(x - 52, 0, 104, y - 190, K)
        for i in range(-2, 3):
            p.portal(x + 17 * i, y - 387, 11, 168, FIRE)
            p.box(x + 17 * i, y - 375, 4, 129, K)
            p.poly(
                [
                    (x + i * 22 - 14, y - 190),
                    (x + i * 22, y - 44 * abs(i)),
                    (x + i * 22 + 14, y - 190),
                ],
                K,
            )
        p.rose(x, y - 426, 33, LIGHT)
        p.band(x - 65, y - 204, 130, 10, IRON)
        p.cable(x, y - 160, 648, -211, 128, K, 2)
    return p.image


def span():
    p = Print(1024, 1024)
    # Trestle deck at 824, deep masonry piers below and a line of hanging wires above.
    for x in [0, 512]:
        p.box(x, 0, 50, 755, K)
        p.box(x + 462, 0, 50, 755, K)
        for width in [58, 61, 82]:
            p.box(x + 5, 4, width - 54, 686, IRON)
            p.box(x + 458, 4, width - 54, 686, IRON)
        p.box(x, 720, 512, 89, K)
        for j in range(45):
            a = j * pi / 44
            xx = 256 + 215 * cos(a)
            yy = 480 + 213 * sin(a)
            p.line([(x + xx, yy), (x + xx, 731)], K, 18)
            p.line([(x + xx, yy + 10), (x + xx, 729)], IRON, 1)
        for j in (203, 213, 216, 241):
            p.line(
                [
                    (x + 256 + j * cos(t * pi / 80), 480 + j * sin(t * pi / 80))
                    for t in range(81)
                ],
                TONE if j == 216 else K,
                2 if j == 216 else 5,
            )
        p.brace(x, 732, 512, 59, 9, IRON, 6)
        p.rose(x + 256, 712, 12, RED)
        p.box(x, 794, 7, 68, K)
        for j in range(0, 506, 28):
            p.box(x + j, 804, 4, 39, K)
    for j in [801, 814, 822, 842]:
        p.band(0, j, 1024, 5, K, TONE)
    p.box(212, 822, 13, 202, K)
    p.box(201, 820, 35, 37, K)
    p.line([(198, 891), (289, 1006), (437, 1006)], K, 6)
    p.brace(226, 989, 205, 16, 11, K, 2)
    p.box(387, 965, 6, 46, IRON)
    for i in [0, 1]:
        p.cable(-634, 993 + i * 23, 1024, 0, 41, K, 1.8)
        p.cable(390, 993 + i * 23, 1024, 0, 41, K, 1.8)
    return p.image


def vault():
    p = Print(1024, 1024)
    for x in (0, 512):
        for j in range(26):
            k = 242 - j * 2
            p.line(
                [
                    (x + 256 + k * cos(t * pi / 80), 516 + k * 1.52 * sin(t * pi / 80))
                    for t in range(81)
                ],
                TONE if j % 8 == 0 else K,
                3,
            )
        p.box(x, 0, 63, 546, K)
        p.box(x + 450, 0, 63, 546, K)
        for j in [3, 18, 39, 57, 455, 482, 501]:
            p.box(x + j, 0, 2, 536, TONE)
        for j in range(8):
            p.band(x, 483 + j * 8, 68, 7, K)
        p.brace(x + 3, 538, 507, 333, 14, K, 3)
        p.rose(x + 256, 665, 112, K)
        p.rose(x + 256, 666, 68, IRON)
        p.disc(x + 256, 667, 13, RED)
        p.cable(x + 22, 573, 478, 0, 215, K, 3)
        p.line([(x + 256, 365), (x + 256, 261)], K, 3)
        p.portal(x + 256, 211, 37, 55, K)
        p.portal(x + 256, 218, 29, 41, FIRE)
        p.box(x + 253, 217, 5, 43, IRON)
        p.box(x + 233, 217, 48, 5, K)
    p.box(0, 871, 1024, 153, K)
    p.brace(0, 885, 1024, 123, 9, IRON, 11)
    return p.image


def passenger():
    p = Print(256, 256, 4)
    p.person(76, 2, 221, K)
    p.person(190, 2, 171, K, -1)
    return p.image


def negatives():
    return {
        "engine": engine,
        "coach": coach,
        "stacks": stacks,
        "trestle": span,
        "vault": vault,
        "passenger": passenger,
    }
