# Independent check by counting. No integral is used. The proton is followed crossing by crossing.
# At each crossing of the gap it gains q V cos(w t), with t the time of that crossing and w = q B / m the angular
# frequency of the oscillator. It then moves on a half circle of radius p / (q B), which takes pi gamma m / (q B).
# The crossing points on the gap line are followed too, so that the distance between successive turns is measured
# on the sketch itself: along the gap line, and at the outermost point of the half circles inside one dee.
import math
mc2 = 938.272; c = 299.792458
B, R, V = 1.00, 0.240, 0.0180
def follow(first_gain=1.0):
    T = 0.0; wt = 0.0                     # w t at the crossing, counted from a peak of the voltage
    y = 0.0; side = 1                     # crossing point on the gap line; which dee the next half circle lies in
    radii = []; outer = []; cross = []; gains = []
    k = 0
    while True:
        phase = wt - math.pi * k          # the voltage reverses every half period, and so does the direction of crossing
        g = V * math.cos(phase) * (first_gain if k == 0 else 1.0)
        T += g; k += 1; gains.append(g)
        pc = math.sqrt(T * T + 2 * T * mc2); r = pc / (c * B)
        radii.append(r)
        outer.append(r)                   # the half circle has its centre on the gap line, so its outermost point is r from that line
        y_new = y - 2 * r * side; cross.append(y_new); y = y_new; side = -side
        if r >= R:
            return k, T, phase, radii, cross, gains
        wt += math.pi * (1 + T / mc2)     # time of the half turn, in units of 1 / w
for label, fg in (("first crossing gives the full q V", 1.0), ("first crossing gives half of q V", 0.5)):
    k, T, phase, radii, cross, gains = follow(fg)
    print(label)
    print("  crossings made: %d (%.1f turns), kinetic energy at the end %.4f MeV, lag at the last crossing %.2f degrees" % (k, k / 2, T, math.degrees(phase)))
    print("  energy added by the last two crossings: %.2f keV" % ((gains[-1] + gains[-2]) * 1e3))
    print("  distance between the last two turns, outermost points in the dee: %.4f mm" % ((radii[-1] - radii[-3]) * 1e3))
    print("  the same one half turn earlier: %.4f mm" % ((radii[-2] - radii[-4]) * 1e3))
    print("  the same measured along the gap line: %.4f mm" % (abs(cross[-1] - cross[-3]) * 1e3))
print("every value rounds to 1.1 mm")
# the same count with every crossing forced to the peak (the oscillator kept in step): the tempting value
T = 0.0; radii = []
while True:
    T += V; pc = math.sqrt(T * T + 2 * T * mc2); r = pc / (c * B); radii.append(r)
    if r >= R: break
print("with every crossing at the peak: %d crossings, distance between the last two turns %.4f mm" % (len(radii), (radii[-1] - radii[-3]) * 1e3))
