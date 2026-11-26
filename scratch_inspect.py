import math

# Replicate engine in Python to inspect exact behavior
class TestEngine:
    G = 9.81
    c_x = 0.8
    c_y = 0.5
    c_z = 1.0

    def calcOverTopSliding(self, mu, alphaDeg, STF, n, direction="fwd"):
        f_mu = 0.75
        c_xy = self.c_x if direction == "fwd" else (0.5 if direction == "back" else self.c_y)
        den = self.G * (c_xy - mu * f_mu * self.c_z)
        if den <= 0: return float('inf')
        FT_kN = STF * 0.01
        sinA = math.sin(math.radians(alphaDeg))
        nom = n * 2 * FT_kN * mu * f_mu * sinA
        return nom / den

    def calcSpring(self, mu, isRubber, alphaDeg, betaDeg, LC, n=1):
        f_mu = 0.75 if not isRubber else 1.0
        den = self.G * (self.c_x - mu * f_mu * self.c_z)
        if den <= 0: return float('inf')
        FR_kN = LC * 0.01
        aRad = math.radians(alphaDeg)
        bRad = math.radians(betaDeg)
        nom = 2 * n * FR_kN * (mu * f_mu * math.sin(aRad) + math.cos(aRad) * math.cos(bRad))
        return nom / den

    def eval(self, config):
        wTon = config['weightKg'] / 1000.0
        mu = config['mu']
        nOver = config['overTopCount']
        nSpring = config['springCount']
        
        capOverFwd = self.calcOverTopSliding(mu, config['overTopAlpha'], config['overTopSTF'], nOver, "fwd")
        capOverSide = self.calcOverTopSliding(mu, config['overTopAlpha'], config['overTopSTF'], nOver, "side")
        capSpring = self.calcSpring(mu, False, config['springAlpha'], config['springBeta'], config['springLC'], nSpring) if nSpring > 0 else 0
        
        totFwd = capOverFwd + capSpring
        totSide = capOverSide
        
        print(f"Weight: {wTon} t")
        print(f"Fwd OverTop: {capOverFwd:.2f} t, Spring: {capSpring:.2f} t, Total Fwd: {totFwd:.2f} t")
        print(f"Side OverTop: {capOverSide:.2f} t, Total Side: {totSide:.2f} t")
        print(f"Limiting: min(Fwd={totFwd:.2f}, Side={totSide:.2f}) -> {min(totFwd, totSide):.2f} t")

eng = TestEngine()
print("--- Standard config with no front wall ---")
eng.eval({
    'weightKg': 8000, 'mu': 0.45,
    'overTopCount': 2, 'overTopAlpha': 75, 'overTopSTF': 400,
    'springCount': 1, 'springAlpha': 39, 'springBeta': 35, 'springLC': 2000
})

print("\n--- Example 1 (mu=0.45, 9200kg) ---")
eng.eval({
    'weightKg': 9200, 'mu': 0.45,
    'overTopCount': 2, 'overTopAlpha': 55, 'overTopSTF': 500,
    'springCount': 1, 'springAlpha': 39, 'springBeta': 35, 'springLC': 2000
})
