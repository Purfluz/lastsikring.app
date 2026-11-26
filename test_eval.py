import math

# Load engine.js and parse its math
with open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\constants.js', encoding='utf-8') as f:
    const_code = f.read()

with open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\engine.js', encoding='utf-8') as f:
    engine_code = f.read()

# Let's see what evaluateCargoSetup actually does in engine.js:
# We will execute a test in Python mirroring engine.js exactly:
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

    def evaluate(self, config):
        wKg = config.get('weightKg', 0)
        actualWeightTon = wKg / 1000.0
        mu = config.get('mu', 0.45)
        payloadKg = config.get('payloadKg', 24000)
        frontWallType = config.get('frontWallType', 'none')
        sideWallType = config.get('sideWallType', 'none')
        rearWallType = config.get('rearWallType', 'none')
        overTopActive = config.get('overTopActive', True)
        overTopCount = config.get('overTopCount', 2)
        overTopAlpha = config.get('overTopAlpha', 75)
        overTopSTF = config.get('overTopSTF', 400)
        springActive = config.get('springActive', False)
        springCount = config.get('springCount', 0)
        springAlpha = config.get('springAlpha', 39)
        springBeta = config.get('springBeta', 35)
        springLC = config.get('springLC', 2000)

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

        return {
            'actualWeightTon': actualWeightTon,
            'capBlockFwd': capBlockFwd,
            'capFwdOverTop': capFwdOverTop,
            'capSpringFwd': capSpringFwd,
            'totalSecuredFwd': totFwd,
            'totalSecuredSide': totSide,
            'totalSecuredBack': totBack,
            'maxAllowedCargoTon': maxAllowed,
            'isApproved': approved
        }

eng = Engine()
print("1. BEFORE GRIME (springCount=0, frontWall=none):")
res0 = eng.evaluate({'weightKg': 8000, 'mu': 0.45, 'frontWallType': 'none', 'overTopCount': 2, 'springCount': 0})
print("   Fwd:", res0['totalSecuredFwd'], "MaxAllowed:", res0['maxAllowedCargoTon'], "Approved:", res0['isApproved'])

print("\n2. AFTER GRIME (springCount=1, frontWall=none):")
res1 = eng.evaluate({'weightKg': 8000, 'mu': 0.45, 'frontWallType': 'none', 'overTopCount': 2, 'springCount': 1})
print("   Fwd:", res1['totalSecuredFwd'], "MaxAllowed:", res1['maxAllowedCargoTon'], "Approved:", res1['isApproved'])

print("\n3. WITH FRONT WALL XL (frontWall=XL):")
res2 = eng.evaluate({'weightKg': 8000, 'mu': 0.45, 'frontWallType': 'XL', 'overTopCount': 2, 'springCount': 0})
print("   Before grime: Fwd:", res2['totalSecuredFwd'], "MaxAllowed:", res2['maxAllowedCargoTon'], "Approved:", res2['isApproved'])
res3 = eng.evaluate({'weightKg': 8000, 'mu': 0.45, 'frontWallType': 'XL', 'overTopCount': 2, 'springCount': 1})
print("   After grime:  Fwd:", res3['totalSecuredFwd'], "MaxAllowed:", res3['maxAllowedCargoTon'], "Approved:", res3['isApproved'])

print('\n4. WITH mu=0.30 and frontWall=XL:')
r0 = eng.evaluate({'weightKg': 8000, 'mu': 0.30, 'frontWallType': 'XL', 'overTopCount': 2, 'springCount': 0})
print('Before grime: Fwd:', round(r0['totalSecuredFwd'], 2), 'Side:', round(r0['totalSecuredSide'], 2), 'MaxAllowed:', round(r0['maxAllowedCargoTon'], 2), 'Approved:', r0['isApproved'])
r1 = eng.evaluate({'weightKg': 8000, 'mu': 0.30, 'frontWallType': 'XL', 'overTopCount': 2, 'springCount': 1})
print('After grime:  Fwd:', round(r1['totalSecuredFwd'], 2), 'Side:', round(r1['totalSecuredSide'], 2), 'MaxAllowed:', round(r1['maxAllowedCargoTon'], 2), 'Approved:', r1['isApproved'])
