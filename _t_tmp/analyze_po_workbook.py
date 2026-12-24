# 발주서 검수 엑셀 분석 공용 스크립트 (보고용 데이터 생성)
from openpyxl import load_workbook
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from dotenv import load_dotenv
load_dotenv('config/settings.env.example'); load_dotenv('.env')
from db import get_conn
from datetime import date,timedelta
import statistics, math, re, json, os

XLSX=r'C:\Users\PETDOC\Downloads\발주서검수결과_20261222_0035.xlsx'
AS_OF=date(2026,12,22)

def load_analysis():
    ws=load_workbook(XLSX,data_only=True,read_only=True).active
    headers=[c.value for c in ws[1]]
    rows=[]
    for rn,vals in enumerate(ws.iter_rows(min_row=2,values_only=True),2):
        d=dict(zip(headers,vals)); d['_row']=rn; rows.append(d)
    conn=get_conn()
    ss={ (r['branch_name'],r['item_name']):dict(r) for r in conn.execute('SELECT * FROM safety_stock').fetchall()}
    pm_by_name={}
    for r in conn.execute("SELECT DISTINCT ON (item_name) * FROM product_master ORDER BY item_name,id").fetchall():
        pm_by_name[r['item_name']]=dict(r)
    # 월 발주 예외는 대부분 비어 있지만 확인용
    mex=conn.execute('SELECT item_code,item_name,branch_code FROM purchase_order_monthly_exception').fetchall()
    # 판매 통계 — main.py _auto_safety_daily_stats 와 동일
    window_days=56; today=AS_OF
    start=(today-timedelta(days=window_days-1)).isoformat(); cutoff28=(today-timedelta(days=27)).isoformat()
    sales=conn.execute("SELECT branch_name,item_code,sale_date,SUM(quantity) qty FROM sales_records WHERE sale_date>=? AND sale_date<=? AND item_code<>'' GROUP BY branch_name,item_code,sale_date",(start,today.isoformat())).fetchall()
    maxsale=conn.execute('SELECT MAX(sale_date) mx FROM sales_records').fetchone()['mx']
    series={}
    for r in sales: series.setdefault((r['branch_name'],r['item_code']),{})[r['sale_date']]=int(r['qty'] or 0)
    stats={}
    for key,daily in series.items():
        sold={d:q for d,q in daily.items() if q>0}
        if not sold: continue
        cap=max(1,statistics.median(sold.values())*3)
        s28=s56=0
        for d,q in daily.items():
            qc=min(q,cap); s56+=qc
            if d>=cutoff28: s28+=qc
        stats[key]={'avg':.6*(s28/28)+.4*(s56/window_days),'sale_days':len(sold),'s28':s28,'s56':s56}
    # 지점명 -> branch_code는 raw_inventory의 표기를 이용
    bc_map={r['branch_name']:r['branch_code'] for r in conn.execute('SELECT DISTINCT branch_name,branch_code FROM raw_inventory').fetchall()}
    pending={}
    for r in conn.execute("SELECT branch_name,item_code,item_name,status,quantity,inventory_qty,purchase_datetime FROM purchase_records WHERE status IN ('접수','승인') ORDER BY purchase_datetime DESC").fetchall():
        key=(r['branch_name'],r['item_code'] or r['item_name'])
        pending.setdefault(key,[]).append(dict(r))
    conn.close()

    def parse_reason(s):
        s=str(s or '')
        safety=moq=None
        m=re.search(r'시스템 안전재고 (\d+) / MOQ (\d+)',s)
        if m: safety,moq=map(int,m.groups())
        else:
            m=re.search(r'\[안전재고 (\d+) / 현재고 (-?\d+)\]',s)
            if m: safety=int(m.group(1))
        return safety,moq

    for d in rows:
        key=(d['지점'],d['상품명'])
        srow=ss.get(key)
        pm=pm_by_name.get(d['상품명'])
        code=(srow or {}).get('item_code') or (pm or {}).get('item_code') or ''
        bc=bc_map.get(d['지점'],d['지점'].replace(' ',''))
        st=stats.get((d['지점'],code)) or {'avg':0.0,'sale_days':0,'s28':0,'s56':0}
        # 엑셀 생성 시점의 현재고가 들어 있으면 그 값을 우선 사용(빈 값은 미등록 행)
        cur=d.get('현재 재고')
        cur=int(cur) if cur is not None else 0
        manual=int((srow or {}).get('qty') or 0) if srow else 0
        moq=int((pm or {}).get('moq') or 1)
        if moq<=0: moq=1
        lead=int((pm or {}).get('lead_time_days') or 0)
        monthly=bool(((code,bc) in {(x['item_code'],x['branch_code']) for x in mex if x['item_code']}) or lead>=35)
        cyc='monthly' if monthly else 'weekly'
        avg=float(st['avg']); sale_days=int(st['sale_days'])
        auto=0; cover=gap=0
        consumable=bool((pm or {}).get('is_consumable'))
        if (not consumable) and sale_days>=14:
            base=30 if cyc=='monthly' else 7
            maxc=35 if cyc=='monthly' else 10
            lag=5 if cyc=='monthly' else 3
            stock_days=math.ceil(cur/avg) if avg>0 and cur>0 else 0
            gap=max(0,lag-stock_days) if avg>0 else 0
            cover=min(maxc,base+gap)
            auto=math.ceil(avg*cover)
            if sale_days<28: auto=math.ceil(auto*sale_days/28)
            if manual>0: auto=min(auto,int(manual*3))
        item_min=int((pm or {}).get('min_safety_qty') or 0)
        manual_override=bool((pm or {}).get('manual_safety_override'))
        if manual_override and manual>0:
            eff=max(manual,item_min)
        else:
            eff=max(manual,auto,item_min)
        floor=0
        if (not consumable) and not (manual_override and manual>0):
            floor=moq if moq>1 else 3
            if eff<floor: eff=floor
        base=max(manual,auto,item_min)
        if manual_override and manual>0:
            driver='수동 우선'
        elif floor>base and eff==floor:
            driver='최소 LOT/MOQ 하한'
        elif item_min>max(manual,auto) and eff==item_min:
            driver='상품별 최소값'
        elif auto>manual and eff==auto:
            driver='자동 계산'
        elif manual>auto and eff==manual:
            driver='수동 안전재고'
        elif eff==manual==auto:
            driver='수동/자동 동일'
        else:
            driver='기타'
        need=max(0,eff-cur)
        need_moq=math.ceil(need/moq)*moq if need>0 else 0
        sysq=int(d.get('자동 수량') or 0)
        legacyq=int(d.get('수기 수량') or 0)
        sys_safety,sys_moq=parse_reason(d.get('사유'))
        pkey=(d['지점'],code or d['상품명'])
        # purchase_records는 code가 있으면 code 기준
        alt=(d['지점'],code) if code else (d['지점'],d['상품명'])
        pend=pending.get(alt) or pending.get((d['지점'],d['상품명'])) or []
        d.update(item_code=code,branch_code=bc,cur=cur,manual_db=manual,auto_calc=auto,eff_calc=eff,
                 sale_days=sale_days,avg_exact=avg,cover_days=cover,gap_days=gap,moq_calc=moq,
                 need_to_eff=need,need_moq=need_moq,system_safety_parsed=sys_safety,
                 category=(pm or {}).get('category') or '',supplier=(pm or {}).get('supplier') or '',
                 consumable=consumable,lead_time=lead,cycle=cyc,driver=driver,floor_qty=floor,
                 min_safety=item_min,manual_override=manual_override,sysq=sysq,legacyq=legacyq,
                 post_stock=cur+sysq,post_days=((cur+sysq)/avg if avg>0 else None),
                 cur_days=(cur/avg if avg>0 else None),excess_qty=sysq-need_moq,
                 shortfall_after_order=max(0,eff-(cur+sysq)),pending_orders=pend,
                 sales_max_date=maxsale)
    return rows, {'maxsale':maxsale,'as_of':AS_OF.isoformat()}

if __name__=='__main__':
    rows,meta=load_analysis()
    from collections import Counter
    print('meta',meta)
    print('driver counts sysq>0')
    print(Counter(d['driver'] for d in rows if d['sysq']>0))
    print('manual/auto relationship sysq>0')
    print(Counter(('manual>auto' if d['manual_db']>d['auto_calc'] else 'auto>manual' if d['auto_calc']>d['manual_db'] else 'same') for d in rows if d['sysq']>0))
    print('system total qty',sum(d['sysq'] for d in rows),'legacy total',sum(d['legacyq'] for d in rows),'needmoq total',sum(d['need_moq'] for d in rows if d['sysq']>0))
    print('excess total sys vs need',sum(max(0,d['sysq']-d['need_moq']) for d in rows if d['sysq']>0))
