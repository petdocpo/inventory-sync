import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dotenv import load_dotenv
load_dotenv('config/settings.env.example'); load_dotenv('.env')
import db as live_db
live = live_db.get_conn()
def rows(q, p=()):
    return [dict(r) for r in live.execute(q, p).fetchall()]
data = {
 "pm": rows("SELECT * FROM product_master"),
 "ss": rows("SELECT * FROM safety_stock"),
 "pr": rows("SELECT branch_name, item_name, item_code, status, purchase_datetime, quantity FROM purchase_records"),
 "sr": rows("SELECT sale_date, sale_datetime, branch_name, item_name, item_code, quantity FROM sales_records WHERE sale_date >= '2026-10-20'"),
 "me": rows("SELECT * FROM purchase_order_monthly_exception"),
 "ac": rows("SELECT branch_code, branch_name, login_id, branch_type, team FROM accounts WHERE role='branch'"),
 "raw": rows("SELECT branch_code, item_code, quantity FROM raw_inventory"),
 "settings": rows("SELECT key, value FROM system_settings"),
}
live.close()
pickle.dump(data, open("_t_tmp/live_dump.pkl", "wb"))
print("dumped", {k: len(v) for k, v in data.items()})
