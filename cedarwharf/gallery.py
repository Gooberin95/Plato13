"""Previous-work carousel and lightbox."""

import reflex as rx

from cedarwharf.client import (
    caption_text,
    count_text,
    lightbox_flag,
    on_close_lightbox,
    on_gallery_next,
    on_gallery_prev,
    on_open_lightbox,
    on_show_photo,
    slide_index,
)
from cedarwharf.copy import GALLERY


def _photo(photo: dict) -> str:
    return rx.asset(photo["file"])


def _chevron(points_left: bool) -> rx.Component:
    path = "M14.5 6.5 L8.5 12 L14.5 17.5" if points_left else "M9.5 6.5 L15.5 12 L9.5 17.5"
    return rx.el.svg(
        rx.el.path(
            d=path,
            fill="none",
            stroke="currentColor",
            stroke_width="1.6",
            stroke_linecap="round",
            stroke_linejoin="round",
        ),
        view_box="0 0 24 24",
        width="22",
        height="22",
        aria_hidden="true",
        class_name="chevron",
    )


def _track() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.img(
                src=_photo(photo),
                alt=photo["alt"],
                class_name="gal-slide",
            )
            for photo in GALLERY
        ],
        class_name="gal-track",
        style={"--slide": slide_index()},
    )


def _meta() -> rx.Component:
    return rx.el.div(
        rx.el.p(caption_text(), class_name="gal-caption"),
        rx.el.p(count_text(), class_name="gal-count"),
        class_name="gal-meta",
    )


def _lightbox() -> rx.Component:
    return rx.cond(
        lightbox_flag(),
        rx.el.div(
            rx.el.button(
                type="button",
                class_name="lb-backdrop",
                aria_label="Close photo",
                on_click=on_close_lightbox(),
            ),
            rx.el.div(
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="lightbox-prev",
                    class_name="gal-arrow lb-prev",
                    aria_label="Previous photo",
                    on_click=on_gallery_prev(),
                ),
                rx.el.figure(
                    rx.el.div(
                        _track(),
                        class_name="lb-viewport",
                        id="lightbox-stage",
                    ),
                    rx.el.figcaption(
                        rx.el.span(caption_text()),
                        rx.el.span(count_text(), class_name="gal-count"),
                        class_name="lb-cap",
                    ),
                    class_name="lb-figure",
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="lightbox-next",
                    class_name="gal-arrow lb-next",
                    aria_label="Next photo",
                    on_click=on_gallery_next(),
                ),
                rx.el.button(
                    "×",
                    type="button",
                    id="lightbox-close",
                    class_name="lb-x",
                    aria_label="Close",
                    on_click=on_close_lightbox(),
                ),
                class_name="lb-ui",
                role="dialog",
                aria_modal="true",
                aria_label="Photo",
            ),
            class_name="lightbox",
        ),
    )


def gallery_section() -> rx.Component:
    index = slide_index()
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                _track(),
                rx.el.button(
                    type="button",
                    class_name="gal-open",
                    id="gallery-stage",
                    aria_label="Open larger photo",
                    on_click=on_open_lightbox(),
                ),
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="gallery-prev",
                    class_name="gal-arrow gal-prev",
                    aria_label="Previous photo",
                    on_click=on_gallery_prev(),
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="gallery-next",
                    class_name="gal-arrow gal-next",
                    aria_label="Next photo",
                    on_click=on_gallery_next(),
                ),
                class_name="gal-viewport",
            ),
            _meta(),
            rx.el.div(
                *[
                    rx.el.button(
                        rx.el.img(src=_photo(photo), alt="", class_name="gal-thumb-img"),
                        type="button",
                        class_name=rx.cond(
                            index == i,
                            "gal-thumb is-on",
                            "gal-thumb",
                        ),
                        role="tab",
                        aria_selected=index == i,
                        aria_label=photo["caption"],
                        on_click=on_show_photo(i),
                    )
                    for i, photo in enumerate(GALLERY)
                ],
                class_name="gal-thumbs",
                role="tablist",
                aria_label="Choose a photo",
            ),
            class_name="gal-mat",
        ),
        _lightbox(),
        class_name="gal-frame",
    )
