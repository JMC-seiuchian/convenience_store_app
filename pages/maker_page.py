# =========================================================
# メーカー管理画面
# ファイル名: maker_page.py
# 役割：
#   メーカー管理画面を表示し、
#   メーカー情報の検索、登録、変更、無効化を行う
# =========================================================

import streamlit as st

# layout.pyの共通関数をインポート
from common.layout import (
    apply_common_style,
    render_header,
    render_page_title,
)
# ---------------------------------------------------------
# メーカー管理画面表示
# ---------------------------------------------------------
def render_maker_page():
    """
    SCR005 メーカー管理画面を表示する。
    """
    # 共通CSSを適用する
    apply_common_style()

    # 共通ヘッダーを表示する
    render_header(show_user=True)

    # ページタイトルを表示する
    render_page_title("メーカー管理")

    # 検索エリアと入力エリアを左右に配置する
    # st.columns()は画面を横に分割するStreamlitの関数。
    left_col, right_col = st.columns([1,2])

    # 左の列に検索条件を表示する
    with left_col:
        render_search_area()
    # 右の列にメーカー情報入力欄を表示する
    with right_col:
        render_input_area()

# ---------------------------------------------------------
# 検索条件表示
# ---------------------------------------------------------
def render_search_area():
    with st.container(border=True):

        st.subheader("検索条件")

        st.text_input("メーカーコード", key="search_maker_code")
        st.text_input("正式名称", key="search_maker_name")
        st.text_input("略称", key="search_maker_short_name")

        st.selectbox(
            "有効状態",
            ["すべて", "有効", "無効"],
            key="search_active_frag",
        )

        col1, col2 = st.columns(2)

        # =========================
        # 検索ボタン
        # =========================
        with col1:
            if st.button("検索", key="btn_search", use_container_width=True):

                # ① 入力値取得
                maker_code = st.session_state.get("search_maker_code")
                maker_name = st.session_state.get("search_maker_name")
                short_name = st.session_state.get("search_maker_short_name")
                active = st.session_state.get("search_active_frag")

                # ② 仮検索結果（ここは後でSQLに置き換える）
                dummy_data = [
                    {
                        "maker_id": 1,
                        "maker_code": "M001",
                        "maker_name": "テストメーカーA",
                        "maker_short_name": "テストA",
                        "active_flag": "有効",
                    },
                    {
                        "maker_id": 2,
                        "maker_code": "M002",
                        "maker_name": "テストメーカーB",
                        "maker_short_name": "テストB",
                        "active_flag": "無効",
                    },
                ]

                # ③ 条件フィルタ（簡易版）
                result = []
                for row in dummy_data:
                    if maker_code and maker_code not in row["maker_code"]:
                        continue
                    if maker_name and maker_name not in row["maker_name"]:
                        continue
                    if short_name and short_name not in row["maker_short_name"]:
                        continue
                    if active != "すべて" and active != row["active_flag"]:
                        continue

                    result.append(row)

                # ④ 一覧へ反映
                st.session_state["maker_list"] = result

        # =========================
        # クリアボタン
        # =========================
        with col2:
            if st.button("クリア", key="btn_clear", use_container_width=True):

                st.session_state["search_maker_code"] = ""
                st.session_state["search_maker_name"] = ""
                st.session_state["search_maker_short_name"] = ""
                st.session_state["search_active_frag"] = "すべて"

                st.session_state["maker_list"] = []

# ---------------------------------------------------------
# メーカー情報入力表示
# ---------------------------------------------------------
def render_input_area():
    """
    メーカー情報入力欄を表示する（SCR005準拠）
    """

    with st.container(border=True):
        
        # 見出しを表示する
        st.subheader("メーカー情報入力")

        # =====================================================
        # ① 基本情報（横並び）
        # =====================================================
        col1, col2 = st.columns(2)

        with col1:
            st.text_input(
                "メーカーコード",
                key="maker_code",
            )

        with col2:
            st.text_input(
                "正式名称",
                key="maker_name",
            )

        # =====================================================
        # ② 略称・郵便番号（横並び）
        # =====================================================
        col3, col4 = st.columns(2)

        with col3:
            st.text_input(
                "略称",
                key="maker_short_name",
            )

        with col4:
            st.text_input(
                "郵便番号",
                key="postal_code",
            )

        # =====================================================
        # ③ 住所（単独行）
        # =====================================================
        st.text_input(
            "住所",
            key="address",
        )

        # =====================================================
        # ④ 電話番号・有効状態（横並び）
        # =====================================================
        col5, col6 = st.columns(2)

        with col5:
            st.text_input(
                "電話番号",
                key="tel",
            )

        with col6:
            st.selectbox(
                "有効状態",
                ["有効", "無効"],
                key="active_flag",
            )

        # =====================================================
        # ⑤ 備考（単独行）
        # =====================================================
        st.text_area(
            "備考",
            key="remarks",
        )

        # =====================================================
        # ⑥ ボタン（追加・変更・無効化）
        # =====================================================
        st.markdown("<br>", unsafe_allow_html=True)

        col_btn1, col_btn2, col_btn3 = st.columns(3)

        with col_btn1:
            st.button(
                "追加",
                key="btn_add",
                use_container_width=True,
            )

        with col_btn2:
            st.button(
                "変更",
                key="btn_update",
                use_container_width=True,
            )

        with col_btn3:
            st.button(
                "無効化",
                key="btn_disable",
                use_container_width=True,
            )


#---------------------------------------------------------
# メーカー一覧表示
#---------------------------------------------------------
def render_maker_list_area():
    """
    メーカー一覧を表示する（SCR005準拠）
    検索結果表示 + 選択可能UI
    """
    # st.container()は、枠で囲まれた領域を作るStreamlitの関数。
    with st.container(border=True):

        # 見出しを表示する
        st.subheader("メーカー一覧")

        # =====================================================
        # ① データ取得
        # =====================================================
        data = st.session_state.get("maker_list", [])

        if not data:
            st.info("該当するメーカーがありません。")
            return

        # =====================================================
        # ② 一覧表示（選択可能）
        # =====================================================
        selected = st.dataframe(
            data,
            use_container_width=True,
            hide_index=True,
            on_select="rerun",
            selection_mode="single-row"
        )

        # =====================================================
        # ③ 選択行の保持
        # =====================================================
        if selected and len(selected.selection.rows) > 0:

            selected_index = selected.selection.rows[0]

            selected_row = data[selected_index]

            st.session_state["selected_maker"] = selected_row

            st.success(
                f"選択中メーカー：{selected_row.get('maker_code', '')}"
            )


# ---------------------------------------------------------
# メーカー管理画面表示
# ---------------------------------------------------------
def render_maker_page():
    """
    SCR005 メーカー管理画面を表示する。
    """
    # 共通CSSを適用する
    apply_common_style()

    # 共通ヘッダーを表示する
    render_header(show_user=True)

    # ページタイトルを表示する
    render_page_title("メーカー管理")

    # 検索エリアと入力エリアを左右に配置する
    # st.columns()は画面を横に分割するStreamlitの関数。
    left_col, right_col = st.columns([1,2])

    # 左の列に検索条件を表示する
    with left_col:
        render_search_area()

    # 右の列に入力エリアを表示する
    with right_col:
        render_input_area()
    
    # 区切り線を表示する
    st.divider()

    # 下にメーカー一覧を表示する
    render_maker_list_area()

    # 右下に戻るボタンを表示する
    st.button(
        "戻る",
        key="btn_back",
        use_container_width=True,
    )