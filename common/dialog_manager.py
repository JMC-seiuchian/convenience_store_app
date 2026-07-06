# =========================================================
# ダイアログ共通処理
# ファイル名：dialog_manager.py
# 役割：
#   Streamlitのst.dialogを使って、
#   エラー、完了、警告、確認メッセージをポップアップ表示する
# =========================================================

import streamlit as st

from common.message_manager import get_message


# ---------------------------------------------------------
# エラーダイアログ
# ---------------------------------------------------------
@st.dialog("エラー")
def error_dialog(message):
    st.error(message)

    if st.button("OK"):
        st.rerun()


def show_error_dialog(message_id, *params):
    """
    エラーダイアログを表示する。
    """

    message = get_message(message_id, *params)
    error_dialog(message)


# ---------------------------------------------------------
# 完了ダイアログ
# ---------------------------------------------------------
@st.dialog("完了")
def success_dialog(message):
    st.success(message)

    if st.button("OK"):
        st.rerun()


def show_success_dialog(message_id, *params):
    """
    完了ダイアログを表示する。
    """

    message = get_message(message_id, *params)
    success_dialog(message)


# ---------------------------------------------------------
# 警告ダイアログ
# ---------------------------------------------------------
@st.dialog("警告")
def warning_dialog(message):
    st.warning(message)

    if st.button("OK"):
        st.rerun()


def show_warning_dialog(message_id, *params):
    """
    警告ダイアログを表示する。
    """

    message = get_message(message_id, *params)
    warning_dialog(message)


# ---------------------------------------------------------
# 情報ダイアログ
# ---------------------------------------------------------
@st.dialog("情報")
def info_dialog(message):
    st.info(message)

    if st.button("OK"):
        st.rerun()


def show_info_dialog(message_id, *params):
    """
    情報ダイアログを表示する。
    """

    message = get_message(message_id, *params)
    info_dialog(message)


# ---------------------------------------------------------
# 確認ダイアログ
# ---------------------------------------------------------
@st.dialog("確認")
def confirm_dialog(message, yes_callback=None, no_callback=None):
    st.warning(message)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("はい"):
            if yes_callback is not None:
                yes_callback()
            st.rerun()

    with col2:
        if st.button("いいえ"):
            if no_callback is not None:
                no_callback()
            st.rerun()


def show_confirm_dialog(message_id, yes_callback=None, no_callback=None, *params):
    """
    確認ダイアログを表示する。

    引数：
        message_id    : メッセージID
        yes_callback  : はい押下時に実行する処理
        no_callback   : いいえ押下時に実行する処理
        params        : メッセージ置換用パラメータ
    """

    message = get_message(message_id, *params)
    confirm_dialog(message, yes_callback, no_callback)


# ---------------------------------------------------------
# 複数エラーダイアログ
# ---------------------------------------------------------
@st.dialog("入力エラー")
def validation_errors_dialog(messages):
    st.error("入力内容を確認してください。")

    for message in messages:
        st.write("- " + message)

    if st.button("OK"):
        st.rerun()


def show_validation_errors_dialog(errors):
    """
    入力チェックエラーをポップアップ表示する。

    引数：
        errors : validator.pyで作成したエラー情報リスト
    """

    if errors is None or len(errors) == 0:
        return

    messages = []

    for error in errors:
        message_id = error["message_id"]
        params = error["params"]
        messages.append(get_message(message_id, *params))

    validation_errors_dialog(messages)