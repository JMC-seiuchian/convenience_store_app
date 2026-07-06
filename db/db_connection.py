import sqlite3
from pathlib import Path

# =========================================================
# DB接続共通処理
# ファイル名：db_connection.py
# 役割：
#   SQLiteデータベースへの接続を共通化する
# =========================================================


# プロジェクトのルートフォルダを取得
# 例：convenience_store_app
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite DBファイルの場所
# 例：convenience_store_app/database/convenience_store.db
DB_PATH = BASE_DIR / "database" / "convenience_store.db"


def get_connection():
    """
    SQLiteデータベースへ接続する関数。

    戻り値：
        sqlite3.Connection : DB接続オブジェクト
    """

    # DBファイルが存在しない場合はエラーにする
    if not DB_PATH.exists():
        raise FileNotFoundError(f"DBファイルが見つかりません: {DB_PATH}")

    # SQLiteへ接続
    conn = sqlite3.connect(DB_PATH)

    # SELECT結果を辞書のように扱えるようにする
    # 例：row["user_name"] のように取得できる
    conn.row_factory = sqlite3.Row

    # 外部キー制約を有効化
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def close_connection(conn):
    """
    DB接続を閉じる関数。

    引数：
        conn : DB接続オブジェクト
    """

    if conn is not None:
        conn.close()