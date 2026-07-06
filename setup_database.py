from pathlib import Path  # ファイルやフォルダの場所を扱いやすくするための機能
import sqlite3  # PythonからSQLiteデータベースを操作するための標準ライブラリ


# databaseフォルダの場所をBASE_DIRに入れる
BASE_DIR = Path(__file__).resolve().parent / "database"

# DBファイルの場所を指定
DB_PATH = BASE_DIR / "convenience_store.db"

# テーブル作成用SQLファイルの場所を指定
CREATE_TABLE_SQL_PATH = BASE_DIR / "create_table.sql"

# INSERT用SQLファイルの場所を指定
INSERT_SQL_PATH = BASE_DIR / "insert_master_data.sql"


def init_database():
    """
    database/create_table.sql を読み込んでテーブルを作成し、
    database/insert_master_data.sql を読み込んで初期データを登録する関数
    """

    # DB接続用の変数
    # finallyでcloseするため、先にNoneを入れておく
    conn = None

    try:
        # databaseフォルダが存在しない場合は作成する
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)

        # テーブル作成用SQLファイルの存在チェック
        if not CREATE_TABLE_SQL_PATH.exists():
            raise FileNotFoundError(
                f"テーブル作成用SQLファイルが見つかりません: {CREATE_TABLE_SQL_PATH}"
            )

        # INSERT用SQLファイルの存在チェック
        if not INSERT_SQL_PATH.exists():
            raise FileNotFoundError(
                f"INSERT用SQLファイルが見つかりません: {INSERT_SQL_PATH}"
            )

        # テーブル作成用SQLファイルを文字列として読み込む
        create_sql_text = CREATE_TABLE_SQL_PATH.read_text(encoding="utf-8")

        # INSERT用SQLファイルを文字列として読み込む
        insert_sql_text = INSERT_SQL_PATH.read_text(encoding="utf-8")

        # SQLiteに接続する
        # DBファイルが存在しない場合、このタイミングで作成される
        conn = sqlite3.connect(DB_PATH)

        # 外部キー制約を有効にする
        conn.execute("PRAGMA foreign_keys = ON")

        # CREATEとINSERTを1つのトランザクションとして実行する
        # 途中でエラーが起きた場合、rollbackできるようにする
        sql_text = f"""
        BEGIN TRANSACTION;

        {create_sql_text}

        {insert_sql_text}

        COMMIT;
        """

        # SQLをまとめて実行する
        conn.executescript(sql_text)

        print("DB初期化が完了しました。")
        print(f"DBファイル: {DB_PATH}")
        print("登録件数を確認します。")

        table_names = [
            "roles",
            "users",
            "makers",
            "tax_rates",
            "point_companies",
            "products",
            "product_promotions",
            "product_promotion_links",
        ]

        # 今見ているテーブルの件数を数えて、countに入れる
        for table_name in table_names:
            count = conn.execute(
                f"SELECT COUNT(*) FROM {table_name}"
            ).fetchone()[0]

            print(f"{table_name}: {count}件")

    except Exception as e:
        # エラー発生時にrollbackする
        if conn is not None:
            conn.rollback()

        print("DB初期化中にエラーが発生しました。")
        print(e)

        # エラー内容を表示したあと、正常終了にせずエラーとして終了させる
        raise

    finally:
        # DB接続が開かれている場合は必ず閉じる
        if conn is not None:
            conn.close()
            print("DB接続を閉じました。")


# このファイルが直接実行された場合だけ、次の処理を実行する
if __name__ == "__main__":
    init_database()