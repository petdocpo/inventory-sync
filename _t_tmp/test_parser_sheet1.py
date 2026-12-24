import sys, os
os.environ["DATABASE_URL"] = ""
os.environ["QR_DB_PATH"] = os.path.abspath("_t_tmp/parser_test.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main
rows, skipped, hdr = main._parse_sales_xlsx(open(r"C:\Users\PETDOC\Downloads\Sheet1.xlsx","rb").read())
print("header_row:", hdr, "parsed:", len(rows), "skipped:", len(skipped))
print("first row:", rows[0])
# 고객명이 전부 빈값인지 확인
nonempty = sum(1 for r in rows if r[3])
print("customer_name 비어있지 않은 행:", nonempty)
dates = sorted({r[0] for r in rows})
print("dates:", dates[0], "~", dates[-1])
assert len(rows) > 6000, "파싱 행수 이상"
assert nonempty == 0, "고객명이 비어있어야 함"
print("PARSER OK")
