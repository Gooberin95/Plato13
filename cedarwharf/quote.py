"""Request-a-quote form. Submission stays in the browser."""

import reflex as rx

from cedarwharf.client import (
    error_text,
    on_reset_quote,
    on_submit_quote,
    submitted_flag,
    thanks_text,
)
from cedarwharf.copy import (
    BUDGETS,
    BUSINESS,
    FORM_NOTE,
    PROJECT_TYPES,
    TIMELINES,
)
from cedarwharf.mode import STATIC as STATIC_MODE


def _field(label: str, name: str, **props) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.input(name=name, class_name="field", required=True, **props),
        class_name="field-label",
    )


def _select(label: str, name: str, placeholder: str, options: list[str]) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.select(
            rx.el.option(placeholder, value=""),
            *[rx.el.option(option, value=option) for option in options],
            name=name,
            class_name="field field-select",
            required=True,
            default_value="",
        ),
        class_name="field-label",
    )


def _form() -> rx.Component:
    return rx.el.form(
        rx.cond(
            error_text() != "",
            rx.el.p(error_text(), class_name="form-error", role="alert"),
        ),
        rx.el.div(
            _field("Name", "name", type="text", auto_complete="name", max_length=80),
            _field("Phone", "phone", type="tel", auto_complete="tel", max_length=30),
            _field(
                "Email",
                "email",
                type="email",
                auto_complete="email",
                max_length=120,
            ),
            _select("Project type", "project_type", "Select a project type", PROJECT_TYPES),
            _field(
                "Address or neighborhood",
                "neighborhood",
                type="text",
                auto_complete="street-address",
                max_length=120,
            ),
            _select("Budget range", "budget", "Select a budget", BUDGETS),
            rx.el.div(
                _select("Timeline", "timeline", "Select a timeline", TIMELINES),
                class_name="span-2",
            ),
            rx.el.label(
                rx.el.span(
                    "Project description",
                    rx.el.span(" *", class_name="req"),
                    class_name="field-name",
                ),
                rx.el.textarea(
                    name="description",
                    class_name="field field-area",
                    required=True,
                    rows="5",
                    min_length=8,
                    max_length=2000,
                    placeholder="What needs to happen, and what is already decided?",
                ),
                class_name="field-label span-2",
            ),
            class_name="form-grid",
        ),
        rx.el.p(FORM_NOTE, class_name="form-note"),
        rx.el.button(
            "Request a quote",
            class_name="btn btn-primary btn-block",
            **(
                {"type": "submit"}
                if not STATIC_MODE
                else {"type": "button", "on_click": on_submit_quote()}
            ),
        ),
        id="quote-form",
        class_name="quote-form",
        no_validate=True,
        **({} if STATIC_MODE else {"on_submit": on_submit_quote()}),
    )


def _confirmation() -> rx.Component:
    return rx.el.div(
        rx.el.p("Request received", class_name="eyebrow"),
        rx.el.p(thanks_text(), class_name="confirm-copy", role="status"),
        rx.el.button(
            "Write another note",
            type="button",
            class_name="btn btn-ghost btn-on-cream",
            on_click=on_reset_quote(),
        ),
        class_name="confirm",
    )


def contact_card() -> rx.Component:
    return rx.el.aside(
        rx.el.p("Contact", class_name="kicker"),
        rx.el.h2("Call if the job is already moving."),
        rx.el.p("The form is for everything else.", class_name="lede"),
        rx.el.a(
            BUSINESS["phone_display"],
            href=f"tel:{BUSINESS['phone_tel']}",
            class_name="contact-phone",
        ),
        rx.el.a(
            BUSINESS["email"],
            href=f"mailto:{BUSINESS['email']}",
            class_name="contact-email",
        ),
        rx.el.p(
            BUSINESS["street"],
            rx.el.br(),
            BUSINESS["city_line"],
            class_name="contact-address",
        ),
        rx.el.p(BUSINESS["hours"], class_name="contact-hours"),
        class_name="contact-card",
        aria_label="Contact details",
    )


def quote_panel() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.cond(submitted_flag(), _confirmation(), _form()),
            class_name="quote-main",
        ),
        contact_card(),
        class_name="quote-layout",
    )

