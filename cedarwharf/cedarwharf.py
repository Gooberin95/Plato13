"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.mode import STATIC
from cedarwharf.pages import about, home, quote, services, work


def _asset_css() -> str:
    photo = rx.asset("background.webp")
    display = rx.asset("fonts/playfair-display.woff2")
    display_italic = rx.asset("fonts/playfair-display-italic.woff2")
    sans = rx.asset("fonts/source-sans-3.woff2")
    return f"""
@font-face {{
  font-family: "Playfair Display";
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url("{display}") format("woff2");
}}
@font-face {{
  font-family: "Playfair Display";
  font-style: italic;
  font-weight: 400 700;
  font-display: swap;
  src: url("{display_italic}") format("woff2");
}}
@font-face {{
  font-family: "Source Sans 3";
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url("{sans}") format("woff2");
}}
:root {{
  --site-photo: url("{photo}");
}}
"""


_icon = rx.asset("favicon.svg")

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    enable_state=not STATIC,
    head_components=[
        rx.el.link(rel="icon", href=_icon, type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#14213D"),
        rx.el.meta(name="robots", content="noindex"),
        rx.el.style(_asset_css()),
    ],
)

_DESCRIPTION = (
    "Preview site for Cedarwharf Construction, a fictional Seattle general "
    "contractor. Remodels, additions, decks, and small commercial work."
)

app.add_page(
    home,
    route="/",
    title="Cedarwharf Construction — Seattle general contractor",
    description=_DESCRIPTION,
)
app.add_page(
    services,
    route="/services",
    title="Services — Cedarwharf Construction",
    description=_DESCRIPTION,
)
app.add_page(
    work,
    route="/work",
    title="Our Work — Cedarwharf Construction",
    description=_DESCRIPTION,
)
app.add_page(
    about,
    route="/about",
    title="About — Cedarwharf Construction",
    description=_DESCRIPTION,
)
app.add_page(
    quote,
    route="/quote",
    title="Request a Quote — Cedarwharf Construction",
    description=_DESCRIPTION,
)
