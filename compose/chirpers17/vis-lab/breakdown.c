// Dielectric breakdown (Niemeyer 1984), point-charge form of Kim, Sewall, Sud and Lin 2007, then a distance field.
// cc -O3 -march=native -ffast-math breakdown.c -o breakdown -lm; ./breakdown out.raw sites seed
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NX 216
#define NY 120
#define NZ 144
#define VX (NX * 2)
#define VY (NY * 2)
#define VZ (NZ * 2)
#define CAP 1600000
static uint64_t s0 = 88172645463325252ull;
static double rnd(void) { s0 ^= s0 << 13; s0 ^= s0 >> 7; s0 ^= s0 << 17; return (s0 >> 11) * (1.0 / 9007199254740992.0); }
static float cx[CAP], cy[CAP], cz[CAP], phi[CAP], weak[CAP], w[CAP];
static int own[CAP];
static uint8_t taken[NX][NY][NZ];
static float weakspot[NX / 6 + 2][NY / 6 + 2][NZ / 6 + 2];
int main(int argc, char **argv) {
    int count = atoi(argv[2]), n = 0, m = 0;
    s0 ^= (uint64_t)atoi(argv[3]) * 0x9E3779B97F4A7C15ull;
    for (int i = 0; i < 64; i++) rnd();
    float *x = malloc(4 * count), *y = malloc(4 * count), *z = malloc(4 * count), *path = calloc(count, 4), *flow = malloc(4 * count);
    int *up = malloc(4 * count), *limb = calloc(count, 4);
    for (size_t i = 0; i < sizeof weakspot / 4; i++) ((float *)weakspot)[i] = rnd();
    float qx = 1, qy = NY / 2, qz = NZ / 2;
    int parent = -1;
    taken[1][NY / 2][NZ / 2] = 1;
    while (m < count) {
        x[m] = qx, y[m] = qy, z[m] = qz, up[m] = parent;
        for (int i = 0; i < n; i++) {
            float a = cx[i] - qx, b = cy[i] - qy, c = cz[i] - qz;
            phi[i] += 1 - .5f / sqrtf(a * a + b * b + c * c);
        }
        for (int i = -1; i < 2; i++) for (int j = -1; j < 2; j++) for (int k = -1; k < 2; k++) {
            int a = qx + i, b = qy + j, c = qz + k;
            if (a < 1 || b < 1 || c < 1 || a >= NX - 1 || b >= NY - 1 || c >= NZ - 1 || taken[a][b][c] || n >= CAP) continue;
            taken[a][b][c] = 1;
            float f = 0;
            for (int s = 0; s <= m; s++) {
                float u = x[s] - a, v = y[s] - b, t = z[s] - c;
                f += 1 - .5f / sqrtf(u * u + v * v + t * t);
            }
            cx[n] = a, cy[n] = b, cz[n] = c, phi[n] = f, own[n] = m;
            weak[n] = .10f * (rnd() + rnd() - 1) + .16f * (weakspot[a / 6][b / 6][c / 6] - .5f) + .12f * a / NX;
            n++;
        }
        m++;
        if (m == count) break;
        float lo = 1e30, hi = -1e30;
        for (int i = 0; i < n; i++) { lo = fminf(lo, phi[i]); hi = fmaxf(hi, phi[i]); }
        double sum = 0;
        float r = 1 / fmaxf(hi - lo, 1e-6f);
        for (int i = 0; i < n; i++) {
            float f = fmaxf((phi[i] - lo) * r + weak[i], 0);
            f *= f; f *= f; f *= f; // eta = 8 on the normalised field
            sum += w[i] = f;
        }
        double pick = rnd() * sum;
        int i = 0;
        for (; i < n - 1; i++) if ((pick -= w[i]) <= 0) break;
        qx = cx[i], qy = cy[i], qz = cz[i], parent = own[i];
        n--;
        cx[i] = cx[n], cy[i] = cy[n], cz[i] = cz[n], phi[i] = phi[n], weak[i] = weak[n], own[i] = own[n];
        if (m % 5000 == 0) fprintf(stderr, "%d sites, %d open\n", m, n);
    }
    float far = 0, top;
    for (int i = 0; i < count; i++) {
        x[i] = x[i] * 2 + 1.7f * (rnd() - .5); y[i] = y[i] * 2 + 1.7f * (rnd() - .5); z[i] = z[i] * 2 + 1.7f * (rnd() - .5);
        flow[i] = 1;
        int u = up[i];
        if (u >= 0) path[i] = path[u] + sqrtf(powf(x[i] - x[u], 2) + powf(y[i] - y[u], 2) + powf(z[i] - z[u], 2));
        far = fmaxf(far, path[i]);
    }
    for (int i = count - 1; i > 0; i--) flow[up[i]] += flow[i];
    top = logf(flow[0]);
    int limbs = 0;
    for (int i = 1; i < count; i++) limb[i] = flow[i] > count / 160 && flow[i] < .62f * flow[up[i]] ? ++limbs : limb[up[i]];
    size_t vox = (size_t)VX * VY * VZ;
    float *vol = calloc(vox, 16);
    for (size_t i = 0; i < vox; i++) vol[4 * i] = 7;
    for (int i = 1; i < count; i++) {
        int u = up[i];
        float ax = x[u], ay = y[u], az = z[u], dx = x[i] - ax, dy = y[i] - ay, dz = z[i] - az, dd = fmaxf(dx * dx + dy * dy + dz * dz, 1e-6f);
        float size = logf(flow[i]) / top, thick = 1.15f * size;
        int lo[3] = {fminf(ax, x[i]) - 6, fminf(ay, y[i]) - 6, fminf(az, z[i]) - 6}, hi[3] = {fmaxf(ax, x[i]) + 7, fmaxf(ay, y[i]) + 7, fmaxf(az, z[i]) + 7}, lim[3] = {VX, VY, VZ};
        for (int c = 0; c < 3; c++) { if (lo[c] < 0) lo[c] = 0; if (hi[c] > lim[c]) hi[c] = lim[c]; }
        for (int c = lo[2]; c < hi[2]; c++) for (int b = lo[1]; b < hi[1]; b++) for (int a = lo[0]; a < hi[0]; a++) {
            float px = a + .5f - ax, py = b + .5f - ay, pz = c + .5f - az, t = fminf(1, fmaxf(0, (px * dx + py * dy + pz * dz) / dd));
            float r = sqrtf(powf(px - t * dx, 2) + powf(py - t * dy, 2) + powf(pz - t * dz, 2)) - thick;
            float *v = vol + 4 * (((size_t)c * VY + b) * VX + a);
            if (r < v[0]) { v[0] = r; v[1] = (path[u] + t * (path[i] - path[u])) / far; v[2] = limb[i] + .96f * size; v[3] = (float)i / count; }
        }
    }
    FILE *f = fopen(argv[1], "wb");
    int head[4] = {VX, VY, VZ, limbs + 1};
    fwrite(head, 4, 4, f);
    _Float16 *half = malloc(vox * 8);
    for (size_t i = 0; i < vox * 4; i++) half[i] = vol[i];
    fwrite(half, 2, vox * 4, f);
    fclose(f);
    fprintf(stderr, "%d limbs\n", limbs + 1);
}
