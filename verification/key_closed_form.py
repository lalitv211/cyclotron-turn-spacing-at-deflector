# Fixed-frequency cyclotron with a uniform field: distance between the last two turns at the deflector.
# The oscillator keeps the frequency q B / (2 pi m). A proton of kinetic energy T takes (1 + T / m c^2) times longer
# over each half turn than the oscillator takes over half a period, so it reaches the gap later and later.
# With n the number of gap crossings and phi the lag behind the peak of the voltage:
#   d phi / d n = pi T / (m c^2),   d T / d n = q V cos(phi)
# so cos(phi) d phi = pi T dT / (q V m c^2), and with phi = 0 at the start
#   sin(phi) = pi T^2 / (2 q V m c^2).
# One turn at the end adds 2 q V cos(phi), and the radius grows as dr / r = dp / p.
import math
mc2 = 938.272            # proton rest energy, MeV
c = 299.792458           # p c in MeV for 1 T m of B r, per unit charge
B, R, V = 1.00, 0.240, 0.0180   # T, m, MeV gained at the peak in one crossing
pc = c * B * R
T = math.sqrt(pc * pc + mc2 * mc2) - mc2
print("p c at the deflector = %.3f MeV, kinetic energy T = %.4f MeV, T / m c^2 = %.5f" % (pc, T, T / mc2))
print("extra time per half turn at the end, as phase: pi T / m c^2 = %.5f rad (%.3f degrees)" % (math.pi * T / mc2, math.degrees(math.pi * T / mc2)))
s = math.pi * T * T / (2 * V * mc2)
phi = math.asin(s)
print("sin(phi) = pi T^2 / (2 q V m c^2) = %.4f, phi = %.2f degrees, cos(phi) = %.4f" % (s, math.degrees(phi), math.cos(phi)))
gain = 2 * V * math.cos(phi)
print("energy added in the last turn = %.2f keV (36.00 keV with every crossing at the peak)" % (gain * 1e3))
dr_simple = R * gain / (2 * T)
dr = R * gain * (T + mc2) / (T * T + 2 * T * mc2)
print("distance between the last two turns: R dT / (2 T) = %.4f mm; with dr / r = dp / p exactly = %.4f mm" % (dr_simple * 1e3, dr * 1e3))
print("key, two significant digits: %.2g mm" % (dr * 1e3))
