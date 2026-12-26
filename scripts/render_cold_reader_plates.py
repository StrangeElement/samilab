#!/usr/bin/env python3
"""
Reproducible Generator & 2x Retina Chrome Renderer for the 4 Cold-Reader &
Negative-Return Multidimensional Infographics (Stage 2 Phase A).

Design Doctrine:
  - Strict .agents/skills/sami-art-direction/SKILL.md precedence (zero pure white,
    Mineral-Eucalyptus Pale Edition #C2CBC8 / #CFD8D5 / #B6C0BC, AAA ink #111817,
    local OFL .woff2 fonts, font-synthesis: none, 1px hairlines, 0 shadows).
  - Subtractive editorial craft from google-gemini/demolab research-visuals:
    declarative assertion headlines, direct labels, mathematically exact coordinates,
    aligned small multiples over distorted dual axes, zero synthetic data.
  - All numbers traced directly to design/mecfs-macro-brief.md &
    design/brand-book/RESEARCH-SOURCES.json (50 verified primary sources).

Outputs:
  - design/brand-book/assets/infographic-three-scenarios.png (1920x1280, 3:2)
  - design/brand-book/assets/infographic-negative-return-loop.png (1920x1280, 3:2)
  - design/brand-book/assets/infographic-funding-disability-quadrant.png (1920x1280, 3:2)
  - design/brand-book/assets/infographic-cold-reader-60s.png (1920x1280, 3:2)
"""

from __future__ import annotations

import math
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
DESIGN_DIR = REPO_ROOT / "design"
ASSETS_DIR = DESIGN_DIR / "brand-book" / "assets"
FONTS_CSS_URI = (DESIGN_DIR / "assets" / "fonts.css").as_uri()
CHROME_BIN = "/usr/bin/google-chrome"

# Verified Mineral-Eucalyptus Pale Palette (exact parity with BRAND-BOOK.md & portal.css)
PAL = {
    "bg": "#C2CBC8",
    "surface": "#CFD8D5",
    "alt": "#B6C0BC",
    "border": "#94A19C",
    "border_strong": "#465550",
    "text": "#111817",
    "text_sec": "#222F2C",
    "muted": "#344440",
    "accent": "#0A4E4B",
    "accent_alt": "#0C5237",
    "blue": "#103F75",
    "warn": "#663E05",
    "danger": "#7D1B24",
    "chart_muted": "#4B5A56",
    "badge_teal_bg": "#AFC3C0",
    "badge_teal_tx": "#093836",
    "badge_blue_bg": "#B0C1D6",
    "badge_blue_tx": "#0E3460",
    "badge_warn_bg": "#CFC1A8",
    "badge_warn_tx": "#543202",
    "badge_danger_bg": "#D1B5B9",
    "badge_danger_tx": "#69131B",
}

COMMON_CSS = f"""
@import url("{FONTS_CSS_URI}");
*, *::before, *::after {{ box-sizing: border-box; }}
html, body {{
  margin: 0;
  padding: 0;
  width: 960px;
  height: 640px;
  overflow: hidden;
  background: {PAL['bg']};
  color: {PAL['text']};
  font-family: "Atkinson Hyperlegible", system-ui, sans-serif;
  font-synthesis: none;
  -webkit-font-smoothing: antialiased;
  font-variant-numeric: tabular-nums;
}}
.frame {{
  width: 936px;
  height: 616px;
  margin: 12px;
  background: {PAL['surface']};
  border: 1px solid {PAL['border']};
  border-radius: 4px;
  padding: 18px 22px 14px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.head {{
  border-bottom: 1px solid {PAL['border']};
  padding-bottom: 10px;
  margin-bottom: 10px;
}}
.kicker {{
  font-family: "IBM Plex Mono", monospace;
  font-size: 9.5px;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: {PAL['accent']};
  margin-bottom: 4px;
}}
h1 {{
  margin: 0 0 4px;
  font-family: "Newsreader", Georgia, serif;
  font-size: 21.5px;
  font-weight: 600;
  line-height: 1.15;
  letter-spacing: -0.02em;
  color: {PAL['text']};
}}
.sub {{
  margin: 0;
  font-size: 12px;
  line-height: 1.38;
  color: {PAL['text_sec']};
}}
.foot {{
  border-top: 1px solid {PAL['border']};
  padding-top: 7px;
  margin-top: 8px;
  font-family: "IBM Plex Mono", monospace;
  font-size: 9px;
  line-height: 1.35;
  color: {PAL['muted']};
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
}}
.foot-brand {{
  white-space: nowrap;
  flex-shrink: 0;
}}
.pill {{
  display: inline-block;
  font-family: "IBM Plex Mono", monospace;
  font-size: 9.5px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 2px;
  letter-spacing: 0.02em;
}}
.pill-danger {{ background: {PAL['badge_danger_bg']}; color: {PAL['badge_danger_tx']}; }}
.pill-teal {{ background: {PAL['badge_teal_bg']}; color: {PAL['badge_teal_tx']}; }}
.pill-blue {{ background: {PAL['badge_blue_bg']}; color: {PAL['badge_blue_tx']}; }}
.pill-warn {{ background: {PAL['badge_warn_bg']}; color: {PAL['badge_warn_tx']}; }}
.pill-neutral {{ background: {PAL['alt']}; color: {PAL['text_sec']}; border: 1px solid {PAL['border']}; }}
.mono {{ font-family: "IBM Plex Mono", monospace; }}
.num {{ font-variant-numeric: tabular-nums; font-weight: 700; }}
"""


def wrap_doc(title: str, extra_css: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
{COMMON_CSS}
{extra_css}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""


def build_three_scenarios_html() -> str:
    """Plate 4: Active Negative-Return < Passive Inaction << Bold Biomedical Investment."""
    # Exact Python-verified proportional bar math against $149B conservative post-COVID US floor
    floor_bn = 149.0
    max_bar_px = 450.0
    items = [
        ("Current NIH FY2025 ($12M/yr)", 0.012, "0.008% of loss · $3.64/pt", PAL["danger"], True),
        ("NIH Fair Parity ($250M/yr · 21×)", 0.250, "0.17% of loss · breaks even at 0.17% cut", PAL["blue"], False),
        ("Bold National Moonshot ($1.0B/yr · 83×)", 1.000, "0.67% of loss · breaks even <0.7% cut (15–36× ROI at 10%)", PAL["accent"], False),
        ("HIV/AIDS-Scale Full Effort ($3.2B/yr · 267×)", 3.200, "2.15% of loss · even NIH's largest model is <2.2% of toll", PAL["accent_alt"], False),
    ]
    bar_rows_svg = []
    # Top loss reference bar (149B)
    y = 22
    bar_rows_svg.append(
        f'<text x="0" y="{y+12}" font-size="11" font-weight="700" fill="{PAL["text"]}">US Post-COVID Annual Loss (Conservative Floor)</text>'
        f'<rect x="268" y="{y}" width="{max_bar_px:.1f}" height="18" rx="2" fill="{PAL["badge_danger_bg"]}" stroke="{PAL["danger"]}" stroke-width="1"/>'
        f'<rect x="268" y="{y}" width="{(36.0/floor_bn)*max_bar_px:.1f}" height="18" rx="2" fill="{PAL["danger"]}" opacity="0.28"/>'
        f'<text x="276" y="{y+12.5}" font-size="9.5" font-weight="700" fill="{PAL["badge_danger_tx"]}">Pre-COVID $36–$51B</text>'
        f'<text x="{268+max_bar_px-6:.1f}" y="{y+12.5}" text-anchor="end" font-size="10.5" font-weight="700" fill="{PAL["danger"]}">$149B/yr floor (up to $362B/yr)</text>'
    )
    y += 30
    for label, val_bn, note, color, is_tiny in items:
        raw_w = (val_bn / floor_bn) * max_bar_px
        draw_w = max(2.0, raw_w)  # minimum 2px crisp hairline sliver for visibility
        bar_rows_svg.append(
            f'<text x="0" y="{y+11}" font-size="10.5" font-weight="700" fill="{PAL["text"]}">{label}</text>'
            f'<rect x="268" y="{y}" width="{max_bar_px:.1f}" height="14" rx="2" fill="{PAL["alt"]}"/>'
            f'<rect x="268" y="{y}" width="{draw_w:.2f}" height="14" rx="1.5" fill="{color}"/>'
            f'<text x="{268 + max(draw_w, 6) + 8:.1f}" y="{y+10.5}" font-size="10" font-weight="{"700" if color in (PAL["accent"], PAL["danger"]) else "400"}" fill="{color if color in (PAL["accent"], PAL["danger"]) else PAL["text_sec"]}">{note}</text>'
        )
        y += 22

    extra_css = f"""
    .scenarios {{
      display: grid;
      grid-template-columns: 1.08fr 0.94fr 1.08fr;
      gap: 11px;
      margin-bottom: 8px;
    }}
    .sc-card {{
      background: {PAL['bg']};
      border: 1px solid {PAL['border']};
      border-radius: 3px;
      padding: 8px 11px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-top-width: 3px;
    }}
    .sc-bad {{ border-top-color: {PAL['danger']}; }}
    .sc-mid {{ border-top-color: {PAL['chart_muted']}; }}
    .sc-win {{ border-top-color: {PAL['accent']}; }}
    .sc-tag-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 5px;
    }}
    .sc-label {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 9px;
      font-weight: 600;
      letter-spacing: 0.06em;
      color: {PAL['muted']};
    }}
    .sc-title {{
      font-family: "Newsreader", Georgia, serif;
      font-size: 14.5px;
      font-weight: 600;
      line-height: 1.18;
      margin: 0 0 6px;
      color: {PAL['text']};
    }}
    .sc-kpi {{
      font-size: 16.5px;
      font-weight: 700;
      margin: 0 0 6px;
      line-height: 1.1;
    }}
    .sc-list {{
      margin: 0;
      padding-left: 14px;
      font-size: 10.7px;
      line-height: 1.38;
      color: {PAL['text_sec']};
    }}
    .sc-list li {{ margin-bottom: 3.5px; }}
    .sc-bottom {{
      margin-top: 7px;
      padding-top: 6px;
      border-top: 1px solid {PAL['border']};
      font-size: 10.3px;
      font-weight: 700;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .scale-zone {{
      display: grid;
      grid-template-columns: 1fr 194px;
      gap: 12px;
      align-items: stretch;
      flex: 1;
    }}
    .scale-box {{
      background: {PAL['surface']};
      border: 1px solid {PAL['border']};
      border-radius: 3px;
      padding: 8px 12px 6px;
    }}
    .scale-head {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
      margin-bottom: 4px;
    }}
    .scale-title {{
      font-size: 11px;
      font-weight: 700;
      color: {PAL['text']};
      white-space: nowrap;
    }}
    .scale-note {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 8.8px;
      color: {PAL['muted']};
      white-space: nowrap;
    }}
    .de-box {{
      background: {PAL['alt']};
      border: 1px solid {PAL['accent']};
      border-left-width: 3px;
      border-radius: 3px;
      padding: 10px 11px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .de-kicker {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 8.8px;
      font-weight: 600;
      color: {PAL['accent']};
      letter-spacing: 0.05em;
      text-transform: uppercase;
    }}
    .de-val {{
      font-family: "Newsreader", Georgia, serif;
      font-size: 20px;
      font-weight: 600;
      color: {PAL['text']};
      line-height: 1.1;
      margin: 4px 0 3px;
    }}
    .de-copy {{
      font-size: 10.3px;
      line-height: 1.38;
      color: {PAL['text_sec']};
      margin: 0;
    }}
    """

    body = f"""
    <div class="frame">
      <div class="head">
        <div class="kicker">SAMILAB MULTIDIMENSIONAL BRIEF 04 · THREE-SCENARIO ECONOMIC REALITY</div>
        <h1 style="font-size:18.2px;">Today's model pays billions for a negative return — worse than inaction, while any biomedical budget wins</h1>
        <p class="sub">Even an HIV-scale biomedical effort ($3.2B/yr, 267× current NIH) costs &lt;2.2% of annual post-COVID US ME/CFS losses. Today's denial + exercise model actively escalates disability.</p>
      </div>

      <div class="scenarios">
        <div class="sc-card sc-bad">
          <div>
            <div class="sc-tag-row">
              <span class="sc-label">SCENARIO 1 · TODAY</span>
              <span class="pill pill-danger">WORSE THAN INACTION</span>
            </div>
            <h2 class="sc-title">Active Denial &amp; Negative-Return Spending</h2>
            <p class="sc-kpi" style="color:{PAL['danger']};">Full loss + active harm</p>
            <ul class="sc-list">
              <li><strong>Uncurative direct spend:</strong> $2–$7B/yr US baseline; AUD $23k/pt (12.1 GP + 10.6 specialist visits/yr), 0 approved drugs.</li>
              <li><strong>Paid worsening:</strong> Graded exercise harms <strong>54%–74%</strong> (n=18,093); pushes patients to severe disability at <strong>2.27× indirect cost</strong>.</li>
              <li><strong>Wasted trial capital:</strong> 30.8% of ME/CFS trials &amp; #1 2026 Long COVID class fund rehab; 24.85% left unreported.</li>
            </ul>
          </div>
          <div class="sc-bottom" style="color:{PAL['danger']};">
            <span>Clinical trajectory: ↘ Worsening</span>
            <span class="mono">ROI &lt; 0</span>
          </div>
        </div>

        <div class="sc-card sc-mid">
          <div>
            <div class="sc-tag-row">
              <span class="sc-label">SCENARIO 2 · BASELINE</span>
              <span class="pill pill-neutral">PASSIVE BLEED</span>
            </div>
            <h2 class="sc-title">Passive Inaction (Stop Harm, $0 R&amp;D)</h2>
            <p class="sc-kpi" style="color:{PAL['chart_muted']};">$149–$362B/yr drain</p>
            <ul class="sc-list">
              <li><strong>Avoids active harm:</strong> Halts iatrogenic GET deterioration and wasted psychosomatic protocols.</li>
              <li><strong>No escape from toll:</strong> Pre-COVID US loss already $36–$51B/yr; EU ~€40B/yr; Australia AUD $14.5B/yr.</li>
              <li><strong>Chronic lock-in:</strong> Median spontaneous full recovery is just <strong>5%</strong>; 89% → 35% workforce crash persists indefinitely.</li>
            </ul>
          </div>
          <div class="sc-bottom" style="color:{PAL['chart_muted']};">
            <span>Clinical trajectory: → Stagnant</span>
            <span class="mono">0 drugs</span>
          </div>
        </div>

        <div class="sc-card sc-win">
          <div>
            <div class="sc-tag-row">
              <span class="sc-label">SCENARIO 3 · ACTION</span>
              <span class="pill pill-teal">GUARANTEED WIN</span>
            </div>
            <h2 class="sc-title">Bold Biomedical Investment ($250M–$1B/yr)</h2>
            <p class="sc-kpi" style="color:{PAL['accent']};">&lt;0.7% of annual loss</p>
            <ul class="sc-list">
              <li><strong>Trivial breakeven:</strong> $1B/yr moonshot (83× NIH) pays for itself if it reduces US disability by just <strong>0.67%</strong>.</li>
              <li><strong>Massive upside:</strong> A modest 10% burden cut yields <strong>15×–36×/yr</strong> societal return; 30% cut yields <strong>45×–109×/yr</strong>.</li>
              <li><strong>Proven precedent:</strong> Multiple Sclerosis ($112M/yr NIH, 2,819 trials) delivered <strong>&gt;20 FDA-approved drugs</strong> and 60% employment.</li>
            </ul>
          </div>
          <div class="sc-bottom" style="color:{PAL['accent']};">
            <span>Clinical trajectory: ↗ Curative</span>
            <span class="mono">15–109× ROI</span>
          </div>
        </div>
      </div>

      <div class="scale-zone">
        <div class="scale-box">
          <div class="scale-head">
            <span class="scale-title">Exact Linear Scale: Biomedical R&amp;D vs. US Post-COVID Loss Floor ($149B/yr)</span>
            <span class="scale-note">Linear $0 → $149B · Zero distortion</span>
          </div>
          <svg viewBox="0 0 725 142" width="100%" height="142" role="img" aria-label="Exact linear scale comparing $149B annual US ME/CFS loss against $12M NIH, $250M parity, $1B moonshot, and $3.2B HIV-scale R&D">
            <line x1="268" y1="16" x2="268" y2="136" stroke="{PAL['border_strong']}" stroke-width="1"/>
            <line x1="418" y1="16" x2="418" y2="136" stroke="{PAL['border']}" stroke-width="1" stroke-dasharray="2,2"/>
            <line x1="568" y1="16" x2="568" y2="136" stroke="{PAL['border']}" stroke-width="1" stroke-dasharray="2,2"/>
            <line x1="718" y1="16" x2="718" y2="136" stroke="{PAL['border']}" stroke-width="1" stroke-dasharray="2,2"/>
            <text x="268" y="11" font-size="9" fill="{PAL['muted']}">$0</text>
            <text x="418" y="11" text-anchor="middle" font-size="9" fill="{PAL['muted']}">$50B</text>
            <text x="568" y="11" text-anchor="middle" font-size="9" fill="{PAL['muted']}">$100B</text>
            <text x="718" y="11" text-anchor="end" font-size="9" fill="{PAL['muted']}">$149B</text>
            {''.join(bar_rows_svg)}
          </svg>
        </div>

        <div class="de-box">
          <div>
            <div class="de-kicker">Peer-Reviewed ROI Anchor</div>
            <div class="de-val">€676M → €2.6B</div>
            <p class="de-copy"><strong>Gandjour (2024, PLoS ONE)</strong> proved for Germany alone that <strong>one effective drug</strong> adds 29,000 QALYs (€2.6B societal value), justifying <strong>€676M</strong> in optimal German public R&amp;D (<strong>3.85:1</strong> return, <strong>56×</strong> total US NIH ME/CFS spend) — even while excluding carer losses.</p>
          </div>
          <div class="mono" style="font-size:8.8px; color:{PAL['accent']}; font-weight:600;">PMID: 39024303 · Single Country</div>
        </div>
      </div>

      <div class="foot">
        <span>Sources: Jason &amp; Mirin 2021 · Mirin et al. 2022 · NIH RePORT FY2025 · Gandjour 2024 (PMID: 39024303) · Zhao 2023 (PMID: 38011828) · Geraghty 2019 (PMID: 28847166) · Close 2020 (PMID: 32974259)</span>
        <span class="foot-brand">samilab Observatory · CC BY 4.0</span>
      </div>
    </div>
    """
    return wrap_doc("Infographic 4: Three-Scenario Economic Reality", extra_css, body)


def build_negative_return_loop_html() -> str:
    """Plate 5: 5-Stage Causal Chain of Active Negative-Return Spending."""
    extra_css = f"""
    .chain {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 9px;
      flex: 1;
      align-items: stretch;
      margin-bottom: 10px;
    }}
    .stage {{
      background: {PAL['bg']};
      border: 1px solid {PAL['border']};
      border-top: 3px solid {PAL['danger']};
      border-radius: 3px;
      padding: 10px 10px 9px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      position: relative;
    }}
    .st-step {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 9px;
      font-weight: 600;
      color: {PAL['danger']};
      letter-spacing: 0.05em;
      margin-bottom: 3px;
    }}
    .st-title {{
      font-family: "Newsreader", Georgia, serif;
      font-size: 13.5px;
      font-weight: 600;
      line-height: 1.15;
      margin: 0 0 6px;
      color: {PAL['text']};
    }}
    .st-big {{
      font-size: 22px;
      font-weight: 700;
      color: {PAL['danger']};
      line-height: 1.05;
      margin: 0 0 2px;
    }}
    .st-big-sub {{
      font-size: 10px;
      font-weight: 700;
      color: {PAL['text']};
      margin: 0 0 8px;
      line-height: 1.25;
    }}
    .st-viz {{
      background: {PAL['surface']};
      border: 1px solid {PAL['border']};
      border-radius: 2px;
      padding: 7px 7px 6px;
      margin-bottom: 8px;
    }}
    .st-copy {{
      font-size: 10.3px;
      line-height: 1.38;
      color: {PAL['text_sec']};
      margin: 0 0 6px;
    }}
    .st-src {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 8.5px;
      color: {PAL['muted']};
      border-top: 1px solid {PAL['border']};
      padding-top: 5px;
    }}
    .flow-strip {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 9px;
      margin-bottom: 7px;
      align-items: center;
    }}
    .flow-arrow {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 9px;
      font-weight: 600;
      color: {PAL['badge_danger_tx']};
      background: {PAL['badge_danger_bg']};
      padding: 3px 6px;
      border-radius: 2px;
      text-align: center;
    }}
    .verdict-band {{
      background: {PAL['alt']};
      border: 1px solid {PAL['danger']};
      border-left-width: 4px;
      border-radius: 3px;
      padding: 9px 14px;
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 14px;
      align-items: center;
    }}
    .verdict-band p {{
      margin: 0;
      font-size: 11.2px;
      line-height: 1.38;
      color: {PAL['text']};
    }}
    """

    body = f"""
    <div class="frame">
      <div class="head">
        <div class="kicker">SAMILAB MULTIDIMENSIONAL BRIEF 05 · ANATOMY OF ACTIVE NEGATIVE RETURN</div>
        <h1>How current healthcare spends billions to make ME/CFS patients sicker</h1>
        <p class="sub">Five empirically linked stages show why explicit clinical denial and graded exercise prescriptions generate a net negative return — literally worse than passive inaction.</p>
      </div>

      <div class="flow-strip">
        <div class="flow-arrow">1. ONSET → DELAY</div>
        <div class="flow-arrow">2. DELAY → PROGNOSIS DROP</div>
        <div class="flow-arrow">3. PAID GET → WORSENING</div>
        <div class="flow-arrow">4. SEVERITY → 2.27× COST</div>
        <div class="flow-arrow">5. SPILLOVER &amp; WASTE</div>
      </div>

      <div class="chain">
        <!-- Stage 1 -->
        <div class="stage">
          <div>
            <div class="st-step">STAGE 01</div>
            <h2 class="st-title">Diagnostic Odyssey &amp; Dismissal</h2>
            <p class="st-big">90.5%</p>
            <p class="st-big-sub">told symptoms were psychosomatic</p>
            <div class="st-viz">
              <svg viewBox="0 0 148 66" width="100%" height="66" role="img" aria-label="90.5% told psychosomatic and 84-91% undiagnosed">
                <text x="0" y="10" font-size="8.8" font-weight="700" fill="{PAL['text']}">Told psychosomatic (CH)</text>
                <rect x="0" y="14" width="144" height="10" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="14" width="{144*0.905:.1f}" height="10" rx="1.5" fill="{PAL['danger']}"/>
                <text x="144" y="10" text-anchor="end" font-size="8.8" font-weight="700" fill="{PAL['danger']}">90.5%</text>
                <text x="0" y="38" font-size="8.8" font-weight="700" fill="{PAL['text']}">Undiagnosed (US IOM)</text>
                <rect x="0" y="42" width="144" height="10" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="42" width="{144*0.875:.1f}" height="10" rx="1.5" fill="{PAL['chart_muted']}"/>
                <text x="144" y="38" text-anchor="end" font-size="8.8" font-weight="700" fill="{PAL['text']}">84–91%</text>
                <text x="0" y="63" font-size="8.5" fill="{PAL['muted']}">6.7 yr delay · 11.1 visits · 2.6 misdx</text>
              </svg>
            </div>
            <p class="st-copy">Patients spend <strong>6.7 years</strong>, <strong>11.1 appointments</strong>, and <strong>2.6 misdiagnoses</strong> seeking answers; 13.5% travel abroad.</p>
          </div>
          <div class="st-src">Tschopp 2023 (PMID: 36852237)<br>IOM 2015 (PMID: 25695122)</div>
        </div>

        <!-- Stage 2 -->
        <div class="stage">
          <div>
            <div class="st-step">STAGE 02</div>
            <h2 class="st-title">Delay &amp; Invalidation Erode Prognosis</h2>
            <p class="st-big">OR 0.98</p>
            <p class="st-big-sub">recovery odds fall with delay (p=0.036)</p>
            <div class="st-viz">
              <svg viewBox="0 0 148 66" width="100%" height="66" role="img" aria-label="Only 8.3% recovery in French cohort and 11,307 invalidation meta-synthesis">
                <text x="0" y="10" font-size="8.8" font-weight="700" fill="{PAL['text']}">Hospital cohort (N=168)</text>
                <rect x="0" y="15" width="144" height="12" rx="1.5" fill="{PAL['badge_danger_bg']}"/>
                <rect x="0" y="15" width="{144*0.083:.1f}" height="12" rx="1.5" fill="{PAL['accent']}"/>
                <rect x="{144*0.083:.1f}" y="15" width="{144*0.048:.1f}" height="12" fill="{PAL['blue']}"/>
                <text x="0" y="38" font-size="8.5" fill="{PAL['accent']}" font-weight="700">8.3% rec</text>
                <text x="48" y="38" font-size="8.5" fill="{PAL['blue']}" font-weight="700">4.8% imp</text>
                <text x="144" y="38" text-anchor="end" font-size="8.5" fill="{PAL['danger']}" font-weight="700">86.9% ill</text>
                <line x1="0" y1="46" x2="144" y2="46" stroke="{PAL['border']}" stroke-width="1"/>
                <text x="0" y="58" font-size="8.5" font-weight="700" fill="{PAL['text']}">151 studies · N=11,307:</text>
                <text x="0" y="66" font-size="8.2" fill="{PAL['muted']}">trauma + care avoidance</text>
              </svg>
            </div>
            <p class="st-copy">Diagnostic delay directly impairs recovery. Invalidation drives care trauma, avoidance, and compounding worsening.</p>
          </div>
          <div class="st-src">Ghali 2022 (PMID: 36292229)<br>Bontempo 2025 (PMID: 40310228)</div>
        </div>

        <!-- Stage 3 -->
        <div class="stage">
          <div>
            <div class="st-step">STAGE 03</div>
            <h2 class="st-title">Paid Direct Care + Harmful Exercise</h2>
            <p class="st-big">54–74%</p>
            <p class="st-big-sub">worsened by Graded Exercise (GET)</p>
            <div class="st-viz">
              <svg viewBox="0 0 148 66" width="100%" height="66" role="img" aria-label="GET harms 54-74% vs Pacing 44-82% benefit across 18,093 respondents">
                <text x="0" y="10" font-size="8.8" font-weight="700" fill="{PAL['danger']}">GET Harm (n=18,093)</text>
                <rect x="0" y="14" width="144" height="10" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="14" width="{144*0.74:.1f}" height="10" rx="1.5" fill="{PAL['danger']}" opacity="0.35"/>
                <rect x="0" y="14" width="{144*0.54:.1f}" height="10" rx="1.5" fill="{PAL['danger']}"/>
                <text x="144" y="10" text-anchor="end" font-size="8.8" font-weight="700" fill="{PAL['danger']}">54–74%</text>
                <text x="0" y="38" font-size="8.8" font-weight="700" fill="{PAL['accent']}">Pacing Benefit</text>
                <rect x="0" y="42" width="144" height="10" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="42" width="{144*0.82:.1f}" height="10" rx="1.5" fill="{PAL['accent']}" opacity="0.35"/>
                <rect x="0" y="42" width="{144*0.44:.1f}" height="10" rx="1.5" fill="{PAL['accent']}"/>
                <text x="144" y="38" text-anchor="end" font-size="8.8" font-weight="700" fill="{PAL['accent']}">44–82%</text>
                <text x="0" y="63" font-size="8.3" fill="{PAL['muted']}">NICE NG206 banned GET (1.11.14)</text>
              </svg>
            </div>
            <p class="st-copy">Direct spend hits <strong>AUD $23k/pt</strong> (12.1 GP + 10.6 specialist visits/yr) while exertion triggers muscle necrosis &amp; CPET collapse.</p>
          </div>
          <div class="st-src">Geraghty 2019 (PMID: 28847166)<br>Close 2020 · Appelman 2024</div>
        </div>

        <!-- Stage 4 -->
        <div class="stage">
          <div>
            <div class="st-step">STAGE 04</div>
            <h2 class="st-title">Severity Escalation Multiplies Cost</h2>
            <p class="st-big">2.27×</p>
            <p class="st-big-sub">indirect cost jump: mild → severe</p>
            <div class="st-viz">
              <svg viewBox="0 0 148 66" width="100%" height="66" role="img" aria-label="Severe disability indirect costs are 2.27x higher than mild disability">
                <text x="0" y="10" font-size="8.8" font-weight="700" fill="{PAL['text']}">Mild / No Disability</text>
                <rect x="0" y="14" width="{144*(1.0/2.27):.1f}" height="11" rx="1.5" fill="{PAL['chart_muted']}"/>
                <text x="{144*(1.0/2.27)+5:.1f}" y="23" font-size="8.8" font-weight="700" fill="{PAL['text']}">1.00×</text>
                <text x="0" y="39" font-size="8.8" font-weight="700" fill="{PAL['danger']}">Severe Disability</text>
                <rect x="0" y="43" width="144" height="11" rx="1.5" fill="{PAL['danger']}"/>
                <text x="139" y="51.5" text-anchor="end" font-size="8.8" font-weight="700" fill="{PAL['surface']}">2.27× indirect cost</text>
                <text x="0" y="65" font-size="8" fill="{PAL['muted']}">AUD $63.4k/pt · 25% housebound</text>
              </svg>
            </div>
            <p class="st-copy">Pushing working patients into severe/bedbound disability more than doubles societal loss, yet only <strong>1.06%</strong> of trials include them.</p>
          </div>
          <div class="st-src">Zhao 2023 (PMID: 38011828)<br>Pendergrast 2016 (PMID: 27127189)</div>
        </div>

        <!-- Stage 5 -->
        <div class="stage">
          <div>
            <div class="st-step">STAGE 05</div>
            <h2 class="st-title">Family &amp; Research Capital Spillover</h2>
            <p class="st-big">30.8%</p>
            <p class="st-big-sub">ME/CFS trials spent on rehab/GET</p>
            <div class="st-viz">
              <svg viewBox="0 0 148 66" width="100%" height="66" role="img" aria-label="30.8% behavioural trials, 24.85% unreported, and family FROM-16 score 17.9 of 32">
                <text x="0" y="10" font-size="8.5" font-weight="700" fill="{PAL['text']}">Family QoL (FROM-16)</text>
                <rect x="0" y="14" width="144" height="10" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="14" width="{144*(17.9/32.0):.1f}" height="10" rx="1.5" fill="{PAL['warn']}"/>
                <text x="144" y="10" text-anchor="end" font-size="8.5" font-weight="700" fill="{PAL['warn']}">17.9 / 32</text>
                <text x="0" y="38" font-size="8.8" font-weight="700" fill="{PAL['text']}">Unreported trials</text>
                <rect x="0" y="42" width="144" height="10" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="42" width="{144*0.2485:.1f}" height="10" rx="1.5" fill="{PAL['danger']}"/>
                <text x="144" y="38" text-anchor="end" font-size="8.8" font-weight="700" fill="{PAL['danger']}">24.85%</text>
                <text x="0" y="63" font-size="8.3" fill="{PAL['muted']}">2026 LC #1 trial class: exercise</text>
              </svg>
            </div>
            <p class="st-copy">1,418 families (30 countries) suffer major spillover (p&lt;0.0001). Even in 2026, exercise remains the #1 published Long COVID trial class.</p>
          </div>
          <div class="st-src">Vyas 2022 (PMID: 35501074)<br>Shan 2026 (PMID: 43214507)</div>
        </div>
      </div>

      <div class="verdict-band">
        <p><strong>Bottom Line for Policymakers:</strong> Current spending is not "zero cost." Public budgets pay for 6.7-year diagnostic odysseys, uncurative specialist churn, harmful exercise clinics (54%–74% worsening), £5M-scale flawed behavioural trials, and a <strong>2.27× severe-disability multiplier</strong> — producing worse outcomes than passive inaction.</p>
        <span class="pill pill-danger">NET NEGATIVE RETURN</span>
      </div>

      <div class="foot">
        <span>Sources: Tschopp 2023 · Ghali 2022 · Bontempo 2025 · Geraghty 2019 · Close 2020 · Appelman 2024 · Zhao 2023 · Vyas 2022 · Shan 2026 · NICE NG206 · Curated Corpus (N=1,034)</span>
        <span class="foot-brand">samilab Observatory · CC BY 4.0</span>
      </div>
    </div>
    """
    return wrap_doc("Infographic 5: Active Negative-Return Loop", extra_css, body)


def build_funding_disability_quadrant_html() -> str:
    """Plate 6: 4-Dimensional Neglect Map (NIH Funding × Ph2/3 Pipeline × Total Trials × Drugs + Bonuck 2026 YLD Equity)."""
    # Left scatter/bubble plot:
    # X = log10(FY2025 NIH RCDC $M) over [8, 300] (exact verified NIH FY25 actuals!)
    # Y = Unique Recruiting Phase 2/3 Trials over [0, 90] (exact verified CT.gov v2!)
    # Area = Total Interventional Trials (289 to 2,819)
    # Callout = FDA-approved disease-modifying drugs!
    plot_x0, plot_x1 = 54.0, 492.0
    plot_y0, plot_y1 = 36.0, 314.0  # y1 is bottom (0), y0 is top (100)

    def x_pos(nih_m: float) -> float:
        lo, hi = math.log10(8.0), math.log10(340.0)
        return plot_x0 + (math.log10(nih_m) - lo) / (hi - lo) * (plot_x1 - plot_x0)

    def y_pos(ph23: float) -> float:
        return plot_y1 - (ph23 / 100.0) * (plot_y1 - plot_y0)

    def rad(total_trials: int) -> float:
        return max(9.0, math.sqrt(total_trials) * 0.54)

    # Verified points: (name, nih_m, ph23, total_trials, drugs_label, color, label_dx, label_dy, anchor)
    pts = [
        ("ME/CFS", 12.0, 9.0, 289, "0 FDA drugs · EQ-5D -0.29", PAL["danger"], 16, -24, "start"),
        ("Long COVID", 98.0, 21.0, 495, "0 FDA drugs · 14% YLD", PAL["warn"], -14, 24, "end"),
        ("Rheumatoid Arthritis", 66.0, 63.0, 2611, ">15 DMARDs/biologics", PAL["chart_muted"], -14, -34, "end"),
        ("Multiple Sclerosis", 112.0, 73.0, 2819, ">20 FDA DMTs · 60% emp", PAL["accent"], 0, -38, "middle"),
        ("Systemic Lupus", 148.0, 82.0, 1136, "Targeted biologics", PAL["blue"], 18, -12, "start"),
    ]

    x_ticks = [10, 25, 50, 100, 250]
    y_ticks = [0, 20, 40, 60, 80]

    grid_svg = []
    # Highlight neglect dead-zone (bottom-left: <$30M NIH and <22 Ph2/3 trials)
    dz_x = x_pos(30.0)
    dz_y = y_pos(22.0)
    grid_svg.append(
        f'<rect x="{plot_x0}" y="{dz_y:.1f}" width="{dz_x - plot_x0:.1f}" height="{plot_y1 - dz_y:.1f}" '
        f'fill="{PAL["badge_danger_bg"]}" opacity="0.45"/>'
        f'<text x="{plot_x0 + 6}" y="{dz_y + 13:.1f}" font-size="8.6" font-weight="700" fill="{PAL["badge_danger_tx"]}">NEGLECT DEAD-ZONE</text>'
    )

    for xt in x_ticks:
        xp = x_pos(xt)
        grid_svg.append(
            f'<line x1="{xp:.1f}" y1="{plot_y0}" x2="{xp:.1f}" y2="{plot_y1}" stroke="{PAL["border"]}" stroke-width="1" stroke-dasharray="2,2"/>'
            f'<text x="{xp:.1f}" y="{plot_y1 + 15}" text-anchor="middle" font-size="9.5" fill="{PAL["muted"]}">${xt}M</text>'
        )
    for yt in y_ticks:
        yp = y_pos(yt)
        grid_svg.append(
            f'<line x1="{plot_x0}" y1="{yp:.1f}" x2="{plot_x1}" y2="{yp:.1f}" stroke="{PAL["border"]}" stroke-width="1" stroke-dasharray="2,2"/>'
            f'<text x="{plot_x0 - 8}" y="{yp + 3.5:.1f}" text-anchor="end" font-size="9.5" fill="{PAL["muted"]}">{yt}</text>'
        )

    # Axes
    grid_svg.append(
        f'<line x1="{plot_x0}" y1="{plot_y1}" x2="{plot_x1}" y2="{plot_y1}" stroke="{PAL["border_strong"]}" stroke-width="1.2"/>'
        f'<line x1="{plot_x0}" y1="{plot_y0}" x2="{plot_x0}" y2="{plot_y1}" stroke="{PAL["border_strong"]}" stroke-width="1.2"/>'
    )

    # Draw bubbles (largest first so smaller bubbles never hide)
    bubbles_svg = []
    for name, nih_m, ph23, tot, dlab, col, dx, dy, anchor in sorted(pts, key=lambda p: -p[3]):
        cx, cy, r = x_pos(nih_m), y_pos(ph23), rad(tot)
        fill_op = "0.26" if name != "ME/CFS" else "0.38"
        bubbles_svg.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" fill-opacity="{fill_op}" stroke="{col}" stroke-width="2"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="{col}"/>'
        )

    # Labels with explicit zero-collision, zero-clipping positions inside viewBox 0..510
    labels_svg = []
    manual_labels = [
        # (name, nih_m, ph23, tot, dlab, col, lx, ly, anchor, line_tx, line_ty)
        ("ME/CFS", 12.0, 9.0, 289, "0 FDA drugs · EQ-5D -0.29", PAL["danger"], x_pos(12.0) + 24, y_pos(9.0) + 2, "start", x_pos(12.0) + 21, y_pos(9.0) + 2),
        ("Long COVID", 98.0, 21.0, 495, "0 FDA drugs · 14% YLD", PAL["warn"], x_pos(98.0) - 22, y_pos(21.0) + 2, "end", x_pos(98.0) - 18, y_pos(21.0) + 2),
        ("Rheumatoid Arthritis", 66.0, 63.0, 2611, "2,611 trials · >15 DMARDs", PAL["chart_muted"], x_pos(66.0) - 34, y_pos(63.0) - 10, "end", x_pos(66.0) - 30, y_pos(63.0) - 8),
        ("Multiple Sclerosis", 112.0, 73.0, 2819, "2,819 trials · >20 FDA DMTs", PAL["accent"], x_pos(112.0) - 18, y_pos(73.0) - 42, "end", x_pos(112.0) - 14, y_pos(73.0) - 36),
        ("Systemic Lupus", 148.0, 82.0, 1136, "1,136 trials · Biologics", PAL["blue"], 498.0, y_pos(82.0) + 86, "end", x_pos(148.0) + 12, y_pos(82.0) + 72),
    ]
    for name, nih_m, ph23, tot, dlab, col, lx, ly, anchor, ltx, lty in manual_labels:
        cx, cy = x_pos(nih_m), y_pos(ph23)
        labels_svg.append(
            f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ltx:.1f}" y2="{lty:.1f}" stroke="{col}" stroke-width="1.1" opacity="0.7"/>'
            f'<text x="{lx:.1f}" y="{ly - 2:.1f}" text-anchor="{anchor}" font-size="10.2" font-weight="700" fill="{col}">{name} (${int(nih_m)}M · {int(ph23)} Ph2/3)</text>'
            f'<text x="{lx:.1f}" y="{ly + 10:.1f}" text-anchor="{anchor}" font-size="8.9" fill="{PAL["text_sec"]}">{dlab}</text>'
        )

    # Right panel: Bonuck et al. 2026 (69 conditions YLD equity)
    yld_rows = [
        ("#1 Worst · ME/CFS", 1.0, "<1% ($13M vs $245M med)", PAL["danger"]),
        ("#7 · Gall Bladder", 9.0, "9%", PAL["chart_muted"]),
        ("#8 · Long COVID", 14.0, "14% ($106M vs $740M)", PAL["warn"]),
        ("#10 · Anxiety", 17.0, "17%", PAL["chart_muted"]),
        ("Fair Disability Parity", 100.0, "100% YLD-commensurate", PAL["accent"]),
    ]
    yld_svg = []
    yy = 18
    for lbl, pct, val_txt, col in yld_rows:
        w = max(2.5, (pct / 100.0) * 195.0)
        yld_svg.append(
            f'<text x="0" y="{yy}" font-size="10" font-weight="{"700" if pct in (1.0, 14.0, 100.0) else "400"}" fill="{col if pct in (1.0, 100.0) else PAL["text"]}">{lbl}</text>'
            f'<rect x="0" y="{yy+5}" width="195" height="11" rx="1.5" fill="{PAL["alt"]}"/>'
            f'<rect x="0" y="{yy+5}" width="{w:.1f}" height="11" rx="1.5" fill="{col}"/>'
            f'<text x="202" y="{yy+14}" font-size="9.5" font-weight="700" fill="{col if pct in (1.0, 14.0, 100.0) else PAL["text_sec"]}">{val_txt}</text>'
        )
        yy += 32

    extra_css = f"""
    .quad-grid {{
      display: grid;
      grid-template-columns: 1.32fr 0.92fr;
      gap: 14px;
      flex: 1;
      align-items: stretch;
    }}
    .q-panel {{
      background: {PAL['bg']};
      border: 1px solid {PAL['border']};
      border-radius: 3px;
      padding: 11px 13px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .q-title {{
      font-size: 12px;
      font-weight: 700;
      color: {PAL['text']};
      margin: 0 0 2px;
    }}
    .q-sub {{
      font-size: 10px;
      color: {PAL['muted']};
      margin: 0 0 6px;
    }}
    .callout {{
      background: {PAL['alt']};
      border: 1px solid {PAL['border_strong']};
      border-left: 3px solid {PAL['danger']};
      border-radius: 2px;
      padding: 8px 10px;
      margin-top: 8px;
    }}
    .callout h3 {{
      margin: 0 0 3px;
      font-size: 11px;
      font-weight: 700;
      color: {PAL['danger']};
    }}
    .callout p {{
      margin: 0;
      font-size: 10.2px;
      line-height: 1.36;
      color: {PAL['text_sec']};
    }}
    .anchor-strip {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-top: 8px;
    }}
    .anchor-mini {{
      background: {PAL['surface']};
      border: 1px solid {PAL['border']};
      border-radius: 2px;
      padding: 7px 9px;
    }}
    .anchor-mini strong {{
      display: block;
      font-size: 13px;
      color: {PAL['text']};
    }}
    .anchor-mini span {{
      font-size: 9.6px;
      color: {PAL['text_sec']};
      line-height: 1.28;
      display: block;
    }}
    """

    body = f"""
    <div class="frame">
      <div class="head">
        <div class="kicker">SAMILAB MULTIDIMENSIONAL BRIEF 06 · FOUR-DIMENSIONAL NEGLECT MAP (69 NIH CONDITIONS)</div>
        <h1>ME/CFS sits alone in the neglect zone: #1 worst disability funding (&lt;1%), 9 trials, zero drugs</h1>
        <p class="sub">Comparing FY2025 NIH RCDC spending (log scale), recruiting Phase 2/3 pipeline, total interventional trials (bubble area), approved therapies, and 2026 YLD equity.</p>
      </div>

      <div class="quad-grid">
        <div class="q-panel">
          <div>
            <div class="q-title">NIH Funding vs. Phase 2/3 Pipeline, Total Trials (Bubble Area) &amp; Approved Drugs</div>
            <div class="q-sub">Bubble area ∝ total ClinicalTrials.gov v2 interventional trials (289 to 2,819). Stroke ($422M) &amp; Breast Cancer ($757M) sit off-scale right.</div>
          </div>
          <svg viewBox="0 0 510 356" width="100%" height="356" role="img" aria-label="4-dimensional bubble plot showing ME/CFS alone at $12M NIH, 9 Ph2/3 trials, 289 total trials, and 0 drugs vs MS, Lupus, RA, and Long COVID">
            {''.join(grid_svg)}
            {''.join(bubbles_svg)}
            {''.join(labels_svg)}
            <text x="{(plot_x0+plot_x1)/2:.1f}" y="346" text-anchor="middle" font-size="10.2" font-weight="700" fill="{PAL['text']}">FY2025 NIH RCDC Actual Spending (Log Scale, USD Millions) →</text>
            <text x="15" y="{(plot_y0+plot_y1)/2:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="{PAL['text']}" transform="rotate(-90 15 {(plot_y0+plot_y1)/2:.1f})">Unique Recruiting Phase 2/3 Trials (CT.gov v2) →</text>
          </svg>
        </div>

        <div class="q-panel">
          <div>
            <div class="q-title">YLD-Proportionate NIH Funding (69 Conditions)</div>
            <div class="q-sub">Bonuck et al. 2026 (Nature Communications Medicine, PMID: 41917225)</div>
            <svg viewBox="0 0 335 178" width="100%" height="178" role="img" aria-label="ME/CFS ranks #1 worst of 69 NIH conditions at under 1% of YLD-proportionate funding">
              <line x1="195" y1="6" x2="195" y2="170" stroke="{PAL['accent']}" stroke-width="1.2" stroke-dasharray="3,2"/>
              {''.join(yld_svg)}
            </svg>
          </div>

          <div class="callout">
            <h3>5.2× Sex Disparity in NIH Disability Funding</h3>
            <p>Across 68 NIH RCDC conditions, male-predominant diseases receive <strong>$7.0M/YLD</strong> vs. <strong>$1.3M/YLD</strong> for female-predominant diseases (<strong>5.2×</strong>, p=0.007). YLDs explain only <strong>6.5%</strong> of NIH funding variance (R²=0.065).</p>
          </div>

          <div class="anchor-strip">
            <div class="anchor-mini">
              <strong style="color:{PAL['danger']};">35.2× less than Stroke</strong>
              <span>ME/CFS EQ-5D (-0.29) is &gt;2× worse than Stroke (-0.14), yet Stroke receives $422M vs. $12M.</span>
            </div>
            <div class="anchor-mini">
              <strong style="color:{PAL['accent']};">Funding creates drugs</strong>
              <span>MS ($112M NIH, 2,819 trials) yields &gt;20 FDA DMTs &amp; 60% work retention vs. 0 drugs &amp; 35% in ME/CFS.</span>
            </div>
          </div>
        </div>
      </div>

      <div class="foot">
        <span>Sources: Bonuck et al. 2026 (PMID: 41917225) · NIH RePORT RCDC FY2025 · ClinicalTrials.gov v2 (2026-12-18) · Falk Hvidberg 2015 (PMID: 26147503) · Cagol 2025 (PMID: 41080911)</span>
        <span class="foot-brand">samilab Observatory · CC BY 4.0</span>
      </div>
    </div>
    """
    return wrap_doc("Infographic 6: Four-Dimensional Neglect Map", extra_css, body)


def build_cold_reader_60s_html() -> str:
    """Plate 7: Zero-Jargon 30-Second Cold-Reader Visual Brief."""
    extra_css = f"""
    .cols {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 11px;
      flex: 1;
      align-items: stretch;
      margin-bottom: 9px;
    }}
    .col {{
      background: {PAL['bg']};
      border: 1px solid {PAL['border']};
      border-top-width: 3px;
      border-radius: 3px;
      padding: 11px 11px 9px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .c-teal {{ border-top-color: {PAL['accent']}; }}
    .c-red {{ border-top-color: {PAL['danger']}; }}
    .c-step {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 9px;
      font-weight: 600;
      letter-spacing: 0.06em;
      margin-bottom: 3px;
    }}
    .c-h {{
      font-family: "Newsreader", Georgia, serif;
      font-size: 15.5px;
      font-weight: 600;
      line-height: 1.16;
      margin: 0 0 6px;
      color: {PAL['text']};
    }}
    .c-lead {{
      font-size: 10.8px;
      line-height: 1.38;
      color: {PAL['text_sec']};
      margin: 0 0 8px;
    }}
    .c-chart {{
      background: {PAL['surface']};
      border: 1px solid {PAL['border']};
      border-radius: 2px;
      padding: 8px 8px 6px;
      margin-bottom: 8px;
    }}
    .c-facts {{
      margin: 0;
      padding-left: 14px;
      font-size: 10.4px;
      line-height: 1.38;
      color: {PAL['text']};
    }}
    .c-facts li {{ margin-bottom: 3.5px; }}
    .c-ref {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 8.5px;
      color: {PAL['muted']};
      border-top: 1px solid {PAL['border']};
      padding-top: 5px;
      margin-top: 6px;
    }}
    .gloss {{
      background: {PAL['alt']};
      border: 1px solid {PAL['border']};
      border-radius: 3px;
      padding: 7px 11px;
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 8px;
      font-size: 9.2px;
      line-height: 1.3;
      color: {PAL['text_sec']};
    }}
    .gloss strong {{
      font-family: "IBM Plex Mono", monospace;
      color: {PAL['accent']};
      font-size: 9px;
      display: block;
    }}
    """

    body = f"""
    <div class="frame">
      <div class="head">
        <div class="kicker">SAMILAB MULTIDIMENSIONAL BRIEF 07 · ZERO-CONTEXT COLD-READER SYNTHESIS</div>
        <h1>ME/CFS in 30 seconds: four verifiable facts that leave no room for doubt</h1>
        <p class="sub">Designed for a first-time visitor with zero prior knowledge: what it is, how severe it is, why today's model fails actively, and why biomedical investment always pays back.</p>
      </div>

      <div class="cols">
        <!-- Col 1 -->
        <div class="col c-teal">
          <div>
            <div class="c-step" style="color:{PAL['accent']};">01 · WHAT IT IS</div>
            <h2 class="c-h">Not "tiredness" — proven physical biology</h2>
            <p class="c-lead">A severe, multisystem post-infectious biological disease with objective genomic, vascular, and cellular markers.</p>
            <div class="c-chart">
              <svg viewBox="0 0 185 88" width="100%" height="88" role="img" aria-label="Three biological proof anchors">
                <text x="0" y="10" font-size="9" font-weight="700" fill="{PAL['accent']}">DecodeME GWAS (N=275k)</text>
                <rect x="0" y="14" width="182" height="10" rx="1.5" fill="{PAL['badge_teal_bg']}"/>
                <text x="5" y="22" font-size="8.5" font-weight="700" fill="{PAL['badge_teal_tx']}">8 neural/immune loci · 0 psych overlap</text>
                <text x="0" y="39" font-size="9" font-weight="700" fill="{PAL['blue']}">2-Day CPET (N=155)</text>
                <rect x="0" y="43" width="182" height="10" rx="1.5" fill="{PAL['badge_blue_bg']}"/>
                <text x="5" y="51" font-size="8.5" font-weight="700" fill="{PAL['badge_blue_tx']}">Objective Day-2 VO2 &amp; work collapse</text>
                <text x="0" y="68" font-size="9" font-weight="700" fill="{PAL['danger']}">Muscle Biopsy Post-PEM (N=46)</text>
                <rect x="0" y="72" width="182" height="10" rx="1.5" fill="{PAL['badge_danger_bg']}"/>
                <text x="5" y="80" font-size="8.5" font-weight="700" fill="{PAL['badge_danger_tx']}">Tissue necrosis &amp; amyloid deposits</text>
              </svg>
            </div>
            <ul class="c-facts">
              <li><strong>3.3M</strong> US adults (1.3%); &gt;580k Canada.</li>
              <li><strong>4.93×</strong> higher risk after SARS-CoV-2 (4.5% vs 0.6%).</li>
              <li>Hallmark <strong>PEM</strong>: delayed 12–72 h collapse after exertion.</li>
            </ul>
          </div>
          <div class="c-ref">DecodeME 2025 · PMID: 38965566, 38177128, 38085820, 39804551</div>
        </div>

        <!-- Col 2 -->
        <div class="col c-red">
          <div>
            <div class="c-step" style="color:{PAL['danger']};">02 · HOW SEVERE</div>
            <h2 class="c-h">Worse quality of life than stroke or cancer</h2>
            <p class="c-lead">Strikes working-age adults, ends most careers, leaves 1 in 4 housebound, and rarely resolves on its own.</p>
            <div class="c-chart">
              <svg viewBox="0 0 185 88" width="100%" height="88" role="img" aria-label="EQ-5D disutility and employment drop">
                <text x="0" y="10" font-size="9" font-weight="700" fill="{PAL['danger']}">ME/CFS EQ-5D: -0.29 (#1 worst)</text>
                <rect x="0" y="14" width="176" height="10" rx="1.5" fill="{PAL['danger']}"/>
                <text x="0" y="36" font-size="9" fill="{PAL['text']}">Stroke EQ-5D: -0.14 (&lt;½ as bad)</text>
                <rect x="0" y="40" width="{176*(14/29):.1f}" height="10" rx="1.5" fill="{PAL['chart_muted']}"/>
                <line x1="0" y1="57" x2="182" y2="57" stroke="{PAL['border']}" stroke-width="1"/>
                <text x="0" y="69" font-size="9" font-weight="700" fill="{PAL['text']}">Employment: 89% pre → 35% post</text>
                <rect x="0" y="74" width="{176*0.89:.1f}" height="9" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="74" width="{176*0.35:.1f}" height="9" rx="1.5" fill="{PAL['danger']}"/>
                <text x="180" y="82" text-anchor="end" font-size="8.2" font-weight="700" fill="{PAL['danger']}">13% FT</text>
              </svg>
            </div>
            <ul class="c-facts">
              <li>Physical score <strong>26.8</strong> vs Depression <strong>45.4</strong>.</li>
              <li><strong>~25%</strong> housebound or bedbound.</li>
              <li>Only <strong>5%</strong> median spontaneous full recovery.</li>
            </ul>
          </div>
          <div class="c-ref">PMID: 26147503, 21619607, 29536371, 27127189, 15699087</div>
        </div>

        <!-- Col 3 -->
        <div class="col c-red">
          <div>
            <div class="c-step" style="color:{PAL['danger']};">03 · WHY TODAY FAILS</div>
            <h2 class="c-h">Paying billions for a negative return</h2>
            <p class="c-lead">Society isn't "saving money." It spends heavily on dismissal, harmful exercise, and wasted trials while funding &lt;1% of biology.</p>
            <div class="c-chart">
              <svg viewBox="0 0 185 88" width="100%" height="88" role="img" aria-label="Negative return metrics: <1% funding, 54-74% GET harm, 2.27x cost">
                <text x="0" y="10" font-size="9" font-weight="700" fill="{PAL['danger']}">NIH YLD Fair Share: &lt;1% (#1 last)</text>
                <rect x="0" y="14" width="182" height="9" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="14" width="3" height="9" rx="1" fill="{PAL['danger']}"/>
                <text x="0" y="36" font-size="9" font-weight="700" fill="{PAL['danger']}">Worsened by GET: 54%–74%</text>
                <rect x="0" y="40" width="182" height="9" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="40" width="{182*0.64:.1f}" height="9" rx="1.5" fill="{PAL['danger']}"/>
                <text x="0" y="62" font-size="9" font-weight="700" fill="{PAL['text']}">Severe vs Mild Cost: 2.27×</text>
                <rect x="0" y="66" width="{182/2.27:.1f}" height="7" rx="1" fill="{PAL['chart_muted']}"/>
                <rect x="0" y="76" width="182" height="8" rx="1" fill="{PAL['danger']}"/>
              </svg>
            </div>
            <ul class="c-facts">
              <li><strong>$12M/yr</strong> NIH ($3.64/pt) vs <strong>$149–$362B</strong> loss.</li>
              <li><strong>6.7 yr</strong> delay · <strong>90.5%</strong> dismissed as psychosomatic.</li>
              <li><strong>0</strong> FDA-approved drugs; 93.3% of trials fail rigor.</li>
            </ul>
          </div>
          <div class="c-ref">PMID: 41917225, 36852237, 28847166, 38011828</div>
        </div>

        <!-- Col 4 -->
        <div class="col c-teal">
          <div>
            <div class="c-step" style="color:{PAL['accent']};">04 · WHY ACTION WINS</div>
            <h2 class="c-h">Any biomedical budget is tiny vs. inaction</h2>
            <p class="c-lead">No realistic research investment can cost more than doing nothing — and every single breakthrough multiplies fiscal return.</p>
            <div class="c-chart">
              <svg viewBox="0 0 185 88" width="100%" height="88" role="img" aria-label="$1B moonshot is 0.67% of $149B loss and pays 15-36x at 10% cut">
                <text x="0" y="10" font-size="9" font-weight="700" fill="{PAL['text']}">Annual US Loss Floor: $149B</text>
                <rect x="0" y="14" width="182" height="12" rx="1.5" fill="{PAL['badge_danger_bg']}" stroke="{PAL['danger']}" stroke-width="1"/>
                <text x="0" y="40" font-size="9" font-weight="700" fill="{PAL['accent']}">$1B/yr Moonshot (83× NIH)</text>
                <rect x="0" y="44" width="182" height="12" rx="1.5" fill="{PAL['alt']}"/>
                <rect x="0" y="44" width="3" height="12" rx="1" fill="{PAL['accent']}"/>
                <text x="9" y="53" font-size="8.8" font-weight="700" fill="{PAL['accent']}">0.67% of loss · breakeven &lt;1%</text>
                <line x1="0" y1="63" x2="182" y2="63" stroke="{PAL['border']}" stroke-width="1"/>
                <text x="0" y="75" font-size="9" font-weight="700" fill="{PAL['accent']}">Germany: €676M R&amp;D → €2.6B</text>
                <text x="0" y="85" font-size="8.5" fill="{PAL['text_sec']}">MS proof: &gt;20 FDA drugs vs. 0</text>
              </svg>
            </div>
            <ul class="c-facts">
              <li>10% disability cut pays <strong>15×–36×/yr</strong> on $1B R&amp;D.</li>
              <li><strong>R²=0.68</strong> overlap solves Long COVID too.</li>
              <li>Open AI + strict evidence gates eliminate waste.</li>
            </ul>
          </div>
          <div class="c-ref">PMID: 39024303, 40627388, 41080911 · Mirin 2022</div>
        </div>
      </div>

      <div class="gloss">
        <div><strong>EQ-5D</strong>Standard 0–1 quality-of-life health score (-0.29 = worst).</div>
        <div><strong>PEM</strong>Delayed 12–72 h collapse after minor exertion.</div>
        <div><strong>CPET</strong>2-day cardiopulmonary exercise test proving Day-2 failure.</div>
        <div><strong>YLD</strong>Years lived with disability (burden equity metric).</div>
        <div><strong>GET</strong>Graded exercise therapy (banned by UK NICE NG206).</div>
        <div><strong>RCDC</strong>Official US NIH disease spending ledger ($12M FY25).</div>
      </div>

      <div class="foot">
        <span>All 50 verified primary sources logged in CC0 metadata catalog: design/brand-book/RESEARCH-SOURCES.json</span>
        <span class="foot-brand">samilab Observatory · CC BY 4.0</span>
      </div>
    </div>
    """
    return wrap_doc("Infographic 7: ME/CFS in 30 Seconds (Cold-Reader Brief)", extra_css, body)


def render_plate(slug: str, html_str: str) -> Path:
    out_png = ASSETS_DIR / f"{slug}.png"
    with tempfile.TemporaryDirectory() as td:
        html_path = Path(td) / f"{slug}.html"
        html_path.write_text(html_str, encoding="utf-8")
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--force-device-scale-factor=2",
            "--window-size=960,640",
            "--hide-scrollbars",
            "--virtual-time-budget=3000",
            f"--screenshot={out_png}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0 or not out_png.is_file():
            raise RuntimeError(f"Chrome failed for {slug}: rc={res.returncode}\n{res.stderr}")
    return out_png


def audit_png(path: Path) -> None:
    im = Image.open(path).convert("RGB")
    small = im.resize((480, 320))
    px = list(small.get_flattened_data() if hasattr(small, "get_flattened_data") else small.getdata())
    luma = sorted((0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0 * 100.0 for r, g, b in px)
    med = luma[len(luma) // 2]
    glare = sum(1 for r, g, b in px if r >= 250 and g >= 250 and b >= 250) / len(px) * 100.0
    print(f"OK {path.name:44s} size={im.size} median_luma={med:5.2f}% white_glare={glare:.4f}%")
    if glare > 0.0:
        raise RuntimeError(f"Pure white glare detected in {path.name}: {glare:.4f}%")
    if not (62.0 <= med <= 86.0):
        raise RuntimeError(f"Median luma out of [62, 86]% for {path.name}: {med:.2f}%")


def main() -> int:
    plates = [
        ("infographic-three-scenarios", build_three_scenarios_html()),
        ("infographic-negative-return-loop", build_negative_return_loop_html()),
        ("infographic-funding-disability-quadrant", build_funding_disability_quadrant_html()),
        ("infographic-cold-reader-60s", build_cold_reader_60s_html()),
    ]
    for slug, html_str in plates:
        out_png = render_plate(slug, html_str)
        audit_png(out_png)
    print("All 4 multidimensional cold-reader plates rendered and audited cleanly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
