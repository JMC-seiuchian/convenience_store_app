import streamlit as st

from common.session_manager import init_session
from common.navigation import (
    SCREEN_LOGIN,
    SCREEN_MENU,
    SCREEN_STOCK_ADJUST,
    SCREEN_LOGOUT,
    SCREEN_MAKER,
    get_current_screen,
)
from pages.login_page import render_login_page
from pages.menu_page import render_menu_page
from pages.logout_page import render_logout_page
from pages.maker_page import render_maker_page

def main():
    st.set_page_config(
        page_title="コンビニ販売管理システム",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    init_session()

    current_screen = get_current_screen()

    # 画面遷移時だけ各画面が初期表示用の処理を行えるようにする。
    previous_screen = st.session_state.get("_last_current_screen")
    screen_changed = previous_screen != current_screen
    st.session_state["_current_screen_changed"] = screen_changed
    st.session_state["_last_current_screen"] = current_screen

    # SCR007は共通メニューを修正せず、画面遷移時だけ初期化を予約する。
    if screen_changed and current_screen == SCREEN_STOCK_ADJUST:
        st.session_state["stock_adjust_reset_on_next_enter"] = True

    if current_screen == SCREEN_LOGIN:
        render_login_page()
    elif current_screen == SCREEN_MENU:
        render_menu_page()
    elif current_screen == SCREEN_LOGOUT:
        render_logout_page()
    elif current_screen == SCREEN_MAKER:
        render_maker_page()
    else:
        render_login_page()

if __name__ == "__main__":
    main()
