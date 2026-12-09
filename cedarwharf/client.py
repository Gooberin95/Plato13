"""Menu, gallery, and quote bindings.

The static Pages build keeps this state in the browser. ``reflex run`` uses
the Python state object instead.
"""

from cedarwharf.mode import STATIC

if STATIC:
    from cedarwharf.browser import (
        CLIENT_VARS,
        caption,
        close_lightbox,
        close_menu,
        count_label,
        gallery_index,
        gallery_next,
        gallery_prev,
        lightbox_open,
        menu_open,
        open_lightbox,
        quote_error,
        quote_submitted,
        quote_thanks,
        reset_quote,
        show_photo,
        submit_quote,
        toggle_menu,
    )
else:
    from cedarwharf.state import SiteState

    CLIENT_VARS = ()
    menu_open = SiteState.menu_open
    toggle_menu = SiteState.toggle_menu
    close_menu = SiteState.close_menu
    gallery_index = SiteState.gallery_index
    gallery_prev = SiteState.gallery_prev
    gallery_next = SiteState.gallery_next
    lightbox_open = SiteState.lightbox_open
    open_lightbox = SiteState.open_lightbox
    close_lightbox = SiteState.close_lightbox
    quote_submitted = SiteState.submitted
    quote_error = SiteState.error
    quote_thanks = SiteState.thanks
    reset_quote = SiteState.reset_quote
    submit_quote = SiteState.submit_quote
    show_photo = SiteState.show_photo
    caption = SiteState.gallery_caption
    count_label = SiteState.gallery_count


def menu_flag():
    return menu_open if not STATIC else menu_open.value


def slide_index():
    return gallery_index if not STATIC else gallery_index.value


def lightbox_flag():
    return lightbox_open if not STATIC else lightbox_open.value


def submitted_flag():
    return quote_submitted if not STATIC else quote_submitted.value


def error_text():
    return quote_error if not STATIC else quote_error.value


def thanks_text():
    return quote_thanks if not STATIC else quote_thanks.value


def caption_text():
    return caption if not STATIC else caption()


def count_text():
    return count_label if not STATIC else count_label()


def on_toggle_menu():
    return toggle_menu if not STATIC else toggle_menu()


def on_close_menu():
    return close_menu if not STATIC else close_menu()


def on_gallery_prev():
    return gallery_prev if not STATIC else gallery_prev()


def on_gallery_next():
    return gallery_next if not STATIC else gallery_next()


def on_open_lightbox():
    return open_lightbox if not STATIC else open_lightbox()


def on_close_lightbox():
    return close_lightbox if not STATIC else close_lightbox()


def on_show_photo(index: int):
    return show_photo(index)


def on_submit_quote():
    return submit_quote if not STATIC else submit_quote()


def on_reset_quote():
    return reset_quote if not STATIC else reset_quote()
