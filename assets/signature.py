"""An eleven-byte autograph. Run with Python 3 to redraw the SVG."""

from math import pi, sin
from pathlib import Path

CALLSIGN = b"RepoEnjoyer"
WIDTH = 96                          # one byte spans 96 SVG units
CYCLES = (1, 2)                    # binary frequency-shift keying


def trace(message):
    """Encode most significant bit first. Every bit ends at zero phase."""
    for i, byte in enumerate(message):
        peak = 14 + (byte * 13 % 37)  # each octet shapes its own envelope
        for j in range(8):
            bit = (byte >> (7 - j)) & 1
            for k in range(12):
                t = (j + k / 12) / 8
                x = (i + t) * WIDTH
                envelope = 5 + peak * sin(pi * t) ** 2
                y = envelope * sin(2 * pi * CYCLES[bit] * k / 12)
                yield f"{x:.0f},{y:.1f}"
    yield f"{len(message) * WIDTH},0"


def autograph(message):
    points = " ".join(trace(message))
    labels = "".join(
        f'<text x="{i * WIDTH + WIDTH // 2}" y="88">{byte:02X}</text>'
        for i, byte in enumerate(message)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="1280" height="300" viewBox="0 0 1280 300" role="img" aria-labelledby="title">
  <title id="title">RepoEnjoyer encoded in a two-frequency waveform. View source.</title>
  <style>
    @keyframes read {{ from {{ transform:translateX(0) }} to {{ transform:translateX(1232px) }} }}
    @media (prefers-reduced-motion:no-preference) {{
      #beam {{ animation: read 9s linear infinite }}
    }}
    @media (max-width:560px) {{
      .hex {{font-size:36px}}
      .legend {{font-size:37px;letter-spacing:2px}}
      .rule {{transform:translateX(186px) scaleX(.68)}}
    }}
  </style>
  <defs>
    <linearGradient id="ink">
      <stop stop-color="#8654fd"/><stop offset=".48" stop-color="#e2d5ff"/>
      <stop offset="1" stop-color="#9260ff"/>
    </linearGradient>
    <radialGradient id="haze">
      <stop stop-color="#5821ba" stop-opacity=".42"/><stop offset="1" stop-color="#260c57" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="96" height="110" patternUnits="userSpaceOnUse" y="-55">
      <path d="M0 3V107M0 0V10M0 100V110" stroke="#554670" stroke-width="2"/>
    </pattern>
    <polyline id="carrier" fill="none" points="{points}"/>
    <clipPath id="gate"><rect id="beam" x="-176" y="-60" width="176" height="120"/></clipPath>
  </defs>
  <rect width="1280" height="300" rx="24" fill="#06050b"/>
  <g class="legend" fill="#ccbee3" font-family="monospace" font-size="24" letter-spacing="4">
    <path fill="#ad82ff" d="M49 51l11-15 11 15-11 15Z"/>
    <text x="90" y="60">SIGNATURE</text>
    <path class="rule" stroke="#493a66" d="M300 51H944"/>
    <text x="1178" y="60" text-anchor="end">VIEW SOURCE</text>
    <path d="M1200 62l22-22m-20 0h20v20" stroke="#c9aaff" stroke-width="3" fill="none"/>
  </g>
  <g transform="translate(112 160)">
    <ellipse cx="528" rx="610" ry="116" fill="url(#haze)"/>
    <rect y="-55" width="1057" height="110" fill="url(#grid)" opacity=".6"/>
    <path d="M-48 0H1104" stroke="#45375e"/>
    <path d="M-65 0h20m-10-10v20M1101 0h20m-10-10v20" stroke="#c3aae9" stroke-width="2"/>
    <g stroke-linejoin="round">
      <use xlink:href="#carrier" stroke="#7531fc" opacity=".12" stroke-width="12"/>
      <use xlink:href="#carrier" stroke="#9d61ff" opacity=".24" stroke-width="6"/>
      <use xlink:href="#carrier" stroke="url(#ink)" stroke-width="2.3"/>
      <use xlink:href="#carrier" stroke="#fff" stroke-width="3" clip-path="url(#gate)"/>
    </g>
    <g class="hex" text-anchor="middle" fill="#cbbde7" font-family="monospace" font-size="26" letter-spacing="3">
      {labels}
    </g>
  </g>
</svg>
'''


if __name__ == "__main__":
    Path(__file__).with_name("signature.svg").write_text(autograph(CALLSIGN), encoding="utf-8")
