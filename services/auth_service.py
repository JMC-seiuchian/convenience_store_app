# =========================================================
# 認証サービス
# ファイル名：auth_service.py
# 役割：
#   ログインID、パスワードをもとにユーザー認証を行う
# =========================================================

from db.db_executor import fetch_one
from common.logger import log_info, log_warning, log_exception


# ---------------------------------------------------------
# ログインユーザー取得
# ---------------------------------------------------------
def get_login_user(login_id):
    """
    ログインIDをもとに、ユーザー情報と権限情報を取得する。

    引数：
        login_id : ログインID

    戻り値：
        ユーザー情報
        見つからない場合は None
    """

    sql = """
        SELECT
            u.user_id,
            u.login_id,
            u.password,
            u.user_name,
            u.role_id,
            r.role_name,
            u.active_flag
        FROM users u
        LEFT JOIN roles r
            ON u.role_id = r.role_id
        WHERE u.login_id = ?
    """

    return fetch_one(sql, (login_id,))


# ---------------------------------------------------------
# パスワード照合
# ---------------------------------------------------------
def check_password(input_password, db_password):
    """
    入力パスワードとDB上のパスワードを照合する。

    初版では、学習用として単純比較とする。
    実運用ではハッシュ化を検討する。

    引数：
        input_password : 入力されたパスワード
        db_password    : DB上のパスワード

    戻り値：
        True  : 一致
        False : 不一致
    """

    return input_password == db_password


# ---------------------------------------------------------
# 有効ユーザーチェック
# ---------------------------------------------------------
def is_active_user(active_flag):
    """
    ユーザーが有効状態か確認する。

    引数：
        active_flag : 有効フラグ

    戻り値：
        True  : 有効
        False : 無効
    """

    return active_flag == 1


# ---------------------------------------------------------
# セッション保存用ユーザー情報作成
# ---------------------------------------------------------
def create_session_user_info(user_row):
    """
    認証成功時にセッションへ保存するユーザー情報を作成する。

    引数：
        user_row : DBから取得したユーザー情報

    戻り値：
        dict形式のユーザー情報
    """

    return {
        "user_id": user_row["user_id"],
        "login_id": user_row["login_id"],
        "user_name": user_row["user_name"],
        "role_id": user_row["role_id"],
        "role_name": user_row["role_name"],
    }


# ---------------------------------------------------------
# 認証処理
# ---------------------------------------------------------
def authenticate(login_id, password):
    """
    ログイン認証を行う。

    引数：
        login_id : ログインID
        password : パスワード

    戻り値：
        dict形式の認証結果

        success=True の場合：
            {
                "success": True,
                "user": ユーザー情報,
                "message_id": None,
                "message": ""
            }

        success=False の場合：
            {
                "success": False,
                "user": None,
                "message_id": メッセージID,
                "message": 補足メッセージ
            }
    """

    try:
        # 未入力の場合
        # 画面側でも入力チェックするが、サービス単体利用も考慮する
        if login_id is None or str(login_id).strip() == "":
            log_warning("[PG-SVC001] ログイン失敗 login_id未指定")
            return {
                "success": False,
                "user": None,
                "message_id": "SCR001-M001",
                "message": "ログインIDまたはパスワードが正しくありません。",
            }

        if password is None or str(password).strip() == "":
            log_warning(f"[PG-SVC001] ログイン失敗 login_id={login_id} password未指定")
            return {
                "success": False,
                "user": None,
                "message_id": "SCR001-M001",
                "message": "ログインIDまたはパスワードが正しくありません。",
            }

        login_id = str(login_id).strip()

        # ユーザー情報取得
        user = get_login_user(login_id)

        # ユーザー不存在
        if user is None:
            log_warning(f"[PG-SVC001] ログイン失敗 login_id={login_id} reason=ユーザー不存在")
            return {
                "success": False,
                "user": None,
                "message_id": "SCR001-M001",
                "message": "ログインIDまたはパスワードが正しくありません。",
            }

        # パスワード不一致
        if not check_password(password, user["password"]):
            log_warning(f"[PG-SVC001] ログイン失敗 login_id={login_id} reason=パスワード不一致")
            return {
                "success": False,
                "user": None,
                "message_id": "SCR001-M001",
                "message": "ログインIDまたはパスワードが正しくありません。",
            }

        # ユーザー無効
        if not is_active_user(user["active_flag"]):
            log_warning(f"[PG-SVC001] ログイン失敗 login_id={login_id} reason=ユーザー無効")
            return {
                "success": False,
                "user": None,
                "message_id": "SCR001-M002",
                "message": "このユーザーは使用できません。管理者に確認してください。",
            }

        # 権限情報なし
        if user["role_id"] is None or user["role_name"] is None:
            log_warning(f"[PG-SVC001] ログイン失敗 login_id={login_id} reason=権限情報なし")
            return {
                "success": False,
                "user": None,
                "message_id": "SCR001-M003",
                "message": "ユーザー権限が確認できません。管理者に確認してください。",
            }

        # セッション保存用ユーザー情報作成
        session_user = create_session_user_info(user)

        log_info(
            f"[PG-SVC001] ログイン成功 "
            f"login_id={login_id} "
            f"user_id={session_user['user_id']} "
            f"role_id={session_user['role_id']}"
        )

        return {
            "success": True,
            "user": session_user,
            "message_id": None,
            "message": "",
        }

    except Exception as e:
        log_exception("[PG-SVC001] 認証処理でエラーが発生しました。", e)

        return {
            "success": False,
            "user": None,
            "message_id": "MSG-E013",
            "message": "データベース処理でエラーが発生しました。",
        }