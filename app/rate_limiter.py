import streamlit as st
from app.config import settings

def check_rate_limit():
    if "request_count" not in st.session_state:
        st.session_state.request_count = 0

    if st.session_state.request_count >= settings.MAX_REQUESTS_PER_SESSION:
        return False

    st.session_state.request_count += 1
    return True