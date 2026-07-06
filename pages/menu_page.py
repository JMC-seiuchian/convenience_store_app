# =========================================================
# メニュー画面
# ファイル名：menu_page.py
# 役割：
#   ログイン後のメニュー画面を表示する
#   権限に応じて表示するメニューボタンを制御する
#
# 補足：
#   メニューへ戻った時に空表示にならないよう、
#   st.empty()でメニュー全体を消す方式は使用しない。
# =========================================================

import streamlit as st

from common.layout import (
    apply_common_style,
    render_header,
    render_page_title,
)
from common.navigation import (
    SCREEN_PRODUCT_STOCK,
    SCREEN_PROMOTION,
    SCREEN_MAKER,
    SCREEN_STOCK_ADJUST,
    SCREEN_POS,
    SCREEN_SALES_INQUIRY,
    SCREEN_LOGOUT,
)


# ---------------------------------------------------------
# 権限定義
# ---------------------------------------------------------
ROLE_MANAGER = 1   # 店長
ROLE_LEADER = 2    # リーダー
ROLE_STAFF = 3     # 店員


# ---------------------------------------------------------
# 権限判定
# ---------------------------------------------------------
def get_login_role_id():
    """
    セッションからログインユーザーの権限IDを取得する。
    取得できない場合は None を返す。
    """

    role_id = st.session_state.get("role_id")

    if role_id is None or role_id == "":
        return None

    try:
        return int(role_id)
    except Exception:
        return None


def can_use_product_management():
    """
    商品管理系メニューを利用できるか判定する。

    店長、リーダー：利用可
    店員：利用不可
    """

    return get_login_role_id() in [ROLE_MANAGER, ROLE_LEADER]


def can_use_sales_management():
    """
    販売管理系メニューを利用できるか判定する。

    店長、リーダー、店員：利用可
    """

    return get_login_role_id() in [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF]


# ---------------------------------------------------------
# 画面遷移
# ---------------------------------------------------------
def move_to_screen(screen_id, menu_area=None):
    """
    メニューから各画面へ遷移する。

    st.empty() でメニュー領域を消す方式は、メニューへ戻った際に
    メニューが表示されない原因になるため使用しない。
    画面IDを更新して通常の再描画で遷移する。
    """

    st.session_state["current_screen"] = screen_id

    # 以前の版で使用していた遷移中フラグが残っている場合に備えて削除する。
    if "_menu_transitioning" in st.session_state:
        del st.session_state["_menu_transitioning"]

    st.rerun()


# ---------------------------------------------------------
# メニュー枠タイトル表示
# ---------------------------------------------------------
def render_menu_group_title(title):
    """
    メニュー枠内のタイトルを表示する。
    """

    st.markdown(
        f"""
        <div class="menu-card-title">{title}</div>
        <div class="menu-card-line"></div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# 商品管理メニュー表示
# ---------------------------------------------------------
def render_product_management_menu(menu_area):
    """
    商品管理系メニューを表示する。
    店長・リーダーのみ表示する。
    """

    with st.container(border=True):
        render_menu_group_title("商品管理")

        if st.button("商品・在庫管理", key="btn_product_stock", use_container_width=True):
            move_to_screen(SCREEN_PRODUCT_STOCK, menu_area)

        if st.button("割引・ポイント管理", key="btn_promotion", use_container_width=True):
            move_to_screen(SCREEN_PROMOTION, menu_area)

        if st.button("メーカー管理", key="btn_maker", use_container_width=True):
            move_to_screen(SCREEN_MAKER, menu_area)

        if st.button("在庫増減登録", key="btn_stock_adjust", use_container_width=True):
            move_to_screen(SCREEN_STOCK_ADJUST, menu_area)

        st.markdown("<div style='height: 22px;'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# 販売管理メニュー表示
# ---------------------------------------------------------
def render_sales_management_menu(menu_area, bottom_space=184):
    """
    販売管理系メニューを表示する。
    全権限で表示する。
    """

    with st.container(border=True):
        render_menu_group_title("販売管理")

        if st.button("POSレジ", key="btn_pos", use_container_width=True):
            move_to_screen(SCREEN_POS, menu_area)

        if st.button("売上照会", key="btn_sales_inquiry", use_container_width=True):
            # 売上照会は、メニューから開いた時点では一覧を表示しない。
            st.session_state["sales_inquiry_initialized"] = False
            st.session_state["sales_has_searched"] = False
            st.session_state["sales_detail_rows"] = []
            move_to_screen(SCREEN_SALES_INQUIRY, menu_area)

        st.markdown(f"<div style='height: {bottom_space}px;'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# メニュー画面表示
# ---------------------------------------------------------
def render_menu_page():
    """
    SCR002 メニュー画面を表示する。
    権限に応じて、利用可能なメニューのみ表示する。
    """

    apply_common_style()

    # 以前の版で使用していた遷移中フラグが残っている場合は削除する。
    # ここで return すると、メニューへ戻った時に画面が空になるため return しない。
    if "_menu_transitioning" in st.session_state:
        del st.session_state["_menu_transitioning"]

    menu_area = None

    render_header(show_user=True)
    render_page_title("メニュー")

    show_product_menu = can_use_product_management()
    show_sales_menu = can_use_sales_management()

    # 店長・リーダー：商品管理と販売管理を左右2列で表示する。
    if show_product_menu:
        left_margin, product_col, center_margin, sales_col, right_margin = st.columns(
            [0.05, 0.43, 0.04, 0.43, 0.05]
        )

        with product_col:
            render_product_management_menu(menu_area)

        with sales_col:
            render_sales_management_menu(menu_area, bottom_space=184)

    # 店員：販売管理のみ中央に表示する。
    elif show_sales_menu:
        left_margin, sales_col, right_margin = st.columns([0.28, 0.44, 0.28])

        with sales_col:
            render_sales_management_menu(menu_area, bottom_space=22)

    # 権限が取得できない場合。
    else:
        st.error("利用可能なメニューがありません。ログイン情報を確認してください。")

    # ログアウトボタン
    spacer1, logout_col, spacer2 = st.columns([0.78, 0.17, 0.05])

    with logout_col:
        st.markdown("<div style='height: 22px;'></div>", unsafe_allow_html=True)
        if st.button("ログアウト", key="btn_logout", use_container_width=True):
            move_to_screen(SCREEN_LOGOUT, menu_area)
