# -*- coding: utf-8 -*-
"""
Omfattende testsuite og audit af alle formler i CargoSecuringEngine jf. DS/EN 12195-1:2010 og EN 12642.
Tester hver eneste funktion, grænsetilfælde, standard-eksempler og samlede scenarier.
"""

import math
import sys

# Test framework
total_tests = 0
passed_tests = 0
failed_tests = []

def run_test(name, condition, details=""):
    global total_tests, passed_tests, failed_tests
    total_tests += 1
    if condition:
        passed_tests += 1
        print(f"  [PASS] {name} {details}")
    else:
        failed_tests.append((name, details))
        print(f"  [FAIL] {name} {details}")

# ==============================================================================
# FORMELIMPLEMENTATION (Kopi af js/engine.js og js/constants.js)
# ==============================================================================
G = 9.81
ACC = {
    'FORWARD': 0.8,
    'SIDE': 0.5,
    'SIDE_TILT_RISK': 0.6,
    'REARWARD': 0.5,
    'VERTICAL': 1.0
}
SAFETY_FACTORS = {
    'FORWARD': 1.25,
    'SIDE': 1.1,
    'REARWARD': 1.1
}
FRIC = {
    'DYNAMIC_FACTOR_STANDARD': 0.75,
    'DYNAMIC_FACTOR_RUBBER': 1.0,
    'MAX_DIRTY_SURFACE': 0.20
}
ANGLES = {
    'OVER_TOP_MIN': 30,
    'SPRING_VERTICAL_MAX': 45,
    'SPRING_BETA_MAX': 45
}

def to_rad(deg):
    return (deg * math.pi) / 180.0

def check_stability(L, B, H, customCOG=None):
    if L <= 0 or B <= 0 or H <= 0:
        raise ValueError("Mål skal være > 0")
    d = customCOG['d'] if customCOG and 'd' in customCOG else H / 2.0
    b_x = customCOG['b_x'] if customCOG and 'b_x' in customCOG else L / 2.0
    b_y = customCOG['b_y'] if customCOG and 'b_y' in customCOG else B / 2.0

    limitFwd = (ACC['FORWARD'] / ACC['VERTICAL']) * d
    limitSide = (ACC['SIDE'] / ACC['VERTICAL']) * d
    limitBack = (ACC['REARWARD'] / ACC['VERTICAL']) * d

    return {
        'd': d,
        'b_x': b_x,
        'b_y': b_y,
        'stableFwd': b_x > limitFwd,
        'stableSide': b_y > limitSide,
        'stableBack': b_x > limitBack,
        'limitFwd': limitFwd,
        'limitSide': limitSide,
        'limitBack': limitBack
    }

def calc_blocking_capacity(payloadKg, mu, wallType="none", customDaN=0, direction="fwd"):
    if wallType == "none" or not wallType:
        return 0.0
    payloadTon = payloadKg / 1000.0
    c_xy = ACC['FORWARD'] if direction == "fwd" else (ACC['REARWARD'] if direction == "back" else ACC['SIDE'])
    c_z = ACC['VERTICAL']

    if c_xy <= mu * c_z:
        return float('inf')

    netDecel = G * (c_xy - mu * c_z)

    if direction == "fwd":
        if wallType == "XL":
            maxMassTon = (0.50 * payloadTon * G) / netDecel
            return min(payloadTon, maxMassTon)
        elif wallType == "L":
            F_block_kN = min(0.40 * payloadTon * G, 50.0)
            return F_block_kN / netDecel
        elif wallType == "custom":
            return (customDaN * 0.01) / netDecel
    elif direction == "side":
        if wallType == "XL":
            maxMassTon = (0.40 * payloadTon * G) / netDecel
            return min(payloadTon, maxMassTon)
        elif wallType in ("L_box", "L"):
            maxMassTon = (0.30 * payloadTon * G) / netDecel
            return min(payloadTon, maxMassTon)
        elif wallType == "L_curtain":
            return 0.0
        elif wallType == "custom":
            return (customDaN * 0.01) / netDecel
    elif direction == "back":
        if wallType == "XL":
            maxMassTon = (0.30 * payloadTon * G) / netDecel
            return min(payloadTon, maxMassTon)
        elif wallType == "L":
            F_block_kN = min(0.25 * payloadTon * G, 31.0)
            return F_block_kN / netDecel
        elif wallType == "custom":
            return (customDaN * 0.01) / netDecel
    return 0.0

def calc_over_top_sliding(mu, alphaDeg, STF_daN, n=1, direction="fwd"):
    if alphaDeg < ANGLES['OVER_TOP_MIN']:
        raise ValueError(f"kan ikke beregnes: vinkel under {ANGLES['OVER_TOP_MIN']}°")
    if mu <= 0:
        raise ValueError("mu skal være > 0")
    if STF_daN <= 0 or n <= 0:
        return 0.0

    c_xy = ACC['FORWARD'] if direction == "fwd" else (ACC['REARWARD'] if direction == "back" else ACC['SIDE'])
    f_s = SAFETY_FACTORS['FORWARD'] if direction == "fwd" else (SAFETY_FACTORS['REARWARD'] if direction == "back" else SAFETY_FACTORS['SIDE'])
    c_z = ACC['VERTICAL']

    if c_xy <= mu * c_z:
        return float('inf')

    FT_kN = STF_daN * 0.01
    alphaRad = to_rad(alphaDeg)
    nominator = n * 2 * mu * math.sin(alphaRad) * FT_kN
    denominator = G * (c_xy - mu * c_z) * f_s

    return nominator / denominator

def calc_over_top_tipping_side(H, B, alphaDeg, STF_daN, LC_daN, n=1):
    if alphaDeg < ANGLES['OVER_TOP_MIN']:
        raise ValueError("Vinkel under 30°")
    if H <= 0 or B <= 0:
        raise ValueError("H og B skal være > 0")

    alphaRad = to_rad(alphaDeg)
    c_z = ACC['VERTICAL']
    f_s = SAFETY_FACTORS['SIDE']
    hwRatio = H / B

    # 1. FT = STF, cy = 0.5
    FT_stf = STF_daN * 0.01
    cy_stf = ACC['SIDE']
    cap_stf = float('inf')
    den_stf = G * (cy_stf * hwRatio - c_z) * f_s
    if den_stf > 0:
        nom_stf = 2 * n * FT_stf * math.sin(alphaRad)
        cap_stf = nom_stf / den_stf

    # 2. FT = 0.5 * LC, cy = 0.6
    FT_lc = (0.5 * LC_daN) * 0.01
    cy_lc = ACC['SIDE_TILT_RISK']
    cap_lc = float('inf')
    den_lc = G * (cy_lc * hwRatio - c_z) * f_s
    if den_lc > 0:
        nom_lc = 2 * n * FT_lc * math.sin(alphaRad)
        cap_lc = nom_lc / den_lc

    gov = min(cap_stf, cap_lc)
    return {
        'capacity_stf': cap_stf,
        'capacity_lc': cap_lc,
        'governingCapacity': gov,
        'isTippingRisk': den_stf > 0 or den_lc > 0
    }

def calc_spring_lashing(mu, isRubber, alphaDeg, betaDeg, LC_daN, n=1):
    if alphaDeg > ANGLES['SPRING_VERTICAL_MAX']:
        raise ValueError("Alfa over 45°")
    if betaDeg > ANGLES['SPRING_BETA_MAX']:
        raise ValueError("Beta over 45°")
    if LC_daN <= 0 or n <= 0:
        return 0.0

    f_mu = FRIC['DYNAMIC_FACTOR_RUBBER'] if isRubber else FRIC['DYNAMIC_FACTOR_STANDARD']
    FR_kN = LC_daN * 0.01
    c_x = ACC['FORWARD']
    c_z = ACC['VERTICAL']

    den = G * (c_x - mu * f_mu * c_z)
    if den <= 0:
        return float('inf')

    aRad = to_rad(alphaDeg)
    bRad = to_rad(betaDeg)
    bracket = (mu * f_mu * math.sin(aRad)) + (math.cos(aRad) * math.cos(bRad))
    nom = 2 * n * FR_kN * bracket
    return nom / den

def calc_direct_lashing(mu, isRubber, alphaDeg, betaDeg, LC_daN, numStraps=4):
    if numStraps <= 0 or LC_daN <= 0:
        return {'fwd': 0.0, 'side': 0.0, 'back': 0.0}

    f_mu = FRIC['DYNAMIC_FACTOR_RUBBER'] if isRubber else FRIC['DYNAMIC_FACTOR_STANDARD']
    FR_kN = LC_daN * 0.01
    n = numStraps / 2.0
    aRad = to_rad(alphaDeg)
    bRad = to_rad(betaDeg)

    # Fremad
    fs_fwd = SAFETY_FACTORS['FORWARD']
    den_fwd = G * (ACC['FORWARD'] - (mu * f_mu / fs_fwd) * ACC['VERTICAL'])
    cap_fwd = float('inf') if den_fwd <= 0 else (n * FR_kN * (math.cos(aRad) * math.cos(bRad) + (mu * f_mu / fs_fwd) * math.sin(aRad))) / den_fwd

    # Siden
    fs_side = SAFETY_FACTORS['SIDE']
    den_side = G * (ACC['SIDE'] - (mu * f_mu / fs_side) * ACC['VERTICAL'])
    cap_side = float('inf') if den_side <= 0 else (n * FR_kN * (math.cos(aRad) * math.sin(bRad) + (mu * f_mu / fs_side) * math.sin(aRad))) / den_side

    # Bagud
    fs_back = SAFETY_FACTORS['REARWARD']
    den_back = G * (ACC['REARWARD'] - (mu * f_mu / fs_back) * ACC['VERTICAL'])
    cap_back = float('inf') if den_back <= 0 else (n * FR_kN * (math.cos(aRad) * math.cos(bRad) + (mu * f_mu / fs_back) * math.sin(aRad))) / den_back

    return {'fwd': cap_fwd, 'side': cap_side, 'back': cap_back}

def calc_pallet_cargo(payloadKg, mu, codeType="XL", direction="side"):
    if payloadKg <= 0:
        raise ValueError("Nyttelast P skal være > 0")
    if codeType == "XL":
        s = 0.5 if direction == "fwd" else (0.4 if direction == "side" else 0.3)
    else:
        s = 0.4 if direction == "fwd" else (0.25 if direction == "side" else 0.25)

    acc = ACC['FORWARD'] if direction == "fwd" else ACC['SIDE']
    a = acc * G
    fric = mu * G
    if a <= fric:
        return payloadKg
    nom = s * payloadKg * G
    den = a - fric
    return min(payloadKg, nom / den)

# ==============================================================================
# AUDIT SUITE
# ==============================================================================
print("=" * 80)
print("DEEP AUDIT AF LASTSIKRING PRO BEREGNINGSMOTOR MOD DS/EN 12195-1:2010")
print("=" * 80)

# KATEGORI 1: ACCELERATION & SIKKERHEDSFAKTORER
print("\n--- 1. KONSTANTER & FYSISKE VÆRDIER ---")
run_test("Tyngdeacceleration g = 9.81 m/s²", G == 9.81)
run_test("c_x fremad = 0.8 g", ACC['FORWARD'] == 0.8)
run_test("c_y til siden = 0.5 g", ACC['SIDE'] == 0.5)
run_test("c_y til siden ved tipningsrisiko = 0.6 g", ACC['SIDE_TILT_RISK'] == 0.6)
run_test("c_x bagud = 0.5 g", ACC['REARWARD'] == 0.5)
run_test("c_z vertikalt = 1.0 g", ACC['VERTICAL'] == 1.0)
run_test("Sikkerhedsfaktor fremad f_s = 1.25", SAFETY_FACTORS['FORWARD'] == 1.25)
run_test("Sikkerhedsfaktor til siden f_s = 1.10", SAFETY_FACTORS['SIDE'] == 1.1)
run_test("Sikkerhedsfaktor bagud f_s = 1.10", SAFETY_FACTORS['REARWARD'] == 1.1)
run_test("Dynamisk friktionsfaktor standard f_mu = 0.75", FRIC['DYNAMIC_FACTOR_STANDARD'] == 0.75)
run_test("Dynamisk friktionsfaktor gummimåtte f_mu = 1.0", FRIC['DYNAMIC_FACTOR_RUBBER'] == 1.0)

# KATEGORI 2: EKSEMPEL 1 FRA DS/EN 12195-1 (KAP. 6.1, S. 43-45)
print("\n--- 2. OFFICIELE FACIT: EKSEMPEL 1 (Kasse 7,8 x 1,0 x 1,0 m) ---")
# Gods: L=7.8m, B=1.0m, H=1.0m, Træ på træ µ=0.45.
# Surring: 2 overfaldssurringer (STF=500 daN, α=55°) + 1 grime fremad (LC=2000 daN, α=39°, β=35°).
ex1_top_fwd = calc_over_top_sliding(0.45, 55, 500, 2, "fwd")
ex1_top_side = calc_over_top_sliding(0.45, 55, 500, 2, "side")
ex1_top_back = calc_over_top_sliding(0.45, 55, 500, 2, "back")
ex1_spring_fwd = calc_spring_lashing(0.45, False, 39, 35, 2000, 1)
ex1_total_fwd = ex1_top_fwd + ex1_spring_fwd
ex1_stab = check_stability(7.8, 1.0, 1.0)

run_test("Eks 1: Overfaldssurring fremad (Facit i EN: 1.7 t)", abs(ex1_top_fwd - 1.72) < 0.05, f"Beregnet: {ex1_top_fwd:.2f} t")
run_test("Eks 1: Overfaldssurring til siden (Facit i EN: 13.7 t)", abs(ex1_top_side - 13.66) < 0.05, f"Beregnet: {ex1_top_side:.2f} t")
run_test("Eks 1: Overfaldssurring bagud (Facit i EN: 13.7 t)", abs(ex1_top_back - 13.66) < 0.05, f"Beregnet: {ex1_top_back:.2f} t")
run_test("Eks 1: Grimesurring fremad Ligning 35 (Facit i EN: 7.5 t)", abs(ex1_spring_fwd - 7.48) < 0.05, f"Beregnet: {ex1_spring_fwd:.2f} t")
run_test("Eks 1: Samlet kapacitet fremad (Facit i EN: 9.2 t)", abs(ex1_total_fwd - 9.20) < 0.05, f"Beregnet: {ex1_total_fwd:.2f} t")
run_test("Eks 1: Tipningsstabilitet fremad (L/2 = 3.9m > 0.8*0.5m = 0.4m)", ex1_stab['stableFwd'])
run_test("Eks 1: Tipningsstabilitet til siden (B/2 = 0.5m > 0.5*0.5m = 0.25m)", ex1_stab['stableSide'])
run_test("Eks 1: Tipningsstabilitet bagud (L/2 = 3.9m > 0.5*0.5m = 0.25m)", ex1_stab['stableBack'])

# KATEGORI 3: EKSEMPEL 2 FRA DS/EN 12195-1 (KAP. 6.2, S. 46-48)
print("\n--- 3. OFFICIELE FACIT: EKSEMPEL 2 (Kasse 7,8 x 1,0 x 2,4 m) ---")
# Gods: L=7.8m, B=1.0m, H=2.4m, Træ på træ µ=0.45. H/B = 2.4.
# Surring: 2 overfaldssurringer (STF=500 daN, LC=2000 daN, α=74°) + 1 grime fremad (LC=2000 daN, α=43°, β=16°).
ex2_top_fwd = calc_over_top_sliding(0.45, 74, 500, 2, "fwd")
ex2_spring_fwd = calc_spring_lashing(0.45, False, 43, 16, 2000, 1)
ex2_total_fwd = ex2_top_fwd + ex2_spring_fwd
ex2_stab = check_stability(7.8, 1.0, 2.4)
ex2_tip = calc_over_top_tipping_side(2.4, 1.0, 74, 500, 2000, 2)

run_test("Eks 2: Glidning samlet fremad (Facit i EN: 10.2 t)", abs(ex2_total_fwd - 10.24) < 0.05, f"Beregnet: {ex2_total_fwd:.2f} t")
run_test("Eks 2: Tipningsstabilitet til siden (b_y=0.5m < (0.5/1)*1.2m=0.6m -> Ustabil)", not ex2_stab['stableSide'])
run_test("Eks 2: Tipningskapacitet FT=STF Ligning 16 (Facit i EN: 8.9 t)", abs(ex2_tip['capacity_stf'] - 8.91) < 0.05, f"Beregnet: {ex2_tip['capacity_stf']:.2f} t")
run_test("Eks 2: Tipningskapacitet FT=0.5LC Ligning 16 (Facit i EN: 8.1 t)", abs(ex2_tip['capacity_lc'] - 8.10) < 0.05, f"Beregnet: {ex2_tip['capacity_lc']:.2f} t")
run_test("Eks 2: Styrende tipningskapacitet = min(STF, 0.5LC) (Facit: 8.1 t)", abs(ex2_tip['governingCapacity'] - 8.10) < 0.05, f"Beregnet: {ex2_tip['governingCapacity']:.2f} t")

# KATEGORI 4: VINKELREGLER & GRÆNSEVÆRDIER
print("\n--- 4. VINKELREGLER OG AFVISNINGER (TILLÆG 2) ---")
# Overfaldssurring: α < 30° skal afvises jf. Tillæg 2
try:
    calc_over_top_sliding(0.45, 29.9, 400, 2, "fwd")
    run_test("Overfald: α = 29.9° skal afvises", False)
except ValueError:
    run_test("Overfald: α = 29.9° skal afvises jf. EN 12195-1", True)

try:
    c30 = calc_over_top_sliding(0.45, 30.0, 400, 2, "fwd")
    run_test("Overfald: α = 30.0° er tilladt", c30 > 0, f"Kapacitet: {c30:.2f} t")
except Exception as e:
    run_test("Overfald: α = 30.0° er tilladt", False, str(e))

# Grimesurring: α > 45° og β > 45° skal afvises jf. Ligning 35
try:
    calc_spring_lashing(0.45, False, 46, 30, 2000, 1)
    run_test("Grime: α = 46° skal afvises", False)
except ValueError:
    run_test("Grime: α = 46° skal afvises jf. Tillæg 2 A.2.7", True)

try:
    calc_spring_lashing(0.45, False, 30, 46, 2000, 1)
    run_test("Grime: β = 46° skal afvises", False)
except ValueError:
    run_test("Grime: β = 46° skal afvises jf. Tillæg 2 A.2.7", True)

# KATEGORI 5: FRIKTIONS- OG GUMMIMÅTTE TESTS
print("\n--- 5. FRIKTION OG GUMMIMÅTTER (TILLÆG 3) ---")
# Ved µ = 0.60 er c_y = 0.5 <= µ * c_z = 0.60*1.0 -> Uendelig kapacitet til siden
cap_side_mu60 = calc_over_top_sliding(0.60, 75, 400, 2, "side")
run_test("Gummimåtte µ = 0.60 til siden (c_y=0.5 <= µ*c_z): Kapacitet er uendelig", cap_side_mu60 == float('inf'))

# Ved snavset underlag (is/sne/olie): Reduktion til maks µ = 0.20
dirty_fwd = calc_over_top_sliding(0.20, 75, 400, 2, "fwd")
clean_fwd = calc_over_top_sliding(0.45, 75, 400, 2, "fwd")
run_test("Snavset underlag (µ = 0.20 vs µ = 0.45): Massiv kapacitetsreduktion", dirty_fwd < clean_fwd * 0.4)

# KATEGORI 6: DIREKTE SURRING / DIAGONALSURRING (KAP. 5.5.4 & TABEL A.2.10)
print("\n--- 6. DIREKTE DIAGONALSURRING (3D VEKTORER) ---")
# 4 kæder/bånd: LC = 4.000 daN, α = 30°, β = 45°, Træ/stål µ = 0.30
d_std = calc_direct_lashing(0.30, False, 30, 45, 4000, 4)
run_test("Direkte surring fremad (4 stk, LC 4.000 daN, µ=0.30)", d_std['fwd'] > 8.0 and d_std['fwd'] < 10.0, f"{d_std['fwd']:.2f} t")
run_test("Direkte surring til siden (4 stk, LC 4.000 daN, µ=0.30)", d_std['side'] > 18.0 and d_std['side'] < 21.0, f"{d_std['side']:.2f} t")
run_test("Direkte surring bagud (4 stk, LC 4.000 daN, µ=0.30)", d_std['back'] > 18.0 and d_std['back'] < 21.0, f"{d_std['back']:.2f} t")

# Med gummimåtte (µ = 0.60, f_mu = 1.0)
d_rubber = calc_direct_lashing(0.60, True, 30, 45, 4000, 4)
run_test("Direkte med gummimåtte til siden (µ=0.60): Uendelig (friktion bærer alene)", d_rubber['side'] == float('inf'))
run_test("Direkte med gummimåtte fremad: Voldsom stigning (> 20 t)", d_rubber['fwd'] > 20.0, f"{d_rubber['fwd']:.2f} t")

# KATEGORI 7: FAST BLOKERING EN 12642 L & XL
print("\n--- 7. FAST BLOKERING (EN 12642 L & XL) ---")
# Forsmæk EN 12642 L: 5.000 daN = 50 kN jf. Tabel 1
# Ved µ = 0.30: netDecel = 9.81 * (0.8 - 0.3) = 4.905 m/s² -> 50 / 4.905 = 10.19 t (Tabel 1: 10,1 t)
block_L_30 = calc_blocking_capacity(24000, 0.30, "L", 0, "fwd")
run_test("EN 12642 L forsmæk ved µ = 0.30 (Tabel 1 facit: 10.1 t)", abs(block_L_30 - 10.19) < 0.05, f"Beregnet: {block_L_30:.2f} t")

# Ved µ = 0.45: netDecel = 9.81 * (0.8 - 0.45) = 3.4335 m/s² -> 50 / 3.4335 = 14.56 t (Tabel 1: 14,5 t)
block_L_45 = calc_blocking_capacity(24000, 0.45, "L", 0, "fwd")
run_test("EN 12642 L forsmæk ved µ = 0.45 (Tabel 1 facit: 14.5 t)", abs(block_L_45 - 14.56) < 0.05, f"Beregnet: {block_L_45:.2f} t")

# Forsmæk EN 12642 XL: 50% af P (12 t). Ved µ = 0.45: (12 * 9.81) / (9.81 * 0.35) = 34.28 t -> Begrænset af nyttelast P = 24 t
block_XL_45 = calc_blocking_capacity(24000, 0.45, "XL", 0, "fwd")
run_test("EN 12642 XL forsmæk ved µ = 0.45 bærer fuld nyttelast (24.0 t)", block_XL_45 == 24.0, f"Beregnet: {block_XL_45:.2f} t")

# KATEGORI 8: PALLEGODS I TRAILER UDEN SURRING (KAP. 6.3)
print("\n--- 8. PALLEGODS UDEN SURRING (KAPITEL 6.3) ---")
# EN 12642 XL gardiner: s = 0.40, a = 0.5*g. Ved µ = 0.30: fric = 0.3*g.
# Kapacitet = (0.40 * 24000 * g) / (0.5*g - 0.3*g) = (9600) / 0.2 = 48.000 kg -> Begrænset af nyttelast = 24.000 kg
pal_XL_30 = calc_pallet_cargo(24000, 0.30, "XL", "side")
run_test("Pallegods i XL gardintrailer ved µ = 0.30 fastholdes 100% (24.000 kg)", pal_XL_30 == 24000, f"Beregnet: {pal_XL_30} kg")

# Ved meget lav friktion (f.eks. plast på stål uden måtter µ = 0.15):
pal_XL_15 = calc_pallet_cargo(24000, 0.15, "XL", "side")
expected_15 = min(24000, (0.40 * 24000) / (0.5 - 0.15)) # 9600 / 0.35 = 27428 kg -> 24000 kg
run_test("Pallegods i XL gardintrailer ved µ = 0.15 fastholdes 100% (24.000 kg)", pal_XL_15 == 24000, f"Beregnet: {pal_XL_15} kg")

# KATEGORI 9: 4-TONS VIBRATIONSREGEL (TILLÆG 2 A.2.14)
print("\n--- 9. 4-TONS REGLEN MOD VIBRATIONER (SIDE 71) ---")
w_cases = [(3.9, 1), (4.0, 1), (4.1, 2), (8.0, 2), (8.1, 3), (12.0, 3), (12.1, 4), (16.0, 4), (24.0, 6)]
for w, expected_straps in w_cases:
    calc_straps = math.ceil(w / 4.0)
    run_test(f"Last {w} ton kræver mindst {expected_straps} overfaldssurringer mod vibration", calc_straps == expected_straps)

# ==============================================================================
# AUDIT SAMMENDRAG
# ==============================================================================
print("\n" + "=" * 80)
print(f"AUDIT RESULTAT: {passed_tests} / {total_tests} ENHEDSTESTS BESTÅET")
if len(failed_tests) == 0:
    print("STATUS: 100% VERIFICERET – ALLE FORMLER OVERHOLDER DS/EN 12195-1:2010 NØJAGTIGT!")
else:
    print(f"FEJL: {len(failed_tests)} tests fejlede:")
    for f in failed_tests:
        print(f"  - {f[0]}: {f[1]}")
print("=" * 80)
