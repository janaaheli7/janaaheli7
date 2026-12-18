"""Generate dark-pink & yellow animated SVG showcase cards for latest GitHub projects."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape


@dataclass(frozen=True)
class ProjectCard:
    slug: str
    title: str
    repo: str
    tag: str
    line1: str
    line2: str
    stack: tuple[tuple[str, str], ...]
    badge_right: str
    accent: str
    link_label: str = "repo ↗"


PROJECTS: list[ProjectCard] = [
    ProjectCard(
        slug="aapke-liye",
        title="Aapke Liye",
        repo="AAPKE-LIE",
        tag="GENAI • FULL-STACK",
        line1="FastAPI + Google Gemini + React app",
        line2="backed by Firebase Firestore.",
        stack=(("TypeScript", "#ec4899"), ("Python", "#facc15"), ("Gemini", "#f472b6")),
        badge_right="DEC 2026",
        accent="#ec4899",
    ),
    ProjectCard(
        slug="lunawise",
        title="LunaWise",
        repo="NASA-SPACEAPP-CHALLENGE",
        tag="NASA SPACE APPS '26",
        line1="Compares lunar south pole landing sites",
        line2="by terrain Sun & Earth visibility.",
        stack=(("JavaScript", "#facc15"), ("Python", "#ec4899"), ("SpaceTech", "#fb923c")),
        badge_right="NOV 2026",
        accent="#facc15",
    ),
    ProjectCard(
        slug="pals",
        title="PALS AI",
        repo="Pals",
        tag="MULTI-AGENT AI",
        line1="Personal AI Life & Shopping Companions",
        line2="unified multi-agent commerce platform.",
        stack=(("TypeScript", "#ec4899"), ("Docker", "#facc15"), ("Agents", "#f472b6")),
        badge_right="NOV 2026",
        accent="#f472b6",
    ),
    ProjectCard(
        slug="relearn",
        title="Re:Learn",
        repo="BNB26_Opus_Internal_Round",
        tag="ML • EDTECH",
        line1="Cross-domain misconception graph tutor",
        line2="diagnosing algebra errors visually.",
        stack=(("Python", "#facc15"), ("Scikit-Learn", "#ec4899"), ("JS", "#fb923c")),
        badge_right="OCT 2026",
        accent="#facc15",
    ),
    ProjectCard(
        slug="library-system",
        title="Library System",
        repo="libary_system",
        tag="KOTLIN • LIVE DEMO",
        line1="Kotlin console + Ktor/Netty web server",
        line2="paired with a live GitHub Pages demo.",
        stack=(("Kotlin", "#ec4899"), ("HTML/CSS", "#facc15"), ("Ktor", "#f472b6")),
        badge_right="LIVE ↗",
        accent="#ec4899",
        link_label="live ↗",
    ),
    ProjectCard(
        slug="college-event",
        title="College Event",
        repo="college_event",
        tag="WEB PORTAL • LIVE",
        line1="Interactive college event showcase site",
        line2="deployed live on GitHub Pages.",
        stack=(("HTML", "#ec4899"), ("CSS", "#facc15"), ("JavaScript", "#fb923c")),
        badge_right="LIVE ↗",
        accent="#facc15",
        link_label="live ↗",
    ),
]


def render_card_svg(card: ProjectCard) -> str:
    """Render a 420x154 dark-theme cyber project card SVG."""
    w, h = 420, 154
    stack_items = []
    cx = 22
    for name, color in card.stack:
        stack_items.append(
            f'<circle cx="{cx}" cy="126" r="4" fill="{color}"/>'
            f'<text x="{cx + 9}" y="130" fill="#cbd5e1" font-size="11" font-weight="600" '
            f'font-family="\'Segoe UI\', Ubuntu, sans-serif">{escape(name)}</text>'
        )
        cx += 26 + len(name) * 6.7

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="accentBar-{card.slug}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ec4899"/>
      <stop offset="100%" stop-color="#facc15"/>
    </linearGradient>
  </defs>

  <!-- Card Surface -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="#12141c" stroke="#3b1d2e" stroke-width="1"/>
  <rect x="16" y="1" width="110" height="2.5" rx="1.25" fill="url(#accentBar-{card.slug})"/>

  <!-- Tag Pill -->
  <rect x="18" y="16" width="{18 + len(card.tag) * 6.6:.1f}" height="20" rx="10" fill="#1f1726" stroke="#3b1d2e" stroke-width="1"/>
  <text x="27" y="29.5" fill="{card.accent}" font-size="9.5" font-weight="700" letter-spacing="0.8" font-family="'Consolas', monospace">{escape(card.tag)}</text>

  <!-- Top-Right Status / Date -->
  <circle cx="{w - 82}" cy="26" r="3" fill="{card.accent}">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="{w - 18}" y="29.5" text-anchor="end" fill="#9ca3af" font-size="10" font-weight="600" font-family="'Consolas', monospace">{escape(card.badge_right)}</text>

  <!-- Title -->
  <text x="18" y="61" fill="#fdf2f8" font-size="18" font-weight="700" font-family="'Segoe UI', Ubuntu, sans-serif">{escape(card.title)}</text>

  <!-- Description -->
  <text x="18" y="83" fill="#cbd5e1" font-size="12" font-family="'Segoe UI', Ubuntu, sans-serif">{escape(card.line1)}</text>
  <text x="18" y="100" fill="#94a3b8" font-size="12" font-family="'Segoe UI', Ubuntu, sans-serif">{escape(card.line2)}</text>

  <!-- Bottom Divider & Stack -->
  <line x1="18" y1="112" x2="{w - 18}" y2="112" stroke="#2c2230" stroke-width="1"/>
  {"".join(stack_items)}
  <text x="{w - 18}" y="130" text-anchor="end" fill="{card.accent}" font-size="11" font-weight="600" font-family="'Consolas', monospace">{escape(card.link_label)}</text>
</svg>
'''


def main() -> None:
    out_dir = Path(__file__).resolve().parent.parent / "assets" / "projects"
    out_dir.mkdir(parents=True, exist_ok=True)
    for card in PROJECTS:
        target = out_dir / f"{card.slug}.svg"
        target.write_text(render_card_svg(card), encoding="utf-8")
        print(f"Wrote {target}")


if __name__ == "__main__":
    main()
