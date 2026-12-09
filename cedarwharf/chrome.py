"""Letterhead, page shell, and footer shared by every route."""

import reflex as rx
from reflex.components.react_router import link as route_link

from cedarwharf.client import CLIENT_VARS, menu_flag, on_close_menu, on_toggle_menu
from cedarwharf.copy import BUSINESS, FOOTER_NOTE
from cedarwharf.keys import bind_keys

NAV = (
    ("home", "Home", "/"),
    ("services", "Services", "/services"),
    ("work", "Our Work", "/work"),
    ("about", "About", "/about"),
    ("quote", "Request a Quote", "/quote"),
)


def ornament() -> rx.Component:
    return rx.el.div(
        rx.el.span(aria_hidden="true"),
        class_name="ornament",
        aria_hidden="true",
    )


def _nav_anchor(label: str, href: str, current: str, key: str, kind: str) -> rx.Component:
    active = current == key
    props: dict = {
        "href": href,
        "class_name": f"{kind} is-active" if active else kind,
        "on_click": on_close_menu(),
    }
    if active:
        props["aria_current"] = "page"
    return route_link(label, **props)


def header(current: str) -> rx.Component:
    open_ = menu_flag()
    return rx.el.header(
        rx.el.div(
            route_link(
                rx.el.span(BUSINESS["mark"], class_name="logo-mark", aria_hidden="true"),
                rx.el.span(BUSINESS["short"], class_name="logo-name"),
                rx.el.span(BUSINESS["trade"], class_name="logo-trade"),
                href="/",
                class_name="logo",
                on_click=on_close_menu(),
            ),
            rx.el.button(
                rx.el.span(class_name="burger-line"),
                rx.el.span(class_name="burger-line"),
                rx.el.span(class_name="burger-line"),
                type="button",
                class_name="nav-toggle",
                aria_label=rx.cond(open_, "Close menu", "Open menu"),
                aria_expanded=open_,
                aria_controls="site-nav",
                on_click=on_toggle_menu(),
            ),
            rx.el.nav(
                *[
                    _nav_anchor(label, href, current, key, "nav-link")
                    for key, label, href in NAV
                ],
                id="site-nav",
                class_name=rx.cond(open_, "nav-links is-open", "nav-links"),
                aria_label="Primary",
            ),
            rx.el.p(
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="meta-phone",
                ),
                rx.el.span("·", class_name="meta-dot", aria_hidden="true"),
                rx.el.span(BUSINESS["region"]),
                rx.el.span("·", class_name="meta-dot meta-dot-hours", aria_hidden="true"),
                rx.el.span(BUSINESS["hours"], class_name="meta-hours"),
                class_name="head-meta",
            ),
            class_name="letterhead",
        ),
        class_name="site-header",
    )


def footer(current: str) -> rx.Component:
    return rx.el.footer(
        rx.el.p(BUSINESS["name"], class_name="footer-name"),
        rx.el.p(
            "General contracting for Seattle houses and small commercial jobs.",
            class_name="footer-tag",
        ),
        ornament(),
        rx.el.nav(
            *[
                _nav_anchor(label, href, current, key, "footer-link")
                for key, label, href in NAV
            ],
            class_name="footer-nav",
            aria_label="Footer",
        ),
        rx.el.div(
            rx.el.a(
                BUSINESS["phone_display"],
                href=f"tel:{BUSINESS['phone_tel']}",
            ),
            rx.el.a(
                BUSINESS["email"],
                href=f"mailto:{BUSINESS['email']}",
            ),
            rx.el.p(f"{BUSINESS['street']}, {BUSINESS['city_line']}"),
            rx.el.p(BUSINESS["hours"]),
            class_name="footer-contact",
        ),
        rx.el.p(FOOTER_NOTE, class_name="footer-note"),
        class_name="site-footer",
    )


def mast(kicker: str, title: str, lede: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(kicker, class_name="kicker"),
        ornament(),
        rx.el.h1(title),
        rx.el.p(lede, class_name="lede"),
        class_name="mast",
    )


def subhead(kicker: str, title: str, lede: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(kicker, class_name="kicker"),
        rx.el.h2(title, class_name="section-title"),
        rx.el.p(lede, class_name="lede"),
        class_name="subhead",
    )


def shell(current: str, *children) -> rx.Component:
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip"),
        rx.el.div(
            rx.el.div(class_name="site-bg-photo"),
            rx.el.div(class_name="site-bg-shade"),
            class_name="site-bg",
            aria_hidden="true",
        ),
        rx.el.div(
            *CLIENT_VARS,
            bind_keys(),
            header(current),
            rx.el.main(*children, id="main", class_name="page-main", tab_index=-1),
            footer(current),
            class_name="page",
            data_page=current,
        ),
        class_name="shell",
    )
