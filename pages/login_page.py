# =========================================================
# ログイン画面
# ファイル名：login_page.py
# 役割：
#   ログイン画面を表示し、認証成功時にメニュー画面へ遷移する
# =========================================================

import streamlit as st
import streamlit.components.v1 as components
from services.auth_service import authenticate
from common.session_manager import set_login_user
from common.navigation import navigate_to, SCREEN_MENU


# ---------------------------------------------------------
# ログイン画面用CSS
# ---------------------------------------------------------
def apply_login_style():
    """
    ログイン画面の見た目を設定する。
    余計な上部表示や空白が出ないよう、ログイン画面専用で整える。
    """

    st.markdown(
        """
        <style>
        /* Streamlit標準の上部ヘッダー・装飾を非表示 */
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

        /* ページ全体の余白 */
        .block-container {
            padding-top: 0rem !important;
            padding-left: 3.5rem !important;
            padding-right: 3.5rem !important;
            padding-bottom: 2rem !important;
            max-width: 100% !important;
        }

        /* ログイン画面の上部帯 */
        .login-header {
            margin-left: -3.5rem;
            margin-right: -3.5rem;
            margin-top: 0rem;
            background: linear-gradient(180deg, #1f66c1 0%, #1353a8 100%);
            color: white;
            height: 40px;
            display: flex;
            align-items: center;
            padding: 0 64px;
            box-sizing: border-box;
            box-shadow: 0 1px 3px rgba(0,0,0,0.18);
            font-size: 21px;
            font-weight: 800;
            letter-spacing: 1px;



            
        }

        /*
          ログインフォームをカード化する。
          HTMLの<div>で無理に囲む方式をやめて、Streamlitのform自体をカードとして整える。
        */
        div[data-testid="stForm"] {
            width: 760px !important;
            margin: 72px auto 0 auto !important;
            border: 1px solid #c9cdd2 !important;
            border-radius: 8px !important;
            background-color: #ffffff !important;
            padding: 36px 42px 32px 42px !important;
            box-shadow: 0 2px 5px rgba(0,0,0,0.10) !important;
        }

        .login-title {
            text-align: center;
            font-size: 34px;
            font-weight: 800;
            color: #222;
            margin-bottom: 24px;
        }

        .login-line {
            border-top: 1px solid #d8dce0;
            margin: 0 0 26px 0;
        }

        .login-bottom-line {
            border-top: 1px solid #d8dce0;
            margin: 24px 0 24px 0;
        }

        .login-label {
            padding-top: 9px;
            font-size: 18px;
            font-weight: 800;
            color: #222;
        }

        /* 入力欄 */
        div[data-testid="stTextInput"] input {
            height: 42px !important;
            border: 1px solid #bfc5cc !important;
            border-radius: 5px !important;
            font-size: 18px !important;
        }

        /* ログインボタン */
        div[data-testid="stFormSubmitButton"] button {
            background-color: #1769c2 !important;
            background: linear-gradient(180deg, #2f7bd8 0%, #1769c2 100%) !important;
            color: #ffffff !important;
            border: 1px solid #0f56a3 !important;
            border-radius: 6px !important;
            height: 68px !important;
            width: 220px !important;
            font-size: 22px !important;
            font-weight: 800 !important;
            box-shadow: none !important;
        }

        div[data-testid="stFormSubmitButton"] button:hover,
        div[data-testid="stFormSubmitButton"] button:focus,
        div[data-testid="stFormSubmitButton"] button:active {
            background-color: #0f56a3 !important;
            background: linear-gradient(180deg, #236ec9 0%, #0f56a3 100%) !important;
            color: #ffffff !important;
            border: 1px solid #0b4b91 !important;
            box-shadow: none !important;
        }

        div[data-testid="stFormSubmitButton"] button p,
        div[data-testid="stFormSubmitButton"] button span {
            color: #ffffff !important;
            font-size: 22px !important;
            font-weight: 800 !important;
            line-height: 1.1 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# パスワード欄の入力履歴・自動補完抑止
# ---------------------------------------------------------
def apply_password_autocomplete_off_script():
    """パスワード欄だけに自動補完抑止属性を設定する。"""

    components.html(
        """
        <script>
        (function () {
            const parentDocument = window.parent.document;

            function applyPasswordAutocompleteOff() {
                const passwordInput = parentDocument.querySelector(
                    'input[aria-label="パスワード"][type="password"]'
                );

                if (!passwordInput) {
                    return;
                }

                passwordInput.setAttribute('autocomplete', 'new-password');
                passwordInput.setAttribute('autocorrect', 'off');
                passwordInput.setAttribute('autocapitalize', 'off');
                passwordInput.setAttribute('spellcheck', 'false');
                passwordInput.setAttribute('name', 'login_password_no_autofill');
                passwordInput.setAttribute('data-lpignore', 'true');
                passwordInput.setAttribute('data-1p-ignore', 'true');
                passwordInput.setAttribute('data-bwignore', 'true');
            }

            applyPasswordAutocompleteOff();
            setTimeout(applyPasswordAutocompleteOff, 100);
            setTimeout(applyPasswordAutocompleteOff, 500);

            const observer = new MutationObserver(applyPasswordAutocompleteOff);
            observer.observe(parentDocument.body, { childList: true, subtree: true });
        })();
        </script>
        """,
        height=0,
        width=0,
    )


# ---------------------------------------------------------
# エラーダイアログ
# ---------------------------------------------------------
@st.dialog("エラー")
def login_error_dialog(message):
    st.error(message)
    if st.button("OK", key="login_error_ok", use_container_width=True):
        st.rerun()


# ---------------------------------------------------------
# ログイン画面描画
# ---------------------------------------------------------
def render_login_page():
    """
    SCR001 ログイン画面を表示する。
    app.py から呼び出される関数名なので、変更しない。
    """

    apply_login_style()

    # 上部帯だけを表示する。ログインユーザー表示は出さない。
    st.markdown(
        '<div class="login-header">コンビニ販売管理システム</div>',
        unsafe_allow_html=True,
    )

    # ログインカードは st.form 自体をカード化する。
    # 以前のようにHTMLの<div>でStreamlit部品を囲まない。
    with st.form("login_form", clear_on_submit=False):
        st.markdown('<div class="login-title">ログイン</div>', unsafe_allow_html=True)
        st.markdown('<div class="login-line"></div>', unsafe_allow_html=True)

        label_col1, input_col1 = st.columns([1.1, 3.2])
        with label_col1:
            st.markdown('<div class="login-label">ログインID</div>', unsafe_allow_html=True)
        with input_col1:
            login_id = st.text_input(
                "ログインID",
                label_visibility="collapsed",
                key="login_id_input",
            )

        st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

        label_col2, input_col2 = st.columns([1.1, 3.2])
        with label_col2:
            st.markdown('<div class="login-label">パスワード</div>', unsafe_allow_html=True)
        with input_col2:
            password = st.text_input(
                "パスワード",
                type="password",
                label_visibility="collapsed",
                key="password_input",
            )

        st.markdown('<div class="login-bottom-line"></div>', unsafe_allow_html=True)

        left, center, right = st.columns([2.0, 1.2, 2.0])
        with center:
            login_button = st.form_submit_button(
                "ログイン",
                use_container_width=False,
            )

    # ログインID欄は変更せず、パスワード欄だけ履歴・自動補完を抑止する。
    # readonly は使わないため、パスワード欄はクリック直後から入力できる。
    apply_password_autocomplete_off_script()

    if login_button:
        if login_id.strip() == "":
            login_error_dialog("ログインIDを入力してください。")
            return

        if password.strip() == "":
            login_error_dialog("パスワードを入力してください。")
            return

        result = authenticate(login_id.strip(), password)

        if result["success"]:
            set_login_user(result["user"])
            navigate_to(SCREEN_MENU)
            st.rerun()
        else:
            login_error_dialog(result.get("message", "ログインに失敗しました。"))
