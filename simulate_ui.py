import math

class Engine:
    G = 9.81
    ACC = {'FORWARD': 0.8, 'REARWARD': 0.5, 'SIDE': 0.5, 'VERTICAL': 1.0, 'SIDE_TILT': 0.6}
    SF = {'FORWARD': 1.0, 'REARWARD': 1.0, 'SIDE': 1.0}
    FRIC = {'DYNAMIC_FACTOR_STANDARD': 0.75, 'DYNAMIC_FACTOR_RUBBER': 1.0, 'MAX_DIRTY_SURFACE': 0.20}
    ANGLES = {'OVER_TOP_MIN': 30, 'OVER_TOP_REDUCED_MAX': 75, 'OVER_TOP_OPTIMAL_MIN': 75,
              'SPRING_VERTICAL_MAX': 45, 'SPRING_BETA_MAX': 45}

    def toRadians(self, d): return (d * math.pi) / 180.0

    def calcBlockingCapacity(self, payloadKg, mu, wallType, customDaN, direction):
        if wallType == "none" or not wallType: return 0
        payloadTon = payloadKg / 1000.0
        c_xy = self.ACC['FORWARD'] if direction == "fwd" else (self.ACC['REARWARD'] if direction == "back" else self.ACC['SIDE'])
        c_z = self.ACC['VERTICAL']
        if c_xy <= mu * c_z: return float('inf')
        netDecel = self.G * (c_xy - mu * c_z)
        if direction == "fwd":
            if wallType == "XL":
                maxMassTon = (0.50 * payloadTon * self.G) / netDecel
                return min(payloadTon, maxMassTon)
            elif wallType == "L":
                F_block_kN = min(0.40 * payloadTon * self.G, 50.0)
                return F_block_kN / netDecel
            elif wallType == "custom":
                return (customDaN * 0.01) / netDecel
        elif direction == "side":
            if wallType == "XL":
                maxMassTon = (0.40 * payloadTon * self.G) / netDecel
                return min(payloadTon, maxMassTon)
            elif wallType in ("L_box", "L"):
                maxMassTon = (0.30 * payloadTon * self.G) / netDecel
                return min(payloadTon, maxMassTon)
            elif wallType == "custom":
                return (customDaN * 0.01) / netDecel
        elif direction == "back":
            if wallType == "XL":
                maxMassTon = (0.30 * payloadTon * self.G) / netDecel
                return min(payloadTon, maxMassTon)
            elif wallType == "L":
                F_block_kN = min(0.25 * payloadTon * self.G, 31.0)
                return F_block_kN / netDecel
            elif wallType == "custom":
                return (customDaN * 0.01) / netDecel
        return 0

    def calcOverTopSlidingCapacity(self, mu, alphaDeg, STF_daN, n, direction="fwd"):
        c_xy = self.ACC['FORWARD'] if direction == "fwd" else (self.ACC['REARWARD'] if direction == "back" else self.ACC['SIDE'])
        f_s = self.SF['FORWARD'] if direction == "fwd" else (self.SF['REARWARD'] if direction == "back" else self.SF['SIDE'])
        c_z = self.ACC['VERTICAL']
        if c_xy <= mu * c_z: return float('inf')
        FT_kN = STF_daN * 0.01
        alphaRad = self.toRadians(alphaDeg)
        nom = n * 2 * mu * math.sin(alphaRad) * FT_kN
        den = self.G * (c_xy - mu * c_z) * f_s
        return nom / den

    def calcSpringLashingCapacity(self, mu, isRubber, alphaDeg, betaDeg, LC_daN, n=1):
        f_mu = self.FRIC['DYNAMIC_FACTOR_RUBBER'] if isRubber else self.FRIC['DYNAMIC_FACTOR_STANDARD']
        FR_kN = LC_daN * 0.01
        c_x = self.ACC['FORWARD']
        c_z = self.ACC['VERTICAL']
        den = self.G * (c_x - mu * f_mu * c_z)
        if den <= 0: return float('inf')
        aRad = self.toRadians(alphaDeg)
        bRad = self.toRadians(betaDeg)
        bracket = (mu * f_mu * math.sin(aRad)) + (math.cos(aRad) * math.cos(bRad))
        nom = 2 * n * FR_kN * bracket
        return nom / den

    def evaluateCargoSetup(self, config):
        actualWeightTon = config['weightKg'] / 1000.0
        mu = config['mu']
        payloadKg = config['payloadKg']
        frontWallType = config['frontWallType']
        sideWallType = config['sideWallType']
        rearWallType = config['rearWallType']
        overTopActive = config['overTopActive']
        overTopCount = config['overTopCount']
        overTopAlpha = config['overTopAlpha']
        overTopSTF = config['overTopSTF']
        springActive = config['springActive']
        springCount = config['springCount']
        springAlpha = config['springAlpha']
        springBeta = config['springBeta']
        springLC = config['springLC']

        capBlockFwd = self.calcBlockingCapacity(payloadKg, mu, frontWallType, 0, "fwd")
        capBlockSide = self.calcBlockingCapacity(payloadKg, mu, sideWallType, 0, "side")
        capBlockBack = self.calcBlockingCapacity(payloadKg, mu, rearWallType, 0, "back")

        capFwdOverTop = 0
        capSideOverTop = 0
        capBackOverTop = 0
        if overTopCount > 0 and overTopActive:
            capFwdOverTop = self.calcOverTopSlidingCapacity(mu, overTopAlpha, overTopSTF, overTopCount, "fwd")
            capSideOverTop = self.calcOverTopSlidingCapacity(mu, overTopAlpha, overTopSTF, overTopCount, "side")
            capBackOverTop = self.calcOverTopSlidingCapacity(mu, overTopAlpha, overTopSTF, overTopCount, "back")

        capSpringFwd = 0
        if springCount > 0:
            capSpringFwd = self.calcSpringLashingCapacity(mu, False, springAlpha, springBeta, springLC, springCount)

        totFwd = capBlockFwd + capFwdOverTop + capSpringFwd
        totSide = capBlockSide + capSideOverTop
        totBack = capBlockBack + capBackOverTop

        maxAllowed = min(totFwd, totSide, totBack)
        approved = actualWeightTon <= maxAllowed

        limiting = ""
        if maxAllowed == totFwd: limiting = "Fremadrettet kraft (ved hård opbremsning)"
        elif maxAllowed == totSide: limiting = "Glidning til siden (kurvekørsel)"
        else: limiting = "Glidning bagud"

        return {
            'actualWeightTon': actualWeightTon,
            'maxAllowedCargoTon': round(maxAllowed, 2),
            'isApproved': approved,
            'limitingFactor': limiting,
            'breakdown': {
                'capBlockFwd': round(capBlockFwd, 2),
                'capBlockSide': round(capBlockSide, 2),
                'capBlockBack': round(capBlockBack, 2),
                'capFwdOverTop': round(capFwdOverTop, 2),
                'capSpringFwd': round(capSpringFwd, 2),
                'totalSecuredFwd': round(totFwd, 2),
                'capSideOverTop': round(capSideOverTop, 2),
                'capTipSideOverTop': 999,
                'capBackOverTop': round(capBackOverTop, 2),
                'totalSecuredSide': round(totSide, 2),
                'totalSecuredBack': round(totBack, 2)
            }
        }

eng = Engine()

def print_ui(cfg, label):
    print("=" * 60)
    print(label)
    print("=" * 60)
    res = eng.evaluateCargoSetup(cfg)
    print(f"Status Title: {'✓ LASTSIKRING GODKENDT' if res['isApproved'] else '✗ IKKE GODKENDT – UTILSTRÆKKELIG'}")
    print(f"Maksimal tilladt lastvægt: {res['maxAllowedCargoTon']} ton | Aktuel last: {res['actualWeightTon']} ton")
    print(f"Begrænsende faktor: {res['limitingFactor']}")
    print(f"Breakdown Fremad: Total={res['breakdown']['totalSecuredFwd']} t (Blok={res['breakdown']['capBlockFwd']} t, Over={res['breakdown']['capFwdOverTop']} t, Grime={res['breakdown']['capSpringFwd']} t)")
    print(f"Breakdown Siden:  Total={res['breakdown']['totalSecuredSide']} t (Blok={res['breakdown']['capBlockSide']} t, Over={res['breakdown']['capSideOverTop']} t)")
    print(f"Breakdown Bagud:  Total={res['breakdown']['totalSecuredBack']} t (Blok={res['breakdown']['capBlockBack']} t, Over={res['breakdown']['capBackOverTop']} t)")

    parts = []
    if res['breakdown']['capBlockFwd'] > 0:
        parts.append(f"{res['breakdown']['capBlockFwd']} t (forsmæk {cfg['frontWallType']})")
    if res['breakdown']['capFwdOverTop'] > 0 and cfg['overTopCount'] > 0:
        parts.append(f"{res['breakdown']['capFwdOverTop']} t ({cfg['overTopCount']} overfald)")
    if res['breakdown']['capSpringFwd'] > 0 and cfg['springCount'] > 0:
        parts.append(f"{res['breakdown']['capSpringFwd']} t ({cfg['springCount']} grime)")
    print("Regnestykke Fremad text:")
    print(" + ".join(parts) + f" = {res['breakdown']['totalSecuredFwd']} t sikret mod krav på {res['actualWeightTon']} t")

cfg_default_0 = {
    'weightKg': 8000, 'mu': 0.45, 'payloadKg': 24000,
    'frontWallType': 'XL', 'sideWallType': 'none', 'rearWallType': 'none',
    'overTopActive': True, 'overTopCount': 2, 'overTopAlpha': 75, 'overTopSTF': 400,
    'springActive': False, 'springCount': 0, 'springAlpha': 39, 'springBeta': 35, 'springLC': 2000
}

cfg_default_1 = dict(cfg_default_0, springActive=True, springCount=1)

print_ui(cfg_default_0, "SCENARIO 1: DEFAULT (Forsmæk XL, 0 grimer)")
print_ui(cfg_default_1, "SCENARIO 1: DEFAULT WITH 1 GRIME (Forsmæk XL, 1 grime)")

cfg_none_0 = dict(cfg_default_0, frontWallType='none')
cfg_none_1 = dict(cfg_default_1, frontWallType='none')

print_ui(cfg_none_0, "SCENARIO 2: FORSMÆK NONE (0 grimer)")
print_ui(cfg_none_1, "SCENARIO 2: FORSMÆK NONE (1 grime)")
