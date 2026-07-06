# =========================================================
# セッション共通処理
# ファイル名：session_manager.py
# 役割：
#   Streamlitのセッション情報を使って、
#   ログイン状態・ログインユーザー情報・画面間引き渡し情報を管理する
# =========================================================

import streamlit as st


# ---------------------------------------------------------
# セッション初期化
# ---------------------------------------------------------
def init_session():
    """
    セッションで使用する項目を初期化する。
    すでに値がある場合は上書きしない。
    """

    if "is_logged_in" not in st.session_state:
        st.session_state["is_logged_in"] = False

    if "login_user_id" not in st.session_state:
        st.session_state["login_user_id"] = None

    if "login_id" not in st.session_state:
        st.session_state["login_id"] = None

    if "login_user_name" not in st.session_state:
        st.session_state["login_user_name"] = None

    if "role_id" not in st.session_state:
        st.session_state["role_id"] = None

    if "role_name" not in st.session_state:
        st.session_state["role_name"] = None

    if "current_screen" not in st.session_state:
        st.session_state["current_screen"] = "SCR001"

    if "screen_params" not in st.session_state:
        st.session_state["screen_params"] = {}


# ---------------------------------------------------------
# ログイン情報保存
# ---------------------------------------------------------
def set_login_user(user):
    """
    ログイン成功時にユーザー情報をセッションへ保存する。

    引数：
        user : DBから取得したユーザー情報
               sqlite3.Row または dict を想定
    """

    st.session_state["is_logged_in"] = True
    st.session_state["login_user_id"] = user["user_id"]
    st.session_state["login_id"] = user["login_id"]
    st.session_state["login_user_name"] = user["user_name"]
    st.session_state["role_id"] = user["role_id"]
    st.session_state["role_name"] = user["role_name"]


# ---------------------------------------------------------
# ログイン状態確認
# ---------------------------------------------------------
def is_logged_in():
    """
    ログイン済みかどうかを返す。

    戻り値：
        True  : ログイン済み
        False : 未ログイン
    """

    return st.session_state.get("is_logged_in", False)


# ---------------------------------------------------------
# ログインユーザーID取得
# ---------------------------------------------------------
def get_login_user_id():
    """
    ログインユーザーIDを取得する。
    """

    return st.session_state.get("login_user_id")


# ---------------------------------------------------------
# ログインID取得
# ---------------------------------------------------------
def get_login_id():
    """
    ログインIDを取得する。
    """

    return st.session_state.get("login_id")


# ---------------------------------------------------------
# ログインユーザー名取得
# ---------------------------------------------------------
def get_login_user_name():
    """
    ログインユーザー名を取得する。
    """

    return st.session_state.get("login_user_name")


# ---------------------------------------------------------
# 権限ID取得
# ---------------------------------------------------------
def get_role_id():
    """
    権限IDを取得する。
    """

    return st.session_state.get("role_id")


# ---------------------------------------------------------
# 権限名取得
# ---------------------------------------------------------
def get_role_name():
    """
    権限名を取得する。
    """

    return st.session_state.get("role_name")


# ---------------------------------------------------------
# 現在画面ID設定
# ---------------------------------------------------------
def set_current_screen(screen_id):
    """
    現在表示する画面IDを設定する。

    引数：
        screen_id : 画面ID
                    例：SCR001、SCR002
    """

    st.session_state["current_screen"] = screen_id


# ---------------------------------------------------------
# 現在画面ID取得
# ---------------------------------------------------------
def get_current_screen():
    """
    現在表示する画面IDを取得する。
    """

    return st.session_state.get("current_screen", "SCR001")


# ---------------------------------------------------------
# 画面間引き渡し情報設定
# ---------------------------------------------------------
def set_screen_param(key, value):
    """
    画面間で引き渡す情報を保存する。

    例：
        SCR003で選択した商品IDをSCR006へ渡す
    """

    if "screen_params" not in st.session_state:
        st.session_state["screen_params"] = {}

    st.session_state["screen_params"][key] = value


# ---------------------------------------------------------
# 画面間引き渡し情報取得
# ---------------------------------------------------------
def get_screen_param(key, default=None):
    """
    画面間で引き渡された情報を取得する。
    """

    if "screen_params" not in st.session_state:
        return default

    return st.session_state["screen_params"].get(key, default)


# ---------------------------------------------------------
# 画面間引き渡し情報削除
# ---------------------------------------------------------
def clear_screen_params():
    """
    画面間引き渡し情報をすべて削除する。
    """

    st.session_state["screen_params"] = {}


# ---------------------------------------------------------
# ログアウト
# ---------------------------------------------------------
def logout():
    """
    ログアウト時にログイン情報を削除する。
    """

    st.session_state["is_logged_in"] = False
    st.session_state["login_user_id"] = None
    st.session_state["login_id"] = None
    st.session_state["login_user_name"] = None
    st.session_state["role_id"] = None
    st.session_state["role_name"] = None
    st.session_state["current_screen"] = "SCR001"
    st.session_state["screen_params"] = {}