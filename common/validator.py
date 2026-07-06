# =========================================================
# 入力チェック共通処理
# ファイル名：validator.py
# 役割：
#   必須入力、桁数、数値、整数、日付、範囲などの
#   入力チェックを共通化する
# =========================================================

from datetime import datetime


# ---------------------------------------------------------
# チェック結果作成
# ---------------------------------------------------------
def make_error(message_id, *params):
    """
    チェックエラー情報を作成する。

    引数：
        message_id : メッセージID
        params     : メッセージ置換用パラメータ

    戻り値：
        dict形式のエラー情報
    """

    return {
        "message_id": message_id,
        "params": params,
    }


# ---------------------------------------------------------
# 必須入力チェック
# ---------------------------------------------------------
def check_required(value, item_name):
    """
    必須入力チェックを行う。

    引数：
        value     : チェック対象値
        item_name : 項目名

    戻り値：
        エラーなし：None
        エラーあり：エラー情報
    """

    if value is None:
        return make_error("MSG-E001", item_name)

    if isinstance(value, str) and value.strip() == "":
        return make_error("MSG-E001", item_name)

    return None


# ---------------------------------------------------------
# 必須選択チェック
# ---------------------------------------------------------
def check_required_select(value, item_name):
    """
    必須選択チェックを行う。
    セレクトボックスなどで未選択の場合に使用する。
    """

    if value is None:
        return make_error("MSG-E002", item_name)

    if isinstance(value, str) and value.strip() == "":
        return make_error("MSG-E002", item_name)

    return None


# ---------------------------------------------------------
# 最大文字数チェック
# ---------------------------------------------------------
def check_max_length(value, item_name, max_length):
    """
    最大文字数チェックを行う。
    """

    if value is None:
        return None

    if len(str(value)) > max_length:
        return make_error("MSG-E003", item_name, max_length)

    return None


# ---------------------------------------------------------
# 数値チェック
# ---------------------------------------------------------
def check_numeric(value, item_name):
    """
    数値チェックを行う。
    整数・小数どちらも許可する。
    """

    if value is None or str(value).strip() == "":
        return None

    try:
        float(value)
        return None
    except ValueError:
        return make_error("MSG-E004", item_name)


# ---------------------------------------------------------
# 整数チェック
# ---------------------------------------------------------
def check_integer(value, item_name):
    """
    整数チェックを行う。
    """

    if value is None or str(value).strip() == "":
        return None

    try:
        int(value)
        return None
    except ValueError:
        return make_error("MSG-E005", item_name)


# ---------------------------------------------------------
# 日付形式チェック
# ---------------------------------------------------------
def check_date(value, item_name):
    """
    日付形式チェックを行う。
    形式：YYYY-MM-DD
    """

    if value is None or str(value).strip() == "":
        return None

    try:
        datetime.strptime(str(value), "%Y-%m-%d")
        return None
    except ValueError:
        return make_error("MSG-E006", item_name)


# ---------------------------------------------------------
# 日付From-Toチェック
# ---------------------------------------------------------
def check_date_range(from_value, to_value, item_name):
    """
    日付のFrom-Toチェックを行う。
    From > To の場合にエラーとする。
    """

    if from_value is None or str(from_value).strip() == "":
        return None

    if to_value is None or str(to_value).strip() == "":
        return None

    try:
        from_date = datetime.strptime(str(from_value), "%Y-%m-%d")
        to_date = datetime.strptime(str(to_value), "%Y-%m-%d")
    except ValueError:
        return None

    if from_date > to_date:
        return make_error("MSG-E009", item_name)

    return None


# ---------------------------------------------------------
# 最小値チェック
# ---------------------------------------------------------
def check_min_value(value, item_name, min_value):
    """
    最小値チェックを行う。
    """

    if value is None or str(value).strip() == "":
        return None

    try:
        numeric_value = float(value)
    except ValueError:
        return None

    if numeric_value < min_value:
        return make_error("MSG-E007", item_name, min_value)

    return None


# ---------------------------------------------------------
# 最大値チェック
# ---------------------------------------------------------
def check_max_value(value, item_name, max_value):
    """
    最大値チェックを行う。
    """

    if value is None or str(value).strip() == "":
        return None

    try:
        numeric_value = float(value)
    except ValueError:
        return None

    if numeric_value > max_value:
        return make_error("MSG-E008", item_name, max_value)

    return None


# ---------------------------------------------------------
# エラー追加
# ---------------------------------------------------------
def add_error(errors, error):
    """
    エラーがある場合だけ、エラーリストに追加する。
    """

    if error is not None:
        errors.append(error)


# ---------------------------------------------------------
# エラー有無判定
# ---------------------------------------------------------
def has_error(errors):
    """
    エラーが存在するか判定する。
    """

    return len(errors) > 0