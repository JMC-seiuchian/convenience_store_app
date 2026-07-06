
--====================
--権限マスタテーブル
--====================
CREATE TABLE IF NOT EXISTS roles(
    role_id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_name TEXT NOT NULL UNIQUE,
    role_level INTEGER NOT NULL,
    note TEXT,
    active_flag INTEGER NOT NULL DEFAULT 1);
     

    --========================
    --ユーザーマスタテーブル
    --========================
    
CREATE TABLE IF NOT EXISTS users(
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    login_id TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    user_name TEXT NOT NULL,
    role_id INTEGER NOT NULL,
    active_flag INTEGER NOT NULL DEFAULT 1,
    created_by INTEGER,
    created_at TEXT,
    updated_by INTEGER,
    updated_at TEXT,

    FOREIGN KEY (role_id) REFERENCES roles(role_id),
    FOREIGN KEY (created_by) REFERENCES users(user_id),
    FOREIGN KEY (updated_by) REFERENCES users(user_id));
     

    --====================
    --メーカーマスタテーブル
    --====================
    
    CREATE TABLE IF NOT EXISTS makers(
                   maker_id INTEGER PRIMARY KEY AUTOINCREMENT,
                   maker_code TEXT NOT NULL UNIQUE,
                   maker_name TEXT NOT NULL,
                   maker_short_name TEXT NOT NULL,
                   brand_type INTEGER NOT NULL DEFAULT 2,
                   postal_code TEXT,
                   address TEXT,
                   phone_number TEXT,
                   note TEXT,
                   active_flag INTEGER NOT NULL DEFAULT 1,
                   created_by INTEGER,
                   created_at TEXT,
                   updated_by INTEGER,
                   updated_at TEXT,

                   FOREIGN KEY (created_by) REFERENCES users(user_id),
                   FOREIGN KEY (updated_by) REFERENCES users(user_id));    
     
    
    --====================
    --   税率マスタテーブル
    --====================
    
CREATE TABLE IF NOT EXISTS tax_rates(
                tax_rate_id INTEGER PRIMARY KEY AUTOINCREMENT,
                tax_type INTEGER NOT NULL UNIQUE,
                tax_name TEXT NOT NULL,
                tax_rate REAL NOT NULL,
                start_date TEXT NOT NULL,
                end_date TEXT NOT NULL,
                active_flag INTEGER NOT NULL DEFAULT 1,
                created_by INTEGER,
                created_at TEXT,
                updated_by INTEGER,
                updated_at TEXT,

                FOREIGN KEY (created_by) REFERENCES users(user_id),
                FOREIGN KEY (updated_by) REFERENCES users(user_id));
     
    
    --=================
    --商品マスタテーブル
    --=================
    
CREATE TABLE IF NOT EXISTS products(
               product_id INTEGER PRIMARY KEY AUTOINCREMENT,
               product_code TEXT NOT NULL UNIQUE,
               barcode TEXT UNIQUE,
               product_name TEXT NOT NULL,
               category_name TEXT NOT NULL,
               maker_id INTEGER NOT NULL,
               tax_rate_id INTEGER NOT NULL,
               selling_price INTEGER NOT NULL, 
               current_stock INTEGER NOT NULL DEFAULT 0,
               stock_alert_quantity INTEGER NOT NULL DEFAULT 0,
               sales_status INTEGER NOT NULL DEFAULT 1,
               note TEXT,
               created_by INTEGER,
               created_at TEXT,
               updated_by INTEGER,
               updated_at TEXT,

               FOREIGN KEY (maker_id) REFERENCES makers(maker_id),
               FOREIGN KEY (tax_rate_id) REFERENCES tax_rates(tax_rate_id),
               FOREIGN KEY (created_by) REFERENCES users(user_id),
               FOREIGN KEY (updated_by) REFERENCES users(user_id));
     

    --=============================
    --商品割引・ポイントマスタテーブル
    --=============================
    
CREATE TABLE IF NOT EXISTS product_promotions(
               promotion_id INTEGER PRIMARY KEY AUTOINCREMENT,
               promotion_code TEXT NOT NULL UNIQUE,
               promotion_name TEXT NOT NULL,
               promotion_type INTEGER NOT NULL,
               discount_type INTEGER NOT NULL DEFAULT 0,
               discount_amount INTEGER,
               discount_rate INTEGER,
               point_company_id INTEGER,
               point_grant_type INTEGER NOT NULL DEFAULT 0,
               point_value REAL,
               start_date TEXT NOT NULL,
               end_date TEXT NOT NULL,
               active_flag INTEGER NOT NULL DEFAULT 1,
               note TEXT,
               created_by INTEGER,
               created_at TEXT,
               updated_by INTEGER,
               updated_at TEXT,

               FOREIGN KEY (point_company_id) REFERENCES point_companies(point_company_id),
               FOREIGN KEY (created_by) REFERENCES users(user_id),
               FOREIGN KEY (updated_by) REFERENCES users(user_id));
     

    --=====================
    --商品販促紐づけテーブル
    --=====================
    
CREATE TABLE IF NOT EXISTS product_promotion_links(
               product_promotion_link_id INTEGER PRIMARY KEY AUTOINCREMENT,
               product_id INTEGER NOT NULL,
               promotion_id INTEGER NOT NULL,
               active_flag INTEGER NOT NULL DEFAULT 1,
               created_by INTEGER,
               created_at TEXT,
               updated_by INTEGER,
               updated_at TEXT,

               FOREIGN KEY (product_id) REFERENCES products(product_id),
               FOREIGN KEY (promotion_id) REFERENCES product_promotions(promotion_id),
               FOREIGN KEY (created_by) REFERENCES users(user_id),
               FOREIGN KEY (updated_by) REFERENCES users(user_id));
    

    --========================
    --ポイント会社マスタテーブル
    --========================
    
CREATE TABLE IF NOT EXISTS point_companies(
               point_company_id INTEGER PRIMARY KEY AUTOINCREMENT,
               point_company_code TEXT NOT NULL UNIQUE,
               point_company_name TEXT NOT NULL,
               point_company_short_name TEXT NOT NULL,
               company_type INTEGER NOT NULL DEFAULT 1,
               active_flag INTEGER NOT NULL DEFAULT 1,
               created_by INTEGER,
               created_at TEXT,
               updated_by INTEGER,
               updated_at TEXT,

               FOREIGN KEY (created_by) REFERENCES users(user_id),
               FOREIGN KEY (updated_by) REFERENCES users(user_id));
     

    --=================
    --売上ヘッダテーブル
    --=================
    
CREATE TABLE IF NOT EXISTS sales(
               sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
               sale_no TEXT NOT NULL UNIQUE,
               sale_datetime TEXT NOT NULL,
               sales_user_id INTEGER NOT NULL,
               point_company_id INTEGER,
               point_card_no TEXT,
               point_discount_amount INTEGER NOT NULL,
               add_point_amount INTEGER NOT NULL,
               total_tax_excluded_amount INTEGER NOT NULL,
               total_tax_amount INTEGER NOT NULL,
               total_tax_included_amount INTEGER NOT NULL,
               total_discount_amount INTEGER NOT NULL,
               payment_amount INTEGER NOT NULL,
               saled_user_id INTEGER NOT NULL,
               note TEXT,
               created_at TEXT NOT NULL,
                   
               FOREIGN KEY (sales_user_id) REFERENCES users(user_id),
               FOREIGN KEY (point_company_id) REFERENCES point_companies(point_company_id),
               FOREIGN KEY (saled_user_id) REFERENCES users(user_id));
     

    --==============
    --売上明細テーブル
    --==============
    
CREATE TABLE IF NOT EXISTS sale_details(
               sale_detail_id INTEGER PRIMARY KEY AUTOINCREMENT,
               sale_id INTEGER NOT NULL,
               product_id INTEGER NOT NULL,
               product_code TEXT,
               barcode TEXT,
               product_name TEXT NOT NULL,
               maker_short_name TEXT,
               quantity INTEGER NOT NULL,
               unit_price INTEGER NOT NULL,
               applied_promotion_name TEXT,
               discount_amount INTEGER NOT NULL,
               discount_rate REAL,
               add_point_amount INTEGER NOT NULL,
               tax_type INTEGER NOT NULL,
               tax_rate REAL NOT NULL,
               tax_excluded_amount INTEGER NOT NULL,
               tax_amount INTEGER NOT NULL,
               tax_included_amount INTEGER NOT NULL,
               created_at TEXT NOT NULL,
               
               FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
               FOREIGN KEY (product_id) REFERENCES products(product_id));
     

    --===================
    --在庫変更履歴テーブル
    --===================
CREATE TABLE IF NOT EXISTS stock_logs(
               stock_log_id INTEGER PRIMARY KEY AUTOINCREMENT,
               product_id INTEGER NOT NULL,
               sale_id INTEGER,
               change_type INTEGER NOT NULL,
               change_quantity INTEGER NOT NULL,
               before_stock INTEGER NOT NULL,
               after_stock INTEGER NOT NULL,
               operated_user_id INTEGER NOT NULL,
               note TEXT,
               created_at TEXT NOT NULL,

               FOREIGN KEY (product_id) REFERENCES products(product_id),
               FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
               FOREIGN KEY (operated_user_id) REFERENCES users(user_id));

--=============
--インデックス
--============
CREATE INDEX IF NOT EXISTS idx_users_login_id
ON users(login_id);

CREATE INDEX IF NOT EXISTS idx_makers_maker_code
ON makers(maker_code);

CREATE INDEX IF NOT EXISTS idx_makers_brand_type
ON makers(brand_type);

CREATE INDEX IF NOT EXISTS idx_products_product_code
ON products(product_code);

CREATE INDEX IF NOT EXISTS idx_products_barcode
ON products(barcode);

CREATE INDEX IF NOT EXISTS idx_products_product_name
ON products(product_name);

CREATE INDEX IF NOT EXISTS idx_products_maker_id
ON products(maker_id);

CREATE INDEX IF NOT EXISTS idx_product_promotions_promotion_name
ON product_promotions(promotion_name);

CREATE INDEX IF NOT EXISTS idx_product_promotion_links_product_id
ON product_promotion_links(product_id);

CREATE INDEX IF NOT EXISTS idx_product_promotion_links_promotion_id
ON product_promotion_links(promotion_id);

CREATE INDEX IF NOT EXISTS idx_sales_sale_datetime
ON sales(sale_datetime);

CREATE INDEX IF NOT EXISTS idx_sales_sales_user_id
ON sales(sales_user_id);

CREATE INDEX IF NOT EXISTS idx_sales_point_card_no
ON sales(point_card_no);

CREATE INDEX IF NOT EXISTS idx_sale_details_product_id
ON sale_details(product_id);

CREATE INDEX IF NOT EXISTS idx_sale_details_product_code
ON sale_details(product_code);

CREATE INDEX IF NOT EXISTS idx_sale_details_product_name
ON sale_details(product_name);

CREATE INDEX IF NOT EXISTS idx_stock_logs_product_id
ON stock_logs(product_id);

CREATE INDEX IF NOT EXISTS idx_stock_logs_created_at
ON stock_logs(created_at);