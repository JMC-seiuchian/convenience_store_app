# =========================================================
# ログ出力共通処理
# ファイル名：logger.py
# 役割：
#   情報ログ、警告ログ、エラーログ、例外ログ、操作ログを
#   日付別ログファイルへ共通形式で出力する
# =========================================================

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime
import traceback


# ---------------------------------------------------------
# ログ出力先設定
# ---------------------------------------------------------

# プロジェクトのルートフォルダを取得
# 例：convenience_store_app
BASE_DIR = Path(__file__).resolve().parent.parent

# logsフォルダ
LOG_DIR = BASE_DIR / "logs"

# ロガー名
LOGGER_NAME = "convenience_store_app"


# ---------------------------------------------------------
# 今日のログファイルパス取得
# ---------------------------------------------------------
def get_log_file_path():
    """
    今日の日付付きログファイルパスを取得する。

    例：
        logs/app_20260615.log
    """

    today = datetime.now().strftime("%Y%m%d")
    return LOG_DIR / f"app_{today}.log"


# ---------------------------------------------------------
# ログ初期化
# ---------------------------------------------------------
def init_logger():
    """
    ログ出力設定を初期化する。
    logsフォルダが存在しない場合は自動作成する。
    """

    LOG_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(logging.INFO)

    log_file = get_log_file_path()

    # すでに同じ日付のログファイル用ハンドラーがある場合は二重設定しない
    for handler in logger.handlers:
        if isinstance(handler, RotatingFileHandler):
            if Path(handler.baseFilename) == log_file:
                return logger

    # 日付が変わった場合などに備えて、既存ハンドラーを外す
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    # ログフォーマット
    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # ファイル出力設定
    # 1ファイル最大1MB、同一日の古いログを3世代まで保持
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


# ---------------------------------------------------------
# ロガー取得
# ---------------------------------------------------------
def get_logger():
    """
    共通ロガーを取得する。
    """

    return init_logger()


# ---------------------------------------------------------
# 情報ログ出力
# ---------------------------------------------------------
def log_info(message):
    """
    情報ログを出力する。
    通常の処理開始、処理終了などで使用する。
    """

    logger = get_logger()
    logger.info(message)


# ---------------------------------------------------------
# 警告ログ出力
# ---------------------------------------------------------
def log_warning(message):
    """
    警告ログを出力する。
    注意が必要だが処理継続可能な場合に使用する。
    """

    logger = get_logger()
    logger.warning(message)


# ---------------------------------------------------------
# エラーログ出力
# ---------------------------------------------------------
def log_error(message):
    """
    エラーログを出力する。
    DBエラー、業務エラー、システムエラーなどで使用する。
    """

    logger = get_logger()
    logger.error(message)


# ---------------------------------------------------------
# 例外ログ出力
# ---------------------------------------------------------
def log_exception(message, exception):
    """
    例外情報付きのエラーログを出力する。

    引数：
        message   : エラー概要
        exception : 発生した例外
    """

    logger = get_logger()

    logger.error(message)
    logger.error(f"例外内容: {exception}")
    logger.error(traceback.format_exc())


# ---------------------------------------------------------
# 操作ログ出力
# ---------------------------------------------------------
def log_operation(user_id, operation_name, detail=""):
    """
    操作ログを出力する。

    引数：
        user_id        : 操作ユーザーID
        operation_name : 操作名
        detail         : 詳細内容
    """

    message = f"操作ログ user_id={user_id}, operation={operation_name}"

    if detail != "":
        message += f", detail={detail}"

    log_info(message)


# ---------------------------------------------------------
# ログインログ出力
# ---------------------------------------------------------
def log_login(login_id, success=True):
    """
    ログインログを出力する。

    引数：
        login_id : ログインID
        success  : True=成功、False=失敗
    """

    if success:
        log_info(f"ログイン成功 login_id={login_id}")
    else:
        log_warning(f"ログイン失敗 login_id={login_id}")


# ---------------------------------------------------------
# ログアウトログ出力
# ---------------------------------------------------------
def log_logout(login_id):
    """
    ログアウトログを出力する。
    """

    log_info(f"ログアウト login_id={login_id}")


# ---------------------------------------------------------
# DBエラーログ出力
# ---------------------------------------------------------
def log_db_error(sql, params, exception):
    """
    DBエラーログを出力する。

    引数：
        sql       : 実行SQL
        params    : SQLパラメータ
        exception : 発生した例外
    """

    logger = get_logger()

    logger.error("DBエラーが発生しました。")
    logger.error(f"SQL: {sql}")
    logger.error(f"PARAMS: {params}")
    logger.error(f"例外内容: {exception}")
    logger.error(traceback.format_exc())