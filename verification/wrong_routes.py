# Values that cruder routes give, for the list of wrong answers. Each is computed, none is the key.
import math
mc2 = 938.272; c = 299.792458; e = 1.602176634e-19; mp = 1.67262192e-27
B, R, V = 1.00, 0.240, 0.0180
pc = c * B * R
T = math.sqrt(pc * pc + mc2 * mc2) - mc2
Tn = pc * pc / (2 * mc2)
print("non-relativistic energy at the deflector (q B R)^2 / 2m = %.4f MeV" % Tn)
print("A. every crossing at the peak, one turn adds 2 q V: R q V / T = %.3f mm" % (R * V / Tn * 1e3))
print("B. the same, but one crossing apart (half a turn): %.3f mm" % (R * V / (2 * Tn) * 1e3))
s = math.pi * T * T / (2 * V * mc2)
print("C. the right lag, but half a turn apart: %.3f mm" % (R * V * math.sqrt(1 - s * s) / (2 * T) * 1e3))
s2 = s / 2
print("D. lag counted once per turn, not once per half turn: sin = %.4f, distance %.3f mm" % (s2, R * 2 * V * math.sqrt(1 - s2 * s2) / (2 * T) * 1e3))
phi_lin = math.pi * T * T / (2 * V * mc2)
print("E. lag summed with every crossing still giving q V (phi = pi T^2 / 2 q V m c^2 = %.4f rad): distance %.3f mm" % (phi_lin, R * 2 * V * math.cos(phi_lin) / (2 * T) * 1e3))
phi_last = math.pi * T / mc2
print("F. only the lag of the last half turn counted (%.3f degrees): distance %.3f mm" % (math.degrees(phi_last), R * 2 * V * math.cos(phi_last) / (2 * T) * 1e3))
s3 = 2 * s
print("G. lag counted twice per half turn: sin = %.3f, larger than 1, so no value" % s3)
print("H. gain per crossing taken as the mean of the cosine over a half cycle, 2/pi of q V: %.3f mm" % (R * 2 * V * (2 / math.pi) / (2 * Tn) * 1e3))
print("key for comparison: %.3f mm" % (R * 2 * V * math.sqrt(1 - s * s) / (2 * T) * 1e3))
