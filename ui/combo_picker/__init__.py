"""
Custom Streamlit component: a single control that both browses a known list
AND accepts a brand-new free-typed ID -- st.selectbox and st.text_input each
cover half of that (see ui/app.py's prior picker comment / README) but
neither can do both at once without fighting the other's behavior. This
owns its own DOM (ui/combo_picker/frontend/index.html) instead of gluing
two Streamlit widgets together, so clicking a known option updates instantly
and typing a new ID just works, in the same field.

Static component (no build step) -- the frontend is plain HTML/CSS/JS
implementing Streamlit's documented postMessage protocol by hand.
"""
import os

import streamlit.components.v1 as components

_FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "frontend")
_component_func = components.declare_component("combo_picker", path=_FRONTEND_DIR)


def combo_picker(options, value="", placeholder="Pick or type a viewer ID...", key=None):
    """Returns the current value: either a click-picked option or whatever
    was last typed/committed (blur, Enter, or 400ms after the last keystroke).
    """
    return _component_func(
        options=list(options), value=value, placeholder=placeholder, key=key, default=value
    )
