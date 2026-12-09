"""Five routes: home, services, our work, about, and the quote."""

import reflex as rx
from reflex.components.react_router import link as route_link

from cedarwharf.chrome import mast, ornament, shell, subhead
from cedarwharf.client import on_close_menu
from cedarwharf.copy import (
    BUSINESS,
    FACTS,
    HERO,
    NEIGHBORHOODS,
    PROJECTS,
    REASONS,
    REVIEWS,
    SERVICES,
)
from cedarwharf.gallery import gallery_section
from cedarwharf.quote import quote_panel

_TEASERS = (
    {
        "href": "/services",
        "kicker": "Services",
        "title": "What we build",
        "body": (
            "Most of the work is houses. Some of it is a tenant space or a shop office. "
            "If it needs a permit and a crew, ask."
        ),
        "cta": "View services",
    },
    {
        "href": "/work",
        "kicker": "Our work",
        "title": "Previous work",
        "body": (
            "Sample photos for this preview, standing in for finished jobs. "
            "Swap the files and captions in one list when the real pictures are ready."
        ),
        "cta": "See the work",
    },
    {
        "href": "/about",
        "kicker": "About",
        "title": "A person who answers",
        "body": "You get a superintendent, not a call center. Same number from bid to walkthrough.",
        "cta": "Why Cedarwharf",
    },
    {
        "href": "/quote",
        "kicker": "Estimate",
        "title": "Tell us the job",
        "body": (
            "Share the neighborhood, the rough budget, and what you want done. "
            "A real site would put this in front of the estimator. This one stops on the page."
        ),
        "cta": "Request a quote",
    },
)


def _btn(label: str, href: str, kind: str) -> rx.Component:
    if href.startswith("tel:"):
        return rx.el.a(label, href=href, class_name=f"btn btn-{kind}")
    return route_link(label, href=href, class_name=f"btn btn-{kind}")


def home() -> rx.Component:
    return shell(
        "home",
        rx.el.section(
            rx.el.p(HERO["eyebrow"], class_name="eyebrow"),
            rx.el.h1(
                rx.el.span(HERO["title_lead"], class_name="h1-line"),
                rx.el.span(HERO["title_accent"], class_name="h1-line h1-accent"),
            ),
            rx.el.p(HERO["sub"], class_name="hero-sub"),
            rx.el.div(
                _btn("Request a quote", "/quote", "primary"),
                _btn(
                    f"Call {BUSINESS['phone_display']}",
                    f"tel:{BUSINESS['phone_tel']}",
                    "ghost",
                ),
                class_name="hero-actions",
            ),
            rx.el.div(
                *[
                    rx.el.div(
                        rx.el.span(number, class_name="fact-num"),
                        rx.el.span(title, class_name="fact-title"),
                        rx.el.span(body, class_name="fact-body"),
                    )
                    for number, title, body in FACTS
                ],
                class_name="fact-band",
            ),
            class_name="hero",
            aria_label="Introduction",
        ),
        rx.el.section(
            rx.el.p("On this site", class_name="kicker"),
            ornament(),
            rx.el.h2("Start with the part you need", class_name="section-title"),
            rx.el.div(
                *[
                    route_link(
                        rx.el.span(item["kicker"], class_name="teaser-kicker"),
                        rx.el.span(item["title"], class_name="teaser-title"),
                        rx.el.span(item["body"], class_name="teaser-body"),
                        rx.el.span(item["cta"], class_name="teaser-go"),
                        href=item["href"],
                        class_name="teaser",
                        on_click=on_close_menu(),
                    )
                    for item in _TEASERS
                ],
                class_name="teaser-grid",
            ),
            class_name="teasers",
            aria_label="Pages",
        ),
    )


def services() -> rx.Component:
    return shell(
        "services",
        mast(
            "Services",
            "What we build",
            "Most of the work is houses. Some of it is a tenant space or a shop office. If it needs a permit and a crew, ask.",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.span(f"{index:02d}", class_name="service-num"),
                    rx.el.div(
                        rx.el.h2(item["title"]),
                        rx.el.p(item["body"]),
                    ),
                    class_name="service-row",
                )
                for index, item in enumerate(SERVICES, start=1)
            ],
            class_name="service-list",
        ),
    )


def work() -> rx.Component:
    return shell(
        "work",
        mast(
            "Gallery",
            "Previous work",
            "Sample photos for this preview, standing in for finished jobs. Swap the files and captions in one list when the real pictures are ready.",
        ),
        gallery_section(),
        subhead(
            "Featured work",
            "Jobs in this tone",
            "Sample projects for this preview, so you can see how a finished job would read. Swap in your own.",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.p(item["where"], class_name="project-where"),
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="project-card",
                )
                for item in PROJECTS
            ],
            class_name="project-grid",
        ),
    )


def about() -> rx.Component:
    return shell(
        "about",
        mast(
            "About",
            "Why crews hire a lead like this",
            "You get a superintendent, not a call center. Same number from bid to walkthrough.",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.h2(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="reason-card",
                )
                for item in REASONS
            ],
            class_name="reason-grid",
        ),
        rx.el.p(
            "Put your Washington contractor registration and insurance carrier here.",
            class_name="fine fine-center",
        ),
        subhead(
            "Reviews",
            "How the work gets described",
            "Sample comments for this preview. They are not quotes from real customers.",
        ),
        rx.el.div(
            *[
                rx.el.figure(
                    rx.el.blockquote(rx.el.p(item["quote"])),
                    rx.el.figcaption(
                        rx.el.span(item["name"], class_name="review-name"),
                        rx.el.span(item["where"], class_name="review-where"),
                    ),
                    class_name="review",
                )
                for item in REVIEWS
            ],
            class_name="review-grid",
        ),
        subhead(
            "Service area",
            "Seattle and close-in",
            "The shop in this preview sits in SODO. The crew works Seattle and neighborhoods a short drive away. Farther out, ask.",
        ),
        rx.el.div(
            rx.el.ul(
                *[rx.el.li(name) for name in NEIGHBORHOODS],
                class_name="area-list",
            ),
            class_name="area-panel",
        ),
    )


def quote() -> rx.Component:
    return shell(
        "quote",
        mast(
            "Request a quote",
            "Tell us the job",
            "Share the neighborhood, the rough budget, and what you want done. A real site would put this in front of the estimator. This one stops on the page.",
        ),
        quote_panel(),
    )
