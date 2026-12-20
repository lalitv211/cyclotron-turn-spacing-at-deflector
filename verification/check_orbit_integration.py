# Third check: the orbit itself, integrated step by step, with a gap of finite width that is then made narrower.
# Relativistic motion of a proton in a uniform field B along z. Between x = -g/2 and x = +g/2 there is the field
# E_x = (V0 / g) cos(w t) of the dees, with w = q B / m. The proton starts in the middle of the gap with very little
# energy, at the moment when the voltage is at its peak. Units: lengths in c / w, times in 1 / w, momenta in m c.
# In these units the half turn of a slow proton takes pi. The step is made 400 times finer near the gap, so that the
# crossing of the gap is resolved at every energy.
import math
mc2 = 938.272; c = 299.792458
B, R, V0 = 1.00, 0.240, 0.0180
L = mc2 / (c * B)                 # c / w in metres
Rn = R / L
def run(gap_mm):
    g = gap_mm * 1e-3 / L
    eps = V0 / mc2 / g            # q E / (m c w) inside the gap
    dt_far = 2 * math.pi / 3000; dt_near = dt_far / 400
    def f(s, tt):
        xx, yy, uxx, uyy = s
        gam = math.sqrt(1 + uxx * uxx + uyy * uyy)
        ex = eps * math.cos(tt) if abs(xx) < g / 2 else 0.0
        return (uxx / gam, uyy / gam, ex + uyy / gam, -uxx / gam)
    s = (0.0, 0.0, 1.0e-5, 0.0); t = 0.0
    right = []; prev_ux = s[2]
    while True:
        v = math.hypot(s[2], s[3])            # speed in units of c, near enough
        dt = dt_near if abs(s[0]) < g / 2 + 2 * v * dt_far else dt_far
        k1 = f(s, t)
        k2 = f(tuple(s[i] + 0.5 * dt * k1[i] for i in range(4)), t + 0.5 * dt)
        k3 = f(tuple(s[i] + 0.5 * dt * k2[i] for i in range(4)), t + 0.5 * dt)
        k4 = f(tuple(s[i] + dt * k3[i] for i in range(4)), t + dt)
        s = tuple(s[i] + dt * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(4)); t += dt
        if prev_ux > 0 and s[2] <= 0 and s[0] > 0:      # outermost point in the dee at x > 0
            p = math.hypot(s[2], s[3]); right.append((s[0], p))
            if p >= Rn: break
        prev_ux = s[2]
    xs = [a[0] * L * 1e3 for a in right]
    Tl = (math.sqrt(1 + right[-1][1] ** 2) - 1) * mc2; Tp = (math.sqrt(1 + right[-2][1] ** 2) - 1) * mc2
    print("gap %.2f mm: %d turns, last turn adds %.2f keV, distance between the last two turns %.4f mm (one turn earlier %.4f mm)"
          % (gap_mm, len(right), (Tl - Tp) * 1e3, xs[-1] - xs[-2], xs[-2] - xs[-3]))
for gap in (1.0, 0.3, 0.1):
    run(gap)
print("closed form for a very narrow gap: last turn adds 25.50 keV, distance 1.11 mm; every crossing at the peak would give 36.00 keV and 1.57 mm")
