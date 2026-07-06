# =========================================================
# 画面共通レイアウト
# ファイル名：layout.py
# 役割：
#   全画面共通のヘッダー、ページタイトル、共通CSSを管理する
# =========================================================

import streamlit as st


# ---------------------------------------------------------
# 共通CSS
# ---------------------------------------------------------
def apply_common_style():
    """
    画面全体で使う共通CSSを適用する。
    """

    st.markdown(
        """
        <style>
        header[data-testid="stHeader"] {
            display: none !important;
            height: 0px !important;
        }

        div[data-testid="stToolbar"] {
            visibility: hidden !important;
            height: 0px !important;
            position: fixed !important;
        }

        div[data-testid="stDecoration"] {
            display: none !important;
        }

        .block-container {
            padding-top: 0rem !important;
            padding-left: 3.5rem !important;
            padding-right: 3.5rem !important;
            padding-bottom: 2rem !important;
            max-width: 100% !important;
        }

        .app-header {
            margin-left: -3.5rem;
            margin-right: -3.5rem;
            margin-top: 0rem;
            background: linear-gradient(180deg, #1f66c1 0%, #1353a8 100%);
            color: white;
            height: 40px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 64px;
            box-sizing: border-box;
            box-shadow: 0 1px 3px rgba(0,0,0,0.18);
        }

        .app-header-title {
            font-size: 21px;
            font-weight: 800;
            letter-spacing: 1px;
            line-height: 40px;
        }

        .app-header-user {
            font-size: 14px;
            font-weight: 700;
            line-height: 40px;
            text-align: right;
            white-space: nowrap;
        }

        .page-title {
            font-size: 38px;
            font-weight: 800;
            color: #2d2d2d;
            margin-top: 34px;
            margin-bottom: 20px;
        }

        .page-line {
            border-bottom: 1px solid #d8dde5;
            margin-bottom: 32px;
        }

        .menu-card-title {
            text-align: center;
            font-size: 30px;
            font-weight: 800;
            color: #2d2d2d;
            margin-top: 8px;
            margin-bottom: 20px;
        }

        .menu-card-line {
            border-bottom: 1px solid #d8dde5;
            margin-bottom: 24px;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #cfd4dc !important;
            border-radius: 8px !important;
            background-color: rgba(255,255,255,0.96) !important;
            box-shadow: 0 1px 3px rgba(0,0,0,0.12);
            padding: 28px 48px 36px 48px !important;
        }

        /* ボタン本体 */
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

        /* ボタン内部文字：42pxの半分相当 */
        div.stButton > button p,
        div.stButton > button span,
        div[data-testid="stButton"] button p,
        div[data-testid="stButton"] button span {
            font-size: 22px !important;
            font-weight: 800 !important;
            line-height: 1.1 !important;
            color: #ffffff !important;
        }

        div.stButton > button:hover {
            background: linear-gradient(180deg, #2872d2 0%, #155bb5 100%) !important;
            color: #ffffff !important;
            border-color: #0d4a99 !important;
        }

        div.stButton > button:active {
            background: #0f4f9f !important;
            color: #ffffff !important;
        }

        div.stButton {
            width: 100% !important;
            margin-bottom: 12px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# ログインユーザー表示文字列取得
# ---------------------------------------------------------
def get_header_user_text():
    user_name = st.session_state.get("login_user_name")
    role_name = st.session_state.get("role_name")

    if user_name and role_name:
        return f"{user_name} / {role_name}"

    if user_name:
        return str(user_name)

    return ""


# ---------------------------------------------------------
# 共通ヘッダー表示
# ---------------------------------------------------------
def render_header(show_user=True):
    user_text = get_header_user_text() if show_user else ""

    st.markdown(
        f"""
        <div class="app-header">
            <div class="app-header-title">コンビニ販売管理システム</div>
            <div class="app-header-user">{user_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# ページタイトル表示
# ---------------------------------------------------------
def render_page_title(title):
    st.markdown(
        f"""
        <div class="page-title">{title}</div>
        <div class="page-line"></div>
        """,
        unsafe_allow_html=True,
    )
