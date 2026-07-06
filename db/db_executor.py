# =========================================================
# SQL実行共通処理
# ファイル名：db_executor.py
# 役割：
#   SELECT / INSERT / UPDATE / DELETE の実行を共通化する
# =========================================================

from db.db_connection import get_connection, close_connection


def fetch_one(sql, params=None):
    """
    SELECT文を実行し、1件だけ取得する関数。

    引数：
        sql    : 実行するSELECT文
        params : SQLに渡す条件値

    戻り値：
        1件分のデータ
        データがない場合は None
    """

    conn = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        if params is None:
            params = ()

        cur.execute(sql, params)
        row = cur.fetchone()

        return row

    finally:
        close_connection(conn)


def fetch_all(sql, params=None):
    """
    SELECT文を実行し、複数件取得する関数。

    引数：
        sql    : 実行するSELECT文
        params : SQLに渡す条件値

    戻り値：
        複数件のデータ
    """

    conn = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        if params is None:
            params = ()

        cur.execute(sql, params)
        rows = cur.fetchall()

        return rows

    finally:
        close_connection(conn)


def execute(sql, params=None):
    """
    INSERT / UPDATE / DELETE を実行する関数。

    引数：
        sql    : 実行するSQL文
        params : SQLに渡す値

    戻り値：
        更新件数
    """

    conn = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        if params is None:
            params = ()

        cur.execute(sql, params)

        # 更新を確定する
        conn.commit()

        # INSERT / UPDATE / DELETE の件数を返す
        return cur.rowcount

    except Exception:
        # エラーが起きたら取り消す
        if conn is not None:
            conn.rollback()
        raise

    finally:
        close_connection(conn)


def execute_many(sql, params_list):
    """
    INSERT / UPDATE / DELETE を複数件まとめて実行する関数。

    引数：
        sql         : 実行するSQL文
        params_list : SQLに渡す値のリスト

    戻り値：
        更新件数
    """

    conn = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.executemany(sql, params_list)

        # 更新を確定する
        conn.commit()

        return cur.rowcount

    except Exception:
        # エラーが起きたら取り消す
        if conn is not None:
            conn.rollback()
        raise

    finally:
        close_connection(conn)