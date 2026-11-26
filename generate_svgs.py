# generate_svgs.py
# Generates high quality, responsive SVG illustrations for the 3 lashing methods

svg_overtop = """<svg viewBox="0 0 650 260" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:#0f172a; display:block; border-radius:14px;">
  <defs>
    <marker id="arr-amber-down" viewBox="0 0 10 10" refX="5" refY="6" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 0 L 5 8 L 9 0 z" fill="#f59e0b"/>
    </marker>
    <marker id="arr-green-lr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 2 L 8 5 L 0 8 z" fill="#10b981"/>
    </marker>
    <linearGradient id="cargoGrad1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>

  <!-- Title & Subtitle -->
  <text x="24" y="28" fill="#f8fafc" font-weight="800" font-size="14" font-family="-apple-system, sans-serif">1. OVERFALDSSURRING (Friktionssurring over toppen)</text>
  <text x="626" y="28" fill="#38bdf8" font-weight="700" font-size="11" text-anchor="end" font-family="-apple-system, sans-serif">Princippet: Friktionsforøgelse</text>

  <!-- Trailer ladbund -->
  <rect x="40" y="200" width="570" height="14" rx="3" fill="#475569" stroke="#64748b" stroke-width="1.5"/>
  <rect x="40" y="214" width="570" height="24" fill="#1e293b"/>
  <!-- Hjul eller understel markering -->
  <circle cx="120" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="150" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="500" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="530" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <text x="325" y="230" fill="#94a3b8" font-size="10" text-anchor="middle" font-family="-apple-system, sans-serif">TRAILERLAD / BUND (Friktion μ mod last)</text>

  <!-- Godset (Palle/Kasse) -->
  <rect x="200" y="80" width="250" height="120" rx="4" fill="url(#cargoGrad1)" stroke="#94a3b8" stroke-width="2"/>
  <!-- Pallebund under godset -->
  <rect x="200" y="190" width="250" height="10" fill="#78350f" stroke="#b45309" stroke-width="1"/>
  <!-- Gods tekst & kryds -->
  <line x1="200" y1="80" x2="450" y2="190" stroke="#334155" stroke-width="1" stroke-dasharray="4,4"/>
  <line x1="200" y1="190" x2="450" y2="80" stroke="#334155" stroke-width="1" stroke-dasharray="4,4"/>
  <rect x="265" y="125" width="120" height="30" rx="6" fill="#0f172a" opacity="0.85"/>
  <text x="325" y="145" fill="#f8fafc" font-size="12" font-weight="700" text-anchor="middle" font-family="-apple-system, sans-serif">LAST / GODS</text>

  <!-- Surringspunkter i ladet -->
  <circle cx="100" cy="200" r="7" fill="#0284c7" stroke="#38bdf8" stroke-width="2"/>
  <circle cx="550" cy="200" r="7" fill="#0284c7" stroke="#38bdf8" stroke-width="2"/>

  <!-- Surringsbånd (Smaragdgrøn #10b981) -->
  <path d="M 100 200 L 200 80 L 450 80 L 550 200" fill="none" stroke="#10b981" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- Skralde på højre side -->
  <rect x="480" y="125" width="28" height="20" rx="3" fill="#f59e0b" stroke="#ffffff" stroke-width="1.5"/>
  <text x="494" y="139" fill="#000000" font-size="9" font-weight="800" text-anchor="middle" font-family="-apple-system, sans-serif">StF</text>

  <!-- Lodrette klemkraft pile på toppen -->
  <line x1="260" y1="42" x2="260" y2="76" stroke="#f59e0b" stroke-width="3" marker-end="url(#arr-amber-down)"/>
  <line x1="325" y1="36" x2="325" y2="76" stroke="#f59e0b" stroke-width="3.5" marker-end="url(#arr-amber-down)"/>
  <line x1="390" y1="42" x2="390" y2="76" stroke="#f59e0b" stroke-width="3" marker-end="url(#arr-amber-down)"/>
  <rect x="245" y="44" width="160" height="18" rx="4" fill="#0f172a" stroke="#f59e0b" stroke-width="1"/>
  <text x="325" y="56" fill="#fbbf24" font-size="10" font-weight="700" text-anchor="middle" font-family="-apple-system, sans-serif">Klemkraft F_T (StF)</text>

  <!-- Vinkelbue α -->
  <path d="M 130 200 A 30 30 0 0 0 120 178" fill="none" stroke="#38bdf8" stroke-width="2"/>
  <text x="145" y="180" fill="#38bdf8" font-size="11" font-weight="700" font-family="-apple-system, sans-serif">α ≥ 30°</text>

  <!-- Forklarende infobånd i bunden -->
  <rect x="50" y="236" width="550" height="20" rx="4" fill="#132338" stroke="#1e3a5f" stroke-width="1"/>
  <text x="325" y="250" fill="#38bdf8" font-size="10" font-weight="600" text-anchor="middle" font-family="-apple-system, sans-serif">💡 Virkemåde: Skralden klemmer lasten ned → Dette øger friktionen i ladbunden, så lasten ikke glider</text>
</svg>"""

svg_spring = """<svg viewBox="0 0 650 260" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:#0f172a; display:block; border-radius:14px;">
  <defs>
    <marker id="arr-red-fwd" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#ef4444"/>
    </marker>
    <marker id="arr-emerald-back" viewBox="0 0 10 10" refX="4" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 9 1 L 0 5 L 9 9 z" fill="#10b981"/>
    </marker>
    <linearGradient id="cargoGrad2" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>

  <!-- Title & Subtitle -->
  <text x="24" y="28" fill="#f8fafc" font-weight="800" font-size="14" font-family="-apple-system, sans-serif">2. FJEDERBELASTET SURRING (Grimesurring fremad)</text>
  <text x="626" y="28" fill="#10b981" font-weight="700" font-size="11" text-anchor="end" font-family="-apple-system, sans-serif">Princippet: Direkte bremsefjeder</text>

  <!-- Trailer ladbund -->
  <rect x="40" y="200" width="570" height="14" rx="3" fill="#475569" stroke="#64748b" stroke-width="1.5"/>
  <rect x="40" y="214" width="570" height="24" fill="#1e293b"/>
  <!-- Hjul -->
  <circle cx="120" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="150" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="500" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="530" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  
  <!-- Kørselsretning pil -->
  <line x1="500" y1="50" x2="590" y2="50" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arr-green-lr)"/>
  <text x="545" y="42" fill="#38bdf8" font-size="10" font-weight="700" text-anchor="middle" font-family="-apple-system, sans-serif">Kørselsretning ➔</text>

  <!-- Godset (Palle/Kasse) -->
  <rect x="180" y="75" width="220" height="125" rx="4" fill="url(#cargoGrad2)" stroke="#94a3b8" stroke-width="2"/>
  <!-- Pallebund -->
  <rect x="180" y="190" width="220" height="10" fill="#78350f" stroke="#b45309" stroke-width="1"/>
  
  <!-- Hjørnebeskytter / tømmer ved forkanten -->
  <rect x="385" y="70" width="18" height="26" rx="2" fill="#f59e0b" stroke="#fbbf24" stroke-width="1"/>
  <text x="394" y="86" fill="#000000" font-size="7" font-weight="800" text-anchor="middle" font-family="-apple-system, sans-serif">STOP</text>

  <!-- Surringspunkter i ladet (Placeret bagved godset) -->
  <circle cx="80" cy="200" r="7" fill="#0284c7" stroke="#38bdf8" stroke-width="2"/>

  <!-- Grimesurringsbånd (Går fra surringspunkt skråt frem og rundt om forkanten) -->
  <path d="M 80 200 L 394 80 L 400 85" fill="none" stroke="#10b981" stroke-width="6" stroke-linecap="round"/>
  <!-- Frontstykket af grimen henover fronten -->
  <rect x="390" y="80" width="12" height="110" fill="#10b981" rx="4" opacity="0.85"/>
  <text x="430" y="135" fill="#34d399" font-size="10" font-weight="700" font-family="-apple-system, sans-serif">Grimens bugt</text>

  <!-- Vinkelbue α (skal være ≤ 45°) -->
  <path d="M 120 200 A 40 40 0 0 0 110 182" fill="none" stroke="#38bdf8" stroke-width="2"/>
  <text x="135" y="185" fill="#38bdf8" font-size="11" font-weight="700" font-family="-apple-system, sans-serif">α ≤ 45°</text>

  <!-- Voldsom opbremsning kraftpil (0,8g) -->
  <line x1="250" y1="135" x2="330" y2="135" stroke="#ef4444" stroke-width="4" marker-end="url(#arr-red-fwd)"/>
  <rect x="225" y="110" width="130" height="18" rx="4" fill="#0f172a" stroke="#ef4444" stroke-width="1"/>
  <text x="290" y="122" fill="#fca5a5" font-size="10" font-weight="800" text-anchor="middle" font-family="-apple-system, sans-serif">0,8g Opbremsning ➔</text>

  <!-- Båndets modkraft pil (Trækker tilbage i båndets LC) -->
  <line x1="310" y1="110" x2="230" y2="140" stroke="#10b981" stroke-width="3" marker-end="url(#arr-emerald-back)"/>
  <rect x="175" y="152" width="130" height="18" rx="4" fill="#0f172a" stroke="#10b981" stroke-width="1"/>
  <text x="240" y="164" fill="#6ee7b7" font-size="10" font-weight="700" text-anchor="middle" font-family="-apple-system, sans-serif">Trækstyrke LC holder igen</text>

  <!-- Forklarende infobånd i bunden -->
  <rect x="50" y="236" width="550" height="20" rx="4" fill="#064e3b" stroke="#059669" stroke-width="1"/>
  <text x="325" y="250" fill="#a7f3d0" font-size="10" font-weight="600" text-anchor="middle" font-family="-apple-system, sans-serif">💡 Virkemåde: Båndet virker som en direkte tømme/bremsefjeder – holder lasten fysisk mod 0,8g fremad</text>
</svg>"""

svg_direct = """<svg viewBox="0 0 650 260" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:#0f172a; display:block; border-radius:14px;">
  <defs>
    <marker id="arr-multi" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#38bdf8"/>
    </marker>
    <linearGradient id="cargoGrad3" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>

  <!-- Title & Subtitle -->
  <text x="24" y="28" fill="#f8fafc" font-weight="800" font-size="14" font-family="-apple-system, sans-serif">3. DIREKTE DIAGONALSURRING (Surring i kryds)</text>
  <text x="626" y="28" fill="#38bdf8" font-weight="700" font-size="11" text-anchor="end" font-family="-apple-system, sans-serif">Princippet: Aktiv fastholdelse i alle retninger</text>

  <!-- Trailer ladbund -->
  <rect x="40" y="200" width="570" height="14" rx="3" fill="#475569" stroke="#64748b" stroke-width="1.5"/>
  <rect x="40" y="214" width="570" height="24" fill="#1e293b"/>
  <!-- Hjul -->
  <circle cx="120" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="150" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="500" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
  <circle cx="530" cy="246" r="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>

  <!-- Tung maskine / gods (f.eks. stålchassis) -->
  <rect x="180" y="70" width="280" height="130" rx="6" fill="url(#cargoGrad3)" stroke="#94a3b8" stroke-width="2"/>
  <text x="320" y="115" fill="#f8fafc" font-size="13" font-weight="800" text-anchor="middle" font-family="-apple-system, sans-serif">TUNG MASKINE / STÅLELEMENT</text>
  <text x="320" y="132" fill="#94a3b8" font-size="10" text-anchor="middle" font-family="-apple-system, sans-serif">LC = 4.000 daN (Direkte surring)</text>

  <!-- Surringsøjer / Sjækler PÅ godset -->
  <circle cx="210" cy="95" r="7" fill="#f59e0b" stroke="#ffffff" stroke-width="2"/>
  <circle cx="430" cy="95" r="7" fill="#f59e0b" stroke="#ffffff" stroke-width="2"/>

  <!-- Surringspunkter i ladbunden -->
  <circle cx="90" cy="200" r="7" fill="#0284c7" stroke="#38bdf8" stroke-width="2"/>
  <circle cx="550" cy="200" r="7" fill="#0284c7" stroke="#38bdf8" stroke-width="2"/>

  <!-- Krydsende surringer / diagonaler -->
  <!-- Part 1: Fra venstre gods-øje til højre lad-øje -->
  <line x1="210" y1="95" x2="550" y2="200" stroke="#38bdf8" stroke-width="5" stroke-dasharray="10,4" stroke-linecap="round"/>
  <!-- Part 2: Fra højre gods-øje til venstre lad-øje -->
  <line x1="430" y1="95" x2="90" y2="200" stroke="#0284c7" stroke-width="5" stroke-dasharray="10,4" stroke-linecap="round"/>

  <!-- Spænder / strammer -->
  <rect x="135" y="155" width="22" height="14" rx="2" fill="#f59e0b" stroke="#ffffff" stroke-width="1"/>
  <rect x="485" y="155" width="22" height="14" rx="2" fill="#f59e0b" stroke="#ffffff" stroke-width="1"/>

  <!-- Multi-retnings status badge i midten -->
  <rect x="235" y="150" width="170" height="36" rx="6" fill="#0f172a" stroke="#0284c7" stroke-width="1.5"/>
  <text x="320" y="165" fill="#38bdf8" font-size="10" font-weight="700" text-anchor="middle" font-family="-apple-system, sans-serif">Sikrer i alle 3 retninger:</text>
  <text x="320" y="178" fill="#ffffff" font-size="10" font-weight="800" text-anchor="middle" font-family="-apple-system, sans-serif">Frem (0,8g) • Sider (0,5g) • Bag (0,5g)</text>

  <!-- Forklarende infobånd i bunden -->
  <rect x="50" y="236" width="550" height="20" rx="4" fill="#0c4a6e" stroke="#0284c7" stroke-width="1"/>
  <text x="325" y="250" fill="#bae6fd" font-size="10" font-weight="600" text-anchor="middle" font-family="-apple-system, sans-serif">💡 Virkemåde: 4 direkte surringer i kryds optager kræfter direkte i surringens trækstyrke (LC) – uafhængigt af friktion</text>
</svg>"""

print('SVGs formatted correctly!')
