#!/usr/bin/env python3
"""
Two-State Mathematical & Symbolic Operating System Parser (v2.0)
----------------------------------------------------------------
Full-featured standalone CLI & library with zero external dependencies:
  1. Multi-Cipher Gematria (Ordinal, Reverse, Pythagorean, 777 Qabalah, Enochian)
  2. Number-Theoretic Auditing (Prime Factors, Triangular, Fibonacci, Key Constants)
  3. Mispar Katan Digital-Root & State Classification (10 -> 1 vs. 5 + 6 = 11)
  4. C.S.S.C.P.S.G. Syntax Container Parser & Mirror-Clause Generator (92 -> 11)
  5. Automatic Vector SVG Sigil & Lamen Generator on the 3x3 Kamea Saturni

Usage:
  Interactive mode:   python3 two_state_symbolic_parser_v2.py
  Direct CLI mode:    python3 two_state_symbolic_parser_v2.py "ORDO AB CHAO"
  With SVG export:    python3 two_state_symbolic_parser_v2.py "ORDO AB CHAO" --svg out.svg
"""

import math
import re
import sys

# ==============================================================================
# 1. CIPHER & LATTICE LOOKUP TABLES
# ==============================================================================

QABALAH_777_STD = {
    'A': 1, 'B': 2, 'C': 20, 'D': 4, 'E': 5, 'F': 6, 'G': 3, 'H': 8,
    'I': 10, 'J': 10, 'K': 20, 'L': 30, 'M': 40, 'N': 50, 'O': 70,
    'P': 80, 'Q': 100, 'R': 200, 'S': 60, 'T': 400, 'U': 6, 'V': 6,
    'W': 12, 'X': 60, 'Y': 10, 'Z': 7
}

QABALAH_777_ALT = {
    **QABALAH_777_STD,
    'S': 300,
    'T': 9
}

ENOCHIAN_GD = {
    'A': 1, 'B': 2, 'C': 20, 'D': 4, 'E': 5, 'F': 6, 'G': 3, 'H': 8,
    'I': 10, 'J': 10, 'K': 20, 'L': 30, 'M': 40, 'N': 50, 'O': 70,
    'P': 80, 'Q': 100, 'R': 100, 'S': 200, 'T': 300, 'U': 400, 'V': 400,
    'W': 400, 'X': 60, 'Y': 10, 'Z': 7
}

# 3x3 Planetary Kamea of Saturn: (row, col) 0-indexed; every row/col/diag = 15 -> 6
KAMEA_SATURNI = {
    4: (0, 0), 9: (0, 1), 2: (0, 2),
    3: (1, 0), 5: (1, 1), 7: (1, 2),
    8: (2, 0), 1: (2, 1), 6: (2, 2)
}

FIBONACCI_SET = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597}

KEY_CONSTANTS = {
    11: "Magick / Kinetic Vector (5 + 6)",
    22: "Master Builder / 22 Paths",
    31: "AL / LA (Not/All Master Key)",
    33: "Supernal Triad / Master Synthesis",
    37: "Mirror Prime Factor (37 x 73 = 2701)",
    65: "L.V.X. / Adonai / Hekal (5 + 6 = 11)",
    66: "11 + 22 + 33 Triad / Crux",
    73: "Mirror Prime Factor (Genesis 1:1)",
    89: "11th Fibonacci / Osiris / II:76 Terminal",
    92: "C.S.S.C.P.S.G. Clause Invariant (92 -> 11) / Tenebris",
    131: "PAN (Greek Isopsephy) / Mirror of 311",
    137: "Fine-Structure Constant (1/alpha) / Kabbalah",
    326: "Yeheshuah (Pentagrammaton) / Enochian SONF (326 -> 11)",
    343: "7^3 Cube (NAZPSAD / Nirodha)",
    358: "Nachash (Serpent) / Mashiach (Messiah)",
    418: "Abrahadabra / Aiwass / Heru-Ra-Ha (22 x 19)",
    496: "3rd Perfect Number / T_31",
    620: "Kether (620 Pillars of Light)",
    2701: "Genesis 1:1 (37 x 73 = T_73)"
}

# ==============================================================================
# 2. C.S.S.C.P.S.G. SYNTAX CONTAINER ENGINE (92 -> 11 FRAME)
# ==============================================================================

POSITIONALS = {"FOR", "OF", "WITH", "BY", "IN", "AT", "ON", "TO", "FROM", "UNDER", "THROUGH"}
LODIALS = {"THE", "THIS", "THESE", "THAT", "THOSE", "A", "AN"}
VERBS = {"IS", "ARE"}
VOID_WORDS = {
    "AND", "OR", "BUT", "IF", "NOT", "NO", "VERY", "JUST", "NOW", "THEN",
    "I", "YOU", "HE", "SHE", "IT", "WE", "THEY", "MY", "YOUR", "HIS", "HER", "OUR", "THEIR",
    "WAS", "WERE", "WILL", "SHALL", "HAVE", "HAD", "DO", "DID"
}

INVERSE_POSITIONALS = {
    "FOR": "BY",
    "BY": "FOR",
    "OF": "WITH",
    "WITH": "OF"
}

def tag_css_cpsg(text: str) -> dict:
    """
    Tags tokens using the 0-9 C.S.S.C.P.S.G. part-of-speech filter and builds
    a symmetrical 5-clause [5-6-7] + [2] container (sum = 92 -> 11).
    """
    tokens = re.findall(r"[A-Za-z0-9'-]+", text.upper())
    tagged = []
    valid_sum = 0
    void_count = 0

    for tok in tokens:
        if tok in POSITIONALS:
            code, label = 5, "5-Positional"
            valid_sum += 5
        elif tok in LODIALS:
            code, label = 6, "6-Lodial"
            valid_sum += 6
        elif tok in VERBS:
            code, label = 2, "2-Verb"
            valid_sum += 2
        elif tok in VOID_WORDS:
            code, label = 0, "0-Void/Fiction"
            void_count += 1
        else:
            code, label = 7, "7-Fact/Compound"
            valid_sum += 7
        tagged.append((tok, code, label))

    # Build canonical 5-clause [5-6-7] + [2] container around extracted facts
    facts = [t[0] for t in tagged if t[1] == 7]
    while len(facts) < 5:
        facts.append("ESSENCE-FACT")

    c_cause = f"FOR THIS {facts[0]}"
    c_concern = f"OF THE {facts[1]}"
    c_verb = "IS"
    c_poss = f"WITH THIS {facts[2]}"
    c_facts = f"OF THESE {facts[3]}"
    c_auth = f"BY THIS {facts[4]}"

    forward_sentence = f":{c_cause} {c_concern} {c_verb} {c_poss} {c_facts} {c_auth}."
    # Mirror-reverse using inverse positional pairs (FOR <-> BY, OF <-> WITH)
    reverse_sentence = (
        f":FOR THIS {facts[4]} OF THESE {facts[3]} IS "
        f"WITH THIS {facts[2]} OF THE {facts[1]} BY THIS {facts[0]}."
    )

    return {
        "tokens": tagged,
        "raw_valid_sum": valid_sum,
        "void_tokens_stripped": void_count,
        "container_sum": 92,  # 5 * (5 + 6 + 7) + 2 = 92 -> 11
        "forward_parse": forward_sentence,
        "reverse_parse": reverse_sentence
    }

# ==============================================================================
# 3. NUMBER-THEORETIC & MISPAR KATAN FUNCTIONS
# ==============================================================================

def prime_factors(n: int) -> list:
    if n < 2:
        return []
    factors = []
    d = 2
    temp = abs(n)
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors

def is_triangular(n: int):
    if n <= 0:
        return None
    val = 8 * n + 1
    root = math.isqrt(val)
    if root * root == val and (root - 1) % 2 == 0:
        return (root - 1) // 2
    return None

def mispar_katan(n: int) -> dict:
    chain = [n]
    curr = abs(n)
    master = None
    while curr > 9:
        if curr in (11, 22, 33) and master is None:
            master = curr
        curr = sum(int(d) for d in str(curr))
        chain.append(curr)

    state = "Neutral"
    if len(chain) >= 2 and chain[-2] == 10 and curr == 1:
        state = "State I: Closed Equilibrium (10 -> 1)"
    elif master == 11 or (len(chain) >= 2 and chain[-2] == 11):
        state = "State II: Kinetic Vector (11 -> 2)"
    elif master in (22, 33):
        state = f"Harmonic Scaling (Master {master})"

    return {
        "chain": " -> ".join(map(str, chain)),
        "master": master,
        "root": curr,
        "state": state,
        "kamea_xy": KAMEA_SATURNI.get(curr, None)
    }

def audit_number(n: int) -> dict:
    tri = is_triangular(n)
    flags = []
    if n in KEY_CONSTANTS:
        flags.append(f"EXACT CONSTANT: {KEY_CONSTANTS[n]}")
    if n > 0 and n % 11 == 0:
        flags.append(f"11-Multiple (11 x {n // 11})")
    if n > 0 and n % 31 == 0:
        flags.append(f"31-Multiple (31 x {n // 31})")
    if n > 0 and n % 137 == 0:
        flags.append(f"137-Multiple (137 x {n // 137})")
    if tri:
        flags.append(f"Triangular T_{tri}")
    if n in FIBONACCI_SET:
        flags.append("Fibonacci Number")

    return {
        "value": n,
        "factors": prime_factors(n),
        "flags": flags,
        "reduction": mispar_katan(n)
    }

# ==============================================================================
# 4. MULTI-CIPHER & SVG SIGIL GENERATOR
# ==============================================================================

def analyze_text(text: str) -> dict:
    clean = [ch for ch in text.upper() if 'A' <= ch <= 'Z']
    ordinal = sum(ord(c) - 64 for c in clean)
    reverse = sum(27 - (ord(c) - 64) for c in clean)
    pythagorean = sum(((ord(c) - 65) % 9) + 1 for c in clean)
    qabalah_std = sum(QABALAH_777_STD[c] for c in clean)
    qabalah_alt = sum(QABALAH_777_ALT[c] for c in clean)
    enochian = sum(ENOCHIAN_GD[c] for c in clean)

    # Word-by-word Kamea path (using Pythagorean root of each word)
    words = re.findall(r"[A-Za-z]+", text.upper())
    word_nodes = []
    for w in words:
        w_pyth = sum(((ord(c) - 65) % 9) + 1 for c in w)
        w_root = mispar_katan(w_pyth)["root"]
        if w_root in KAMEA_SATURNI:
            word_nodes.append((w, w_root, KAMEA_SATURNI[w_root]))

    return {
        "input": text,
        "syntax": tag_css_cpsg(text),
        "letter_count": audit_number(len(clean)),
        "English Ordinal": audit_number(ordinal),
        "Reverse Ordinal": audit_number(reverse),
        "Pythagorean": audit_number(pythagorean),
        "777 Qabalah (S=60, T=400)": audit_number(qabalah_std),
        "777 Qabalah (S=300, T=9)": audit_number(qabalah_alt),
        "Golden Dawn Enochian": audit_number(enochian),
        "word_nodes": word_nodes
    }

def generate_kamea_svg(report: dict, filename: str, blind: bool = False):
    """
    Exports a vector SVG geometric sigil plotted on the 3x3 Kamea Saturni.
    Connects word nodes in sequence; if single word, connects cipher roots.
    """
    nodes = [item[2] for item in report["word_nodes"]]
    if len(nodes) < 2:
        cipher_keys = [
            "English Ordinal", "Reverse Ordinal", "Pythagorean",
            "777 Qabalah (S=60, T=400)", "Golden Dawn Enochian"
        ]
        nodes = []
        for ck in cipher_keys:
            xy = report[ck]["reduction"]["kamea_xy"]
            if xy and (not nodes or nodes[-1] != xy):
                nodes.append(xy)

    # Map grid (row, col) in 0..2 to SVG pixel coordinates inside 400x400 canvas
    def to_px(rc):
        r, c = rc
        return (130 + c * 70, 130 + r * 70)

    pts = [to_px(rc) for rc in nodes] if nodes else [(200, 200)]

    svg_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">',
        '  <rect width="400" height="400" fill="#faf8f2"/>',
        '  <!-- Concentric Lamen Rings -->',
        '  <circle cx="200" cy="200" r="182" fill="none" stroke="#1a1a1a" stroke-width="2"/>',
        '  <circle cx="200" cy="200" r="154" fill="none" stroke="#1a1a1a" stroke-width="1.2"/>',
        '  <circle cx="200" cy="200" r="126" fill="none" stroke="#b59436" stroke-width="0.8" stroke-dasharray="3,3"/>',
        '  <!-- 3x3 Kamea Saturni Grid -->',
        '  <rect x="95" y="95" width="210" height="210" fill="none" stroke="#888" stroke-width="1"/>',
        '  <line x1="165" y1="95" x2="165" y2="305" stroke="#bbb" stroke-width="0.8"/>',
        '  <line x1="235" y1="95" x2="235" y2="305" stroke="#bbb" stroke-width="0.8"/>',
        '  <line x1="95" y1="165" x2="305" y2="165" stroke="#bbb" stroke-width="0.8"/>',
        '  <line x1="95" y1="235" x2="305" y2="235" stroke="#bbb" stroke-width="0.8"/>'
    ]

    if not blind:
        for num, rc in KAMEA_SATURNI.items():
            x, y = to_px(rc)
            svg_lines.append(
                f'  <text x="{x}" y="{y + 5}" font-family="Georgia, serif" font-size="16" '
                f'fill="#777" text-anchor="middle">{num}</text>'
            )

    if len(pts) >= 2:
        poly = " ".join(f"{x},{y}" for x, y in pts)
        svg_lines.append(
            f'  <polyline points="{poly}" fill="none" stroke="#b59436" '
            f'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        svg_lines.append(
            f'  <polyline points="{poly}" fill="none" stroke="#111111" '
            f'stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    # Start circle (Open Node) and End crossbar/terminal
    sx, sy = pts[0]
    svg_lines.append(f'  <circle cx="{sx}" cy="{sy}" r="6" fill="#faf8f2" stroke="#111" stroke-width="2"/>')
    ex, ey = pts[-1]
    svg_lines.append(f'  <circle cx="{ex}" cy="{ey}" r="4.5" fill="#b59436" stroke="#111" stroke-width="1.5"/>')

    if not blind:
        clean_label = re.sub(r"[^A-Z0-9 ]", "", report["input"].upper())[:36]
        svg_lines.append(
            f'  <text x="200" y="34" font-family="Helvetica, Arial, sans-serif" font-size="10" '
            f'font-weight="bold" letter-spacing="2" fill="#1a1a1a" text-anchor="middle">{clean_label}</text>'
        )

    svg_lines.append('</svg>')
    with open(filename, "w", encoding="utf-8") as f:
        f.write("
".join(svg_lines))
    return filename

def print_report(text: str, svg_path: str = None, blind: bool = False):
    report = analyze_text(text)
    syn = report["syntax"]
    print("=" * 76)
    print(f"INPUT:   {report['input']}")
    print(f"LETTERS: {report['letter_count']['value']} | Reduction: {report['letter_count']['reduction']['chain']}")
    print("-" * 76)
    print("[C.S.S.C.P.S.G. Syntax Container (92 -> 11 Invariant Frame)]")
    print(f"  Tokens:        {', '.join(f'{t}({c})' for t, c, _ in syn['tokens'])}")
    print(f"  Void Stripped: {syn['void_tokens_stripped']} | Container Sum: {syn['container_sum']} -> 11 -> 2")
    print(f"  Forward Parse: {syn['forward_parse']}")
    print(f"  Mirror Parse:  {syn['reverse_parse']}")
    print("-" * 76)

    for cipher_name in [
        "English Ordinal",
        "Reverse Ordinal",
        "Pythagorean",
        "777 Qabalah (S=60, T=400)",
        "777 Qabalah (S=300, T=9)",
        "Golden Dawn Enochian"
    ]:
        data = report[cipher_name]
        red = data["reduction"]
        factors_str = " x ".join(map(str, data["factors"])) if data["factors"] else "1"
        print(f"
[{cipher_name}]")
        print(f"  Value:      {data['value']}  (Factors: {factors_str})")
        print(f"  Reduction:  {red['chain']}  |  Kamea (row, col): {red['kamea_xy']}")
        if red["state"] != "Neutral":
            print(f"  State Lock: {red['state']}")
        if data["flags"]:
            print(f"  Matches:    {', '.join(data['flags'])}")

    if svg_path:
        saved = generate_kamea_svg(report, svg_path, blind=blind)
        print(f"
[SVG Sigil Exported]: {saved} (blind={blind})")
    print("
" + "=" * 76)

if __name__ == "__main__":
    args = sys.argv[1:]
    svg_out = None
    blind_mode = False

    if "--blind" in args:
        blind_mode = True
        args.remove("--blind")
    if "--svg" in args:
        idx = args.index("--svg")
        if idx + 1 < len(args):
            svg_out = args[idx + 1]
            del args[idx:idx + 2]
        else:
            svg_out = "sigil_output.svg"
            del args[idx:idx + 1]

    if args:
        print_report(" ".join(args), svg_path=svg_out, blind=blind_mode)
    else:
        print("Two-State Symbolic & Mathematical Parser (v2.0)")
        print("Commands: Type text to analyze | Add '--svg name.svg' to export sigil | 'quit' to exit
")
        while True:
            try:
                line = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not line or line.lower() in ("quit", "exit", "q"):
                break
            if "--svg" in line:
                parts = line.split("--svg")
                txt = parts[0].strip()
                out_f = parts[1].strip().split()[0] if parts[1].strip() else "sigil_output.svg"
                print_report(txt, svg_path=out_f, blind=("--blind" in line))
            else:
                print_report(line)
