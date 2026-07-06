# =========================================================
# 画面遷移共通処理
# ファイル名：navigation.py
# 役割：
#   Streamlitのセッション情報を使って、
#   現在表示する画面IDを切り替える
# =========================================================

import streamlit as st

from common.session_manager import (
    set_current_screen,
    get_current_screen,
    set_screen_param,
    clear_screen_params,
    is_logged_in,
)


# ---------------------------------------------------------
# 画面ID定義
# ---------------------------------------------------------
SCREEN_LOGIN = "SCR001"
SCREEN_MENU = "SCR002"
SCREEN_PRODUCT_STOCK = "SCR003"
SCREEN_PROMOTION = "SCR004"
SCREEN_MAKER = "SCR005"
SCREEN_PRODUCT_PROMOTION_LINK = "SCR006"
SCREEN_STOCK_ADJUST = "SCR007"
SCREEN_POS = "SCR008"
SCREEN_SALES_INQUIRY = "SCR009"
SCREEN_LOGOUT = "SCR010"


# ---------------------------------------------------------
# 画面名定義
# ---------------------------------------------------------
SCREEN_NAMES = {
    SCREEN_LOGIN: "ログイン画面",
    SCREEN_MENU: "メニュー画面",
    SCREEN_PRODUCT_STOCK: "商品・在庫管理画面",
    SCREEN_PROMOTION: "割引・ポイント管理画面",
    SCREEN_MAKER: "メーカー管理画面",
    SCREEN_PRODUCT_PROMOTION_LINK: "商品割引・ポイント設定サブ画面",
    SCREEN_STOCK_ADJUST: "在庫増減登録画面",
    SCREEN_POS: "POSレジ画面",
    SCREEN_SALES_INQUIRY: "売上照会画面",
    SCREEN_LOGOUT: "ログアウト確認画面",
}


# ---------------------------------------------------------
# 指定画面へ遷移
# ---------------------------------------------------------
def navigate_to(screen_id):
    """
    指定された画面IDへ遷移する。

    引数：
        screen_id : 遷移先画面ID
    """

    if screen_id not in SCREEN_NAMES:
        raise ValueError(f"不正な画面IDです: {screen_id}")

    set_current_screen(screen_id)
    st.rerun()


# ---------------------------------------------------------
# ログイン画面へ遷移
# ---------------------------------------------------------
def navigate_to_login():
    """
    ログイン画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_LOGIN)
    st.rerun()


# ---------------------------------------------------------
# メニュー画面へ遷移
# ---------------------------------------------------------
def navigate_to_menu():
    """
    メニュー画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_MENU)
    st.rerun()


# ---------------------------------------------------------
# 商品・在庫管理画面へ遷移
# ---------------------------------------------------------
def navigate_to_product_stock():
    """
    商品・在庫管理画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_PRODUCT_STOCK)
    st.rerun()


# ---------------------------------------------------------
# 割引・ポイント管理画面へ遷移
# ---------------------------------------------------------
def navigate_to_promotion():
    """
    割引・ポイント管理画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_PROMOTION)
    st.rerun()


# ---------------------------------------------------------
# メーカー管理画面へ遷移
# ---------------------------------------------------------
def navigate_to_maker():
    """
    メーカー管理画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_MAKER)
    st.rerun()


# ---------------------------------------------------------
# 商品割引・ポイント設定サブ画面へ遷移
# ---------------------------------------------------------
def navigate_to_product_promotion_link(product_id=None, product_code=None, product_name=None):
    """
    商品割引・ポイント設定サブ画面へ遷移する。

    引数：
        product_id   : 商品ID
        product_code : 商品コード
        product_name : 商品名
    """

    clear_screen_params()

    if product_id is not None:
        set_screen_param("product_id", product_id)

    if product_code is not None:
        set_screen_param("product_code", product_code)

    if product_name is not None:
        set_screen_param("product_name", product_name)

    set_current_screen(SCREEN_PRODUCT_PROMOTION_LINK)
    st.rerun()


# ---------------------------------------------------------
# 在庫増減登録画面へ遷移
# ---------------------------------------------------------
def navigate_to_stock_adjust():
    """
    在庫増減登録画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_STOCK_ADJUST)
    st.rerun()


# ---------------------------------------------------------
# POSレジ画面へ遷移
# ---------------------------------------------------------
def navigate_to_pos():
    """
    POSレジ画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_POS)
    st.rerun()


# ---------------------------------------------------------
# 売上照会画面へ遷移
# ---------------------------------------------------------
def navigate_to_sales_inquiry():
    """
    売上照会画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_SALES_INQUIRY)
    st.rerun()


# ---------------------------------------------------------
# ログアウト確認画面へ遷移
# ---------------------------------------------------------
def navigate_to_logout():
    """
    ログアウト確認画面へ遷移する。
    """

    clear_screen_params()
    set_current_screen(SCREEN_LOGOUT)
    st.rerun()


# ---------------------------------------------------------
# セッションエラー時の遷移
# ---------------------------------------------------------
def navigate_to_login_if_not_logged_in():
    """
    未ログインの場合、ログイン画面へ戻す。

    戻り値：
        True  : ログイン済み
        False : 未ログインのためログイン画面へ戻した
    """

    if not is_logged_in():
        set_current_screen(SCREEN_LOGIN)
        st.rerun()
        return False

    return True


# ---------------------------------------------------------
# 現在画面名取得
# ---------------------------------------------------------
def get_current_screen_name():
    """
    現在画面IDに対応する画面名を取得する。
    """

    screen_id = get_current_screen()
    return SCREEN_NAMES.get(screen_id, "不明な画面")


# ---------------------------------------------------------
# 画面IDが存在するか確認
# ---------------------------------------------------------
def exists_screen(screen_id):
    """
    指定された画面IDが定義済みか確認する。
    """

    return screen_id in SCREEN_NAMES