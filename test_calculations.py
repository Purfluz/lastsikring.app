import math

def calculate_en12195(weight_kg, L, B, H, mu, mode='overfald', stf=400, lc=2500, alpha_deg=75, grime_a=20, grime_b=25, block_fwd=False, block_side=False, is_code_xl=False):
    g = 9.81
    cx_fwd = 0.8
    cy_side = 0.5
    cx_back = 0.5
    cz = 1.0
    
    fs_fwd = 1.25
    fs_side = 1.1
    fs_back = 1.1
    
    # 1. Tipping check (Ligning 3: b_xy > (c_xy / cz) * d)
    d = H / 2.0
    b_x = L / 2.0
    b_y = B / 2.0
    
    tip_fwd = not block_fwd and (b_x <= (cx_fwd / cz) * d)
    tip_side = not block_side and (b_y <= (cy_side / cz) * d)
    
    # 2. Overfaldssurring mod glidning (Ligning 10)
    a_over = math.radians(alpha_deg)
    FT = stf * 0.01 # i kN (1 daN = 0.01 kN)
    
    # Fremad glidning overfald:
    if cx_fwd > mu * cz:
        m_fwd_single_ton = (2 * mu * math.sin(a_over) * FT) / (g * (cx_fwd - mu * cz) * fs_fwd)
        n_over_fwd = math.ceil((weight_kg / 1000.0) / m_fwd_single_ton) if not block_fwd else 0
    else:
        n_over_fwd = 0
        
    # Sidelæns glidning overfald:
    if cy_side > mu * cz:
        m_side_single_ton = (2 * mu * math.sin(a_over) * FT) / (g * (cy_side - mu * cz) * fs_side)
        n_over_side = math.ceil((weight_kg / 1000.0) / m_side_single_ton) if not block_side else 0
    else:
        n_over_side = 0
        
    # Bagud glidning overfald:
    if cx_back > mu * cz:
        m_back_single_ton = (2 * mu * math.sin(a_over) * FT) / (g * (cx_back - mu * cz) * fs_back)
        n_over_back = math.ceil((weight_kg / 1000.0) / m_back_single_ton)
    else:
        n_over_back = 0
        
    # 3. Grimesurring (Ligning 35)
    f_mu = 1.0 if mu >= 0.6 else 0.75 # Tillæg 3 fodnote b: f_mu = 1.0 for gummimåtter
    FR = lc * 0.01 # kN
    ar = math.radians(grime_a)
    br = math.radians(grime_b)
    
    nom_grime = 2 * FR * (mu * f_mu * math.sin(ar) + math.cos(ar) * math.cos(br))
    den_grime = g * (cx_fwd - mu * f_mu * cz)
    if den_grime > 0:
        m_grime_single_ton = nom_grime / den_grime
        n_grime = math.ceil((weight_kg / 1000.0) / m_grime_single_ton) if not block_fwd else 0
    else:
        n_grime = 1
        
    # 4. Overfaldssurring mod tipning til siden (Ligning 16)
    if tip_side:
        den_tip = g * (cy_side * (H / B) - cz) * fs_side
        if den_tip > 0:
            m_tip_single_ton = (2 * FT * math.sin(a_over)) / den_tip
            n_tip_side = math.ceil((weight_kg / 1000.0) / m_tip_single_ton)
        else:
            n_tip_side = 0
    else:
        n_tip_side = 0
        
    return {
        'weight': weight_kg,
        'tip_fwd': tip_fwd,
        'tip_side': tip_side,
        'n_over_fwd': n_over_fwd,
        'n_over_side': n_over_side,
        'n_over_back': n_over_back,
        'n_tip_side': n_tip_side,
        'n_grime': n_grime
    }

scenarios = [
    ('Scenario 1: Let gods (1.500 kg, træ på krydsfiner mu=0.45, 1.2x1.0x1.0m)', 1500, 1.2, 1.0, 1.0, 0.45),
    ('Scenario 2: Standard pallegods (8.000 kg, gummimåtte mu=0.60, 2.4x1.2x1.6m)', 8000, 2.4, 1.2, 1.6, 0.60),
    ('Scenario 3: Tung maskine (16.000 kg, stål mod stål mu=0.15, 4.0x2.0x2.0m)', 16000, 4.0, 2.0, 2.0, 0.15),
    ('Scenario 4: Høj og smal kasse (Væltetest! 5.000 kg, mu=0.45, 2.0x1.0x2.4m)', 5000, 2.0, 1.0, 2.4, 0.45),
    ('Scenario 5: Vinkel 35 deg (5.000 kg, mu=0.45, 1.5x1.2x1.2m)', 5000, 1.5, 1.2, 1.2, 0.45),
]

for name, w, l, b, h, mu in scenarios:
    res = calculate_en12195(w, l, b, h, mu, alpha_deg=35 if '35 deg' in name else 75)
    print(f'*** {name} ***')
    print(f'Vipningsrisiko: Fremad={res["tip_fwd"]} | Sidelæns={res["tip_side"]}')
    print(f'Overfaldssurring: Frem={res["n_over_fwd"]} stk | Side={res["n_over_side"]} stk | Bag={res["n_over_back"]} stk | Mod Væltning={res["n_tip_side"]} stk')
    print(f'Grimesurring fremad: {res["n_grime"]} stk')
    print('------------------------------------------------------------')
