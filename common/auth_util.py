# =========================================================
# 権限制御共通処理
# ファイル名：auth_util.py
# 役割：
#   ログインユーザーの権限IDをもとに、
#   画面表示可否、メニュー表示可否、ボタン操作可否を判定する
# =========================================================

from common.session_manager import get_role_id


# ---------------------------------------------------------
# 権限ID定義
# ---------------------------------------------------------
ROLE_MANAGER = 1   # 店長
ROLE_LEADER = 2    # リーダー
ROLE_STAFF = 3     # 店員


# ---------------------------------------------------------
# 権限名定義
# ---------------------------------------------------------
ROLE_NAMES = {
    ROLE_MANAGER: "店長",
    ROLE_LEADER: "リーダー",
    ROLE_STAFF: "店員",
}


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
# 画面利用権限定義
# ---------------------------------------------------------
SCREEN_PERMISSIONS = {
    # ログイン画面は未ログインでも表示するため、権限制御対象外に近い扱い
    SCREEN_LOGIN: [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],

    # メニュー、POS、売上照会、ログアウトは全権限で利用可能
    SCREEN_MENU: [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    SCREEN_POS: [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    SCREEN_SALES_INQUIRY: [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    SCREEN_LOGOUT: [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],

    # 管理系画面は店長、リーダーのみ利用可能
    SCREEN_PRODUCT_STOCK: [ROLE_MANAGER, ROLE_LEADER],
    SCREEN_PROMOTION: [ROLE_MANAGER, ROLE_LEADER],
    SCREEN_MAKER: [ROLE_MANAGER, ROLE_LEADER],
    SCREEN_PRODUCT_PROMOTION_LINK: [ROLE_MANAGER, ROLE_LEADER],
    SCREEN_STOCK_ADJUST: [ROLE_MANAGER, ROLE_LEADER],
}


# ---------------------------------------------------------
# メニュー表示権限定義
# ---------------------------------------------------------
MENU_ITEMS = [
    {
        "screen_id": SCREEN_PRODUCT_STOCK,
        "menu_name": "商品・在庫管理",
        "roles": [ROLE_MANAGER, ROLE_LEADER],
    },
    {
        "screen_id": SCREEN_PROMOTION,
        "menu_name": "割引・ポイント管理",
        "roles": [ROLE_MANAGER, ROLE_LEADER],
    },
    {
        "screen_id": SCREEN_MAKER,
        "menu_name": "メーカー管理",
        "roles": [ROLE_MANAGER, ROLE_LEADER],
    },
    {
        "screen_id": SCREEN_STOCK_ADJUST,
        "menu_name": "在庫増減登録",
        "roles": [ROLE_MANAGER, ROLE_LEADER],
    },
    {
        "screen_id": SCREEN_POS,
        "menu_name": "POSレジ",
        "roles": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    },
    {
        "screen_id": SCREEN_SALES_INQUIRY,
        "menu_name": "売上照会",
        "roles": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    },
    {
        "screen_id": SCREEN_LOGOUT,
        "menu_name": "ログアウト",
        "roles": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    },
]


# ---------------------------------------------------------
# 操作権限定義
# ---------------------------------------------------------
OPERATION_PERMISSIONS = {
    # 商品・在庫管理
    "PRODUCT_SEARCH": [ROLE_MANAGER, ROLE_LEADER],
    "PRODUCT_ADD": [ROLE_MANAGER, ROLE_LEADER],
    "PRODUCT_UPDATE": [ROLE_MANAGER, ROLE_LEADER],
    "PRODUCT_STOP": [ROLE_MANAGER, ROLE_LEADER],

    # 割引・ポイント管理
    "PROMOTION_SEARCH": [ROLE_MANAGER, ROLE_LEADER],
    "PROMOTION_ADD": [ROLE_MANAGER, ROLE_LEADER],
    "PROMOTION_UPDATE": [ROLE_MANAGER, ROLE_LEADER],
    "PROMOTION_DISABLE": [ROLE_MANAGER, ROLE_LEADER],

    # メーカー管理
    "MAKER_SEARCH": [ROLE_MANAGER, ROLE_LEADER],
    "MAKER_ADD": [ROLE_MANAGER, ROLE_LEADER],
    "MAKER_UPDATE": [ROLE_MANAGER, ROLE_LEADER],
    "MAKER_DISABLE": [ROLE_MANAGER, ROLE_LEADER],

    # 商品販促設定
    "PRODUCT_PROMOTION_LINK_ADD": [ROLE_MANAGER, ROLE_LEADER],
    "PRODUCT_PROMOTION_LINK_DELETE": [ROLE_MANAGER, ROLE_LEADER],

    # 在庫増減登録
    "STOCK_ADJUST": [ROLE_MANAGER, ROLE_LEADER],

    # POSレジ
    "POS_ADD_DETAIL": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    "POS_DELETE_DETAIL": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    "POS_CONFIRM_SALE": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],

    # 売上照会
    "SALES_SEARCH": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
    "SALES_DETAIL": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],

    # ログアウト
    "LOGOUT": [ROLE_MANAGER, ROLE_LEADER, ROLE_STAFF],
}


# ---------------------------------------------------------
# 権限IDを整数に変換
# ---------------------------------------------------------
def to_role_id(role_id):
    """
    権限IDを整数に変換する。
    変換できない場合は None を返す。
    """

    if role_id is None:
        return None

    try:
        return int(role_id)

    except ValueError:
        return None


# ---------------------------------------------------------
# ログインユーザーの権限ID取得
# ---------------------------------------------------------
def get_login_role_id():
    """
    セッションからログインユーザーの権限IDを取得する。
    """

    return to_role_id(get_role_id())


# ---------------------------------------------------------
# 権限名取得
# ---------------------------------------------------------
def get_role_name_by_id(role_id):
    """
    権限IDから権限名を取得する。
    """

    role_id = to_role_id(role_id)
    return ROLE_NAMES.get(role_id, "不明")


# ---------------------------------------------------------
# 店長判定
# ---------------------------------------------------------
def is_manager(role_id=None):
    """
    店長かどうかを判定する。
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)
    return role_id == ROLE_MANAGER


# ---------------------------------------------------------
# リーダー判定
# ---------------------------------------------------------
def is_leader(role_id=None):
    """
    リーダーかどうかを判定する。
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)
    return role_id == ROLE_LEADER


# ---------------------------------------------------------
# 店員判定
# ---------------------------------------------------------
def is_staff(role_id=None):
    """
    店員かどうかを判定する。
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)
    return role_id == ROLE_STAFF


# ---------------------------------------------------------
# 管理者系権限判定
# ---------------------------------------------------------
def is_management_role(role_id=None):
    """
    管理系画面を利用できる権限か判定する。
    店長、リーダーを管理系権限とする。
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)
    return role_id in [ROLE_MANAGER, ROLE_LEADER]


# ---------------------------------------------------------
# 画面利用可否判定
# ---------------------------------------------------------
def can_use_screen(screen_id, role_id=None):
    """
    指定画面を利用できるか判定する。

    引数：
        screen_id : 画面ID
        role_id   : 権限ID
                    省略時はログインユーザーの権限IDを使用する

    戻り値：
        True  : 利用可能
        False : 利用不可
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)

    allowed_roles = SCREEN_PERMISSIONS.get(screen_id)

    if allowed_roles is None:
        return False

    return role_id in allowed_roles


# ---------------------------------------------------------
# メニュー表示可否判定
# ---------------------------------------------------------
def can_show_menu(screen_id, role_id=None):
    """
    指定画面のメニューを表示できるか判定する。
    """

    return can_use_screen(screen_id, role_id)


# ---------------------------------------------------------
# 利用可能メニュー一覧取得
# ---------------------------------------------------------
def get_available_menu_items(role_id=None):
    """
    権限IDに応じて、表示可能なメニュー一覧を取得する。

    戻り値：
        メニュー情報のリスト
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)

    available_items = []

    for item in MENU_ITEMS:
        if role_id in item["roles"]:
            available_items.append(item)

    return available_items


# ---------------------------------------------------------
# 操作利用可否判定
# ---------------------------------------------------------
def can_use_operation(operation_id, role_id=None):
    """
    指定操作を利用できるか判定する。

    引数：
        operation_id : 操作ID
        role_id      : 権限ID

    戻り値：
        True  : 利用可能
        False : 利用不可
    """

    if role_id is None:
        role_id = get_login_role_id()

    role_id = to_role_id(role_id)

    allowed_roles = OPERATION_PERMISSIONS.get(operation_id)

    if allowed_roles is None:
        return False

    return role_id in allowed_roles


# ---------------------------------------------------------
# 権限不足判定
# ---------------------------------------------------------
def is_permission_denied(screen_id, role_id=None):
    """
    権限不足かどうかを判定する。
    """

    return not can_use_screen(screen_id, role_id)