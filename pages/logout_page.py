# =========================================================
# ログアウト確認画面
# ファイル名：logout_page.py
# 役割：
#   ログアウト確認画面を表示し、はい／いいえで遷移を制御する
# =========================================================

import streamlit as st

from common.layout import apply_common_style, render_header, render_page_title
from common.navigation import SCREEN_LOGIN, SCREEN_MENU, navigate_to


# ---------------------------------------------------------
# ログアウト画面用CSS
# ---------------------------------------------------------
def apply_logout_style():
    """
    ログアウト確認画面専用のCSSを適用する。
    """

    st.markdown(
        """
        <style>
        .logout-message {
            text-align: center;
            font-size: 26px;
            font-weight: 800;
            color: #222222;
            margin-top: 8px;
            margin-bottom: 14px;



            
        }

        .logout-sub-message {
            text-align: center;
            font-size: 18px;
            color: #555555;
            margin-bottom: 28px;
        }

        .logout-line {
            border-top: 1px solid #d8dce0;
            margin: 20px 0 24px 0;
        }

        /* ログアウト確認枠 */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #cfd4dc !important;
            border-radius: 8px !important;
            background-color: rgba(255,255,255,0.96) !important;
            box-shadow: 0 1px 3px rgba(0,0,0,0.12);
            padding: 40px 52px 38px 52px !important;
        }

        /* ログアウト画面ボタン */
        div.stButton > button {
            width: 100% !important;
            min-width: 100% !important;
            height: 68px !important;
            background: linear-gradient(180deg, #1f66c1 0%, #1353a8 100%) !important;
            color: #ffffff !important;
            border: 1px solid #0d4a99 !important;
            border-radius: 6px !important;
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.22);
        }

        div.stButton > button p,
        div.stButton > button span,
        div[data-testid="stButton"] button p,
        div[data-testid="stButton"] button span {
            color: #ffffff !important;
            font-size: 22px !important;
            font-weight: 800 !important;
            line-height: 1.1 !important;
        }

        div.stButton > button:hover {
            background: linear-gradient(180deg, #2872d2 0%, #155bb5 100%) !important;
            color: #ffffff !important;
            border-color: #0d4a99 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# セッションクリア
# ---------------------------------------------------------
def clear_login_session():
    """
    ログアウト時にログイン情報をクリアする。
    """

    st.session_state["is_logged_in"] = False
    st.session_state["login_user_id"] = None
    st.session_state["login_id"] = None
    st.session_state["login_user_name"] = None
    st.session_state["role_id"] = None
    st.session_state["role_name"] = None
    st.session_state["screen_params"] = {}


# ---------------------------------------------------------
# ログアウト確認画面表示
# ---------------------------------------------------------
def render_logout_page():
    """
    SCR010 ログアウト確認画面を表示する。
    """

    apply_common_style()
    apply_logout_style()

    render_header(show_user=True)
    render_page_title("ログアウト確認")

    # 中央に確認枠を配置
    left, center, right = st.columns([1.35, 1.3, 1.35])

    with center:
        # ボタンも必ずこの枠の中に入れる
        with st.container(border=True):
            st.markdown(
                """
                <div class="logout-message">ログアウトしますか？</div>
                <div class="logout-sub-message">ログアウトすると、ログイン画面へ戻ります。</div>
                <div class="logout-line"></div>
                """,
                unsafe_allow_html=True,
            )

            col_yes, col_no = st.columns(2)

            with col_yes:
                if st.button("はい", key="btn_logout_yes", use_container_width=True):
                    clear_login_session()
                    navigate_to(SCREEN_LOGIN)
                    st.rerun()

            with col_no:
                if st.button("いいえ", key="btn_logout_no", use_container_width=True):
                    navigate_to(SCREEN_MENU)
                    st.rerun()
