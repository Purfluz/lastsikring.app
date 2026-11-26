import math

CX_FWD = 0.8
CX_BACK = 0.5
CY_SIDE = 0.5
CZ = 1.0
G = 9.81
FS_FWD = 1.0
FS_BACK = 1.0
FS_SIDE = 1.0
F_MU_STD = 0.75

def rad(d): return (d * math.pi) / 180.0

def calc_over_top(mu, alpha, stf, n, direction):
    c_xy = CX_FWD if direction == 'fwd' else (CX_BACK if direction == 'back' else CY_SIDE)
    fs = FS_FWD if direction == 'fwd' else (FS_BACK if direction == 'back' else FS_SIDE)
    if c_xy <= mu * CZ: return float('inf')
    FT = stf * 0.01
    nom = n * 2 * mu * math.sin(rad(alpha)) * FT
    den = G * (c_xy - mu * CZ) * fs
    return nom / den

def calc_spring(mu, is_rubber, alpha, beta, lc, n):
    f_mu = F_MU_STD
    FR = lc * 0.01
    den = G * (CX_FWD - mu * f_mu * CZ)
    if den <= 0: return float('inf')
    nom = 2 * n * FR * (mu * f_mu * math.sin(rad(alpha)) + math.cos(rad(alpha)) * math.cos(rad(beta)))
    return nom / den

# Default setup: mu=0.45, 2 overfald (alpha=75, STF=400), 1 grime (alpha=39, beta=35, LC=2000)
top_fwd = calc_over_top(0.45, 75, 400, 2, 'fwd')
top_side = calc_over_top(0.45, 75, 400, 2, 'side')
top_back = calc_over_top(0.45, 75, 400, 2, 'back')
spring_fwd = calc_spring(0.45, False, 39, 35, 2000, 1)

print('Top Fwd:', round(top_fwd, 2))
print('Spring Fwd:', round(spring_fwd, 2))
print('Total Fwd:', round(top_fwd + spring_fwd, 2))
print('Top Side:', round(top_side, 2))
print('Top Back:', round(top_back, 2))
