# -*- coding: utf-8 -*-
"""ui_v2.py — UI v2 스타일시트 모듈 (기본 적용, 운영 스위치로 단계적 제어).

- CSS_V2: 원문 상수(f-string 아님). 모든 선택자는 html.ui-v2 스코프.
- UI_V2_MODE 환경변수: on(기본) | preview(쿠키) | roles:master,hq | off
- 모든 판정은 예외 시 off (fail-safe).
"""
import contextvars
import hashlib
import os

# 요청 쿠키 보관 — main.py 미들웨어가 요청마다 설정
_req_cookies: contextvars.ContextVar = contextvars.ContextVar("ui_v2_req_cookies", default=None)


def set_request_cookies(cookies) -> None:
    try:
        _req_cookies.set(dict(cookies) if cookies else {})
    except Exception:
        pass


def get_request_cookies():
    try:
        return _req_cookies.get()
    except Exception:
        return None

# ── 방향 토큰 ─────────────────────────────────────────────
# DIRECTION=A(소프트) | B(프로). 기본 A. 환경변수 UI_V2_DIR로 전환.
_DIR_A = """
  --bg-page:#F6F7F9; --bg-surface:#FFFFFF; --bg-subtle:#F1F3F5; --bg-muted:#E9ECEF;
  --border:#DEE2E6; --border-strong:#C1C8CD;
  --text-primary:#1A1D21; --text-secondary:#5C6470; --text-muted:#868E96;
  --accent:#3B5BDB; --accent-hover:#364FC7; --accent-soft:#EDF2FF; --accent-text:#1C3FAA;
  --ok:#2B8A3E; --ok-bg:#EBF8EE; --ok-text:#237032;
  --warn:#E8890C; --warn-bg:#FFF4E0; --warn-text:#B35F00;
  --danger:#D64545; --danger-bg:#FDECEC; --danger-text:#B02E2E;
  --info:#1971C2; --info-bg:#E7F0FD; --info-text:#14579E;
  --r-sm:6px; --r-md:10px; --r-lg:14px; --r-full:999px;
  --shadow-sm:0 1px 2px rgba(16,24,40,.06); --shadow-md:0 4px 12px rgba(16,24,40,.10);
  --row-h:44px; --cell-py:9px; --cell-px:10px; --card-p:16px;
  --fs-body:13px; --fs-table:12px;
"""
_DIR_B = """
  --bg-page:#EEF1F3; --bg-surface:#FFFFFF; --bg-subtle:#F2F4F6; --bg-muted:#E5E8EB;
  --border:#D5D9DD; --border-strong:#B8BFC6;
  --text-primary:#15181C; --text-secondary:#4A525C; --text-muted:#6B7480;
  --accent:#0C8599; --accent-hover:#087F8C; --accent-soft:#E3FAFC; --accent-text:#0B5E68;
  --ok:#2B8A3E; --ok-bg:#EBF8EE; --ok-text:#237032;
  --warn:#E8890C; --warn-bg:#FFF4E0; --warn-text:#B35F00;
  --danger:#D64545; --danger-bg:#FDECEC; --danger-text:#B02E2E;
  --info:#1971C2; --info-bg:#E7F0FD; --info-text:#14579E;
  --r-sm:4px; --r-md:6px; --r-lg:8px; --r-full:999px;
  --shadow-sm:0 1px 1px rgba(16,24,40,.05); --shadow-md:0 2px 6px rgba(16,24,40,.08);
  --row-h:34px; --cell-py:5px; --cell-px:8px; --card-p:12px;
  --fs-body:12px; --fs-table:11px;
"""

_CSS_BODY = """
/* ===== 기반 ===== */
html.ui-v2{
  font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Segoe UI","Malgun Gothic","Apple SD Gothic Neo",sans-serif;
  font-variant-numeric:tabular-nums;
  -webkit-font-smoothing:antialiased;
}
html.ui-v2 body{
  background:var(--bg-page);
  color:var(--text-primary);
  font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Segoe UI","Malgun Gothic","Apple SD Gothic Neo",sans-serif;
  font-size:var(--fs-body);
  line-height:1.55;
}
html.ui-v2 ::selection{background:var(--accent-soft)}
html.ui-v2 :focus-visible{outline:none;box-shadow:0 0 0 2px var(--bg-surface),0 0 0 4px var(--accent);border-radius:var(--r-sm)}

/* ===== 상단바 — 다크 유지(인라인 white 버튼 보호), 색상만 중립화 ===== */
html.ui-v2 .topbar{
  background:#1A1D21;
  border-bottom:1px solid #2C3138;
  padding:10px 16px;
}
html.ui-v2 .topbar a{color:#A8B0BA !important}
html.ui-v2 .topbar a:hover{color:#fff !important}

/* ===== 콘텐츠·카드 ===== */
html.ui-v2 .content{
  max-width:1280px;
  padding:16px 16px 96px;
}
html.ui-v2 .pc-mode .content{max-width:1600px}
html.ui-v2 .card{
  background:var(--bg-surface);
  border:1px solid var(--border);
  border-radius:var(--r-lg);
  box-shadow:var(--shadow-sm);
  padding:var(--card-p);
  margin-bottom:16px;
}

/* ===== 버튼 ===== */
html.ui-v2 .btn{
  background:var(--accent);
  color:#fff;
  border:none;
  border-radius:var(--r-md);
  padding:8px 16px;
  font-size:var(--fs-body);
  font-weight:600;
  font-family:inherit;
  cursor:pointer;
  transition:background var(--dur,150ms) ease;
}
html.ui-v2 .btn:hover{background:var(--accent-hover)}
html.ui-v2 .btn-red{background:var(--danger)}
html.ui-v2 .btn-red:hover{background:#C23B3B}
html.ui-v2 a.btn,html.ui-v2 button.btn{display:inline-flex;align-items:center;gap:6px;text-decoration:none}
html.ui-v2 button:disabled,html.ui-v2 .btn:disabled{opacity:.5;cursor:not-allowed}

/* ===== 입력 ===== */
html.ui-v2 input[type="text"],html.ui-v2 input[type="password"],html.ui-v2 input[type="number"],
html.ui-v2 input[type="date"],html.ui-v2 input[type="search"],html.ui-v2 input[type="tel"],
html.ui-v2 input:not([type]),html.ui-v2 select,html.ui-v2 textarea{
  border:1px solid var(--border-strong) !important;
  border-radius:var(--r-md) !important;
  background:var(--bg-surface) !important;
  color:var(--text-primary) !important;
  font-family:inherit;
  font-size:var(--fs-body) !important;
  min-height:36px;
}
html.ui-v2 input:focus,html.ui-v2 select:focus,html.ui-v2 textarea:focus{
  border-color:var(--accent) !important;
  box-shadow:0 0 0 3px var(--accent-soft) !important;
  outline:none;
}
html.ui-v2 textarea{min-height:80px;line-height:1.6}
html.ui-v2 input::placeholder,html.ui-v2 textarea::placeholder{color:var(--text-muted)}

/* ===== 표 ===== */
html.ui-v2 table{font-size:var(--fs-table);border-collapse:collapse}
html.ui-v2 th{
  background:var(--bg-subtle) !important;
  color:var(--text-secondary) !important;
  font-size:var(--fs-xs,11px) !important;
  font-weight:600;
  letter-spacing:.01em;
  padding:var(--cell-py) var(--cell-px) !important;
  border-bottom:1px solid var(--border-strong) !important;
  border-right:none !important;
  height:auto;
  min-width:52px;
}
html.ui-v2 td{
  padding:var(--cell-py) var(--cell-px) !important;
  border-bottom:1px solid var(--border) !important;
  font-size:var(--fs-table);
  color:var(--text-primary);
}
html.ui-v2 tbody tr:hover{background:var(--bg-subtle)}
html.ui-v2 tbody tr:last-child td{border-bottom:none}
html.ui-v2 .table-scroll-wrap{border:1px solid var(--border);border-radius:var(--r-md);background:var(--bg-surface);margin-bottom:12px}
html.ui-v2 td.num,html.ui-v2 th.num,html.ui-v2 .num{text-align:right;font-variant-numeric:tabular-nums}

/* ===== 배지 ===== */
html.ui-v2 .badge-green{background:var(--ok-bg) !important;color:var(--ok-text) !important;border-radius:var(--r-full);padding:2px 10px !important;font-size:var(--fs-xs,11px);font-weight:600}
html.ui-v2 .badge-red{background:var(--danger-bg) !important;color:var(--danger-text) !important;border-radius:var(--r-full);padding:2px 10px !important;font-size:var(--fs-xs,11px);font-weight:600}
html.ui-v2 .badge-warn{background:var(--warn-bg);color:var(--warn-text)}
html.ui-v2 .badge-info{background:var(--info-bg);color:var(--info-text)}
html.ui-v2 .badge-mut{background:#F1F3F5;color:#495057}

/* ===== 하단 메뉴 ===== */
html.ui-v2 .bottomnav{
  background:var(--bg-surface);
  border-top:1px solid var(--border);
  padding:4px 4px;
  box-shadow:0 -2px 8px rgba(16,24,40,.05);
}
html.ui-v2 .bottomnav a,html.ui-v2 .bottomnav div[onclick]{
  color:var(--text-secondary);
  border-radius:var(--r-md);
  transition:color 120ms ease,background 120ms ease;
}
html.ui-v2 .bottomnav a:active,html.ui-v2 .bottomnav div[onclick]:active{background:var(--bg-subtle)}

/* ===== 아코디언 (ACCORDION_CSS_JS 오버라이드) ===== */
html.ui-v2 .accordion-group{border-color:var(--border);border-radius:var(--r-md)}
html.ui-v2 .accordion-header{background:var(--bg-subtle);color:var(--text-primary);padding:12px 16px;font-size:var(--fs-body)}
html.ui-v2 .accordion-header:hover{background:var(--bg-muted)}
html.ui-v2 .accordion-body.open{background:var(--bg-surface)}

/* ===== 공통 유틸리티 ===== */
html.ui-v2 .muted{color:var(--text-muted)}
html.ui-v2 .sec{color:var(--text-secondary)}
html.ui-v2 a{color:var(--accent-text)}
html.ui-v2 a:hover{color:var(--accent)}
html.ui-v2 h1,html.ui-v2 h2,html.ui-v2 h3{color:var(--text-primary);line-height:1.3}
html.ui-v2 hr{border:none;border-top:1px solid var(--border);margin:12px 0}
html.ui-v2 code,html.ui-v2 pre{font-family:ui-monospace,"Cascadia Mono",Consolas,monospace}

/* ===== 빈 상태 ===== */
html.ui-v2 .empty-state{padding:48px 16px;text-align:center;color:var(--text-muted)}
html.ui-v2 .empty-state .ic{font-size:32px;display:block;margin-bottom:8px}

/* ===== 모달·팝업 (기존 인라인 스타일 보완) ===== */
html.ui-v2 #noticePopupModal{border-radius:var(--r-lg);box-shadow:var(--shadow-lg)}

/* ===== 반응형 사용성 보정 — 구조는 유지하고 터치/밀도만 개선 ===== */
html.ui-v2 .bottomnav a[style*="background"],html.ui-v2 .bottomnav div[onclick][style*="background"]{
  background:var(--accent) !important;color:#fff !important;
}
@media (min-width:900px){
  html.ui-v2 body{padding-bottom:104px}
  html.ui-v2 .bottomnav{
    left:50%;right:auto;bottom:14px;transform:translateX(-50%);
    width:min(760px,calc(100% - 32px));
    border:1px solid var(--border);border-radius:20px;
    padding:6px;box-shadow:0 10px 28px rgba(16,24,40,.16);
  }
}
@media (max-width:640px){
  html.ui-v2 .content{padding:12px 10px 92px}
  html.ui-v2 .card{border-radius:var(--r-md);padding:14px;margin-bottom:12px}
  html.ui-v2 input[type="text"],html.ui-v2 input[type="password"],html.ui-v2 input[type="number"],
  html.ui-v2 input[type="date"],html.ui-v2 input[type="search"],html.ui-v2 input[type="tel"],
  html.ui-v2 input:not([type]),html.ui-v2 select{min-height:40px}
  html.ui-v2 .btn{min-height:40px}
  html.ui-v2 .dashboard-metrics{display:grid !important;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px !important}
  html.ui-v2 .dashboard-metrics .card{min-width:0;box-sizing:border-box;margin-bottom:0}
  html.ui-v2 .dashboard-metrics .card:first-child{grid-column:1 / -1}
}
@media (hover:hover){
  html.ui-v2 .bottomnav a:hover,html.ui-v2 .bottomnav div[onclick]:hover{background:var(--bg-subtle)}
  html.ui-v2 .bottomnav a[style*="background"]:hover,html.ui-v2 .bottomnav div[onclick][style*="background"]:hover{background:var(--accent-hover) !important}
}

/* ===== 인쇄 ===== */
@media print{
  html.ui-v2 .topbar,html.ui-v2 .bottomnav,html.ui-v2 .mockbar{display:none !important}
  html.ui-v2 body{background:#fff;font-size:11px}
  html.ui-v2 .card{border:none;box-shadow:none;padding:8px}
  html.ui-v2 .content{max-width:none;padding:0}
}

/* ===== 모션 절제 ===== */
@media (prefers-reduced-motion:reduce){
  html.ui-v2 *{transition:none !important;animation:none !important}
}
"""

# 2026 현대화 보정 레이어 — 기존 인라인 스타일과 칼럼 리사이즈 기능을 깨지 않으면서
# 레이아웃/타이포/표/내비게이션/마스터 메뉴를 한 단계 더 정제한다.
_CSS_MODERN = """
/* ===== 디자인 토큰 보정 ===== */
html.ui-v2{
  --bg-page:#F3F6FA; --bg-surface:#FFFFFF; --bg-subtle:#F4F6F9; --bg-muted:#E9EDF3;
  --border:#DFE4EC; --border-strong:#C7D0DC;
  --text-primary:#172033; --text-secondary:#536076; --text-muted:#7B8496;
  --accent:#3554D6; --accent-hover:#2743BC; --accent-soft:#EDF2FF; --accent-text:#2440A8;
  --row-h:46px; --cell-py:10px; --cell-px:12px; --card-p:18px;
  --fs-body:13.5px; --fs-table:12.5px; --fs-xs:11px;
  --shadow-sm:0 1px 2px rgba(20,29,50,.06),0 1px 4px rgba(20,29,50,.04);
  --shadow-md:0 8px 24px rgba(20,29,50,.10);
  --shadow-lg:0 18px 48px rgba(20,29,50,.18);
}
html.ui-v2 body{font-size:var(--fs-body);letter-spacing:-.008em}
html.ui-v2 ::-webkit-scrollbar{width:10px;height:10px}
html.ui-v2 ::-webkit-scrollbar-thumb{background:#C3CBD7;border:3px solid transparent;border-radius:99px;background-clip:padding-box}
html.ui-v2 ::-webkit-scrollbar-track{background:transparent}

/* ===== 상단바 ===== */
html.ui-v2 .topbar{
  position:sticky;top:0;z-index:180;
  min-height:52px;padding:8px 16px !important;
  background:linear-gradient(135deg,#151A24 0%,#1B2454 68%,#263573 100%) !important;
  border-bottom:1px solid rgba(255,255,255,.08);
  box-shadow:0 4px 18px rgba(11,18,32,.18);
  gap:12px;
}
html.ui-v2 .topbar>span{font-size:14px;font-weight:750;letter-spacing:-.015em;white-space:nowrap}
html.ui-v2 .topbar .tb-badge{
  background:rgba(34,197,235,.14) !important;color:#9BEAFF !important;
  border:1px solid rgba(125,227,240,.28);font-weight:650;
}
html.ui-v2 .topbar>div{gap:5px}
html.ui-v2 .topbar a,html.ui-v2 .topbar button{
  border-radius:10px !important;min-height:31px;display:inline-flex;align-items:center;
  transition:background 140ms ease,color 140ms ease,transform 140ms ease;
}
html.ui-v2 .topbar a{color:#C6CEDD !important}
html.ui-v2 .topbar a:hover,html.ui-v2 .topbar button:hover{background:rgba(255,255,255,.16) !important;color:#fff !important}
html.ui-v2 .topbar a:active,html.ui-v2 .topbar button:active{transform:translateY(1px)}

/* ===== 본문/타이포 ===== */
html.ui-v2 .content{
  max-width:min(1360px,100%);
  padding:20px clamp(14px,2.4vw,28px) 112px;
}
html.ui-v2 .pc-mode .content{max-width:min(1600px,100%)}
html.ui-v2 h2{font-size:22px;font-weight:800;letter-spacing:-.03em;margin:0 0 10px}
html.ui-v2 h3{font-size:16px;font-weight:750;letter-spacing:-.02em;margin:0 0 10px}
html.ui-v2 h4{font-size:14px;font-weight:700}
html.ui-v2 p{line-height:1.6}
html.ui-v2 label{color:var(--text-secondary);font-weight:600}

/* ===== 카드/클릭 카드 ===== */
html.ui-v2 .card{
  border:1px solid var(--border);
  border-radius:16px;
  box-shadow:var(--shadow-sm);
}
html.ui-v2 a>.card,html.ui-v2 a.card{transition:transform 150ms ease,box-shadow 150ms ease,border-color 150ms ease}
html.ui-v2 a:hover>.card,html.ui-v2 a.card:hover{
  transform:translateY(-2px);
  border-color:var(--border-strong);
  box-shadow:var(--shadow-md);
}

/* ===== 입력/버튼 ===== */
html.ui-v2 input[type="text"],html.ui-v2 input[type="password"],html.ui-v2 input[type="number"],
html.ui-v2 input[type="date"],html.ui-v2 input[type="search"],html.ui-v2 input[type="tel"],
html.ui-v2 input[type="time"],html.ui-v2 input:not([type]),html.ui-v2 select,html.ui-v2 textarea{
  border-color:var(--border-strong) !important;
  border-radius:11px !important;
  box-shadow:inset 0 1px 1px rgba(20,29,50,.025);
  padding:8px 11px !important;
  min-height:38px;
}
html.ui-v2 textarea{padding:10px 12px !important}
html.ui-v2 input[type="checkbox"],html.ui-v2 input[type="radio"]{accent-color:var(--accent);width:16px;height:16px}
html.ui-v2 .content button,html.ui-v2 .btn{
  font-family:inherit;font-weight:650;letter-spacing:-.005em;
  border-radius:11px !important;min-height:36px;
  transition:filter 140ms ease,transform 140ms ease,box-shadow 140ms ease,background 140ms ease;
}
html.ui-v2 .btn{padding:9px 15px !important;box-shadow:0 1px 2px rgba(20,29,50,.10)}
html.ui-v2 .content button:hover,html.ui-v2 .btn:hover{filter:brightness(1.045)}
html.ui-v2 .content button:active,html.ui-v2 .btn:active{transform:translateY(1px)}
html.ui-v2 .btn-red{box-shadow:none}

/* ===== 표 ===== */
html.ui-v2 table{border-collapse:separate;border-spacing:0;background:var(--bg-surface)}
html.ui-v2 th{
  background:var(--bg-subtle) !important;color:var(--text-secondary) !important;
  border-bottom:1px solid var(--border-strong) !important;
  font-size:11.5px !important;font-weight:750;letter-spacing:.01em;
  padding:10px var(--cell-px) !important;height:auto;vertical-align:middle;
}
html.ui-v2 td{
  padding:10px var(--cell-px) !important;
  border-bottom:1px solid var(--border) !important;
  color:var(--text-primary);font-size:var(--fs-table);line-height:1.42;
}
html.ui-v2 tbody tr:nth-child(even){background:#FBFCFE}
html.ui-v2 tbody tr:hover{background:#F2F6FF}
html.ui-v2 tbody tr:last-child td{border-bottom:none !important}
html.ui-v2 .table-scroll-wrap{
  border:1px solid var(--border);border-radius:14px;background:var(--bg-surface);
  box-shadow:var(--shadow-sm);overflow:auto;margin:8px 0 14px;
}
html.ui-v2 .table-scroll-wrap table{margin:0}
html.ui-v2 .table-scroll-wrap::-webkit-scrollbar{height:9px;width:9px}
html.ui-v2 .col-w-handle{background:transparent !important;border-right:2px solid rgba(83,96,118,.42);border-radius:0}
html.ui-v2 td.num,html.ui-v2 th.num,html.ui-v2 .num{font-variant-numeric:tabular-nums;text-align:right}

/* ===== 배지/상태 ===== */
html.ui-v2 .badge-green,html.ui-v2 .badge-red,html.ui-v2 .badge-warn,html.ui-v2 .badge-info,html.ui-v2 .badge-mut{
  display:inline-flex;align-items:center;gap:4px;border-radius:999px;padding:3px 9px !important;
  font-weight:700;letter-spacing:-.005em;white-space:nowrap;
}

/* ===== 하단 내비게이션 — 모바일은 가로 스크롤, 데스크톱은 콤팩트 도킹 ===== */
html.ui-v2 body{padding-bottom:104px}
html.ui-v2 .bottomnav{
  left:50%;right:auto;bottom:calc(10px + env(safe-area-inset-bottom));transform:translateX(-50%);
  width:max-content;max-width:calc(100% - 20px);
  display:flex;gap:4px;padding:6px !important;
  background:rgba(255,255,255,.94);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);
  border:1px solid rgba(199,208,220,.9);border-radius:22px;
  box-shadow:0 14px 36px rgba(20,29,50,.18);
  overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:none;
}
html.ui-v2 .bottomnav::-webkit-scrollbar{display:none}
html.ui-v2 .bottomnav a,html.ui-v2 .bottomnav button[data-submenu-trigger],html.ui-v2 .bottomnav div[onclick]{
  flex:0 0 66px !important;width:66px;min-width:66px;
  padding:7px 3px 6px !important;border-radius:15px !important;border:none !important;
  color:var(--text-secondary) !important;background:transparent;
  font-family:inherit;font-weight:650;line-height:1.15;
  scroll-snap-align:center;
}
html.ui-v2 .bottomnav a>div:first-child,html.ui-v2 .bottomnav button>div:first-child,html.ui-v2 .bottomnav div[onclick]>div:first-child{
  font-size:19px !important;line-height:1.15;margin-bottom:2px;
}
html.ui-v2 .bottomnav a:hover,html.ui-v2 .bottomnav button[data-submenu-trigger]:hover,html.ui-v2 .bottomnav div[onclick]:hover{background:var(--bg-subtle) !important;color:var(--text-primary) !important}
html.ui-v2 .bottomnav a[style*="background:#1E2761"],html.ui-v2 .bottomnav button[style*="background:#1E2761"],html.ui-v2 .bottomnav div[onclick][style*="background:#1E2761"]{
  background:linear-gradient(180deg,var(--accent),var(--accent-hover)) !important;
  color:#fff !important;box-shadow:0 6px 14px rgba(53,84,214,.28);
}
html.ui-v2 .bottomnav a[style*="background:#1E2761"]:hover,html.ui-v2 .bottomnav button[style*="background:#1E2761"]:hover,html.ui-v2 .bottomnav div[onclick][style*="background:#1E2761"]:hover{
  background:linear-gradient(180deg,var(--accent-hover),#20399F) !important;color:#fff !important;
}

/* ===== 하단 소메뉴/헤더 설정 ===== */
html.ui-v2 div[id^="submenu-"]{
  bottom:84px !important;min-width:190px !important;max-width:min(320px,calc(100vw - 28px));
  padding:6px !important;border:1px solid rgba(255,255,255,.10);border-radius:15px !important;
  background:rgba(23,30,50,.97) !important;box-shadow:0 16px 40px rgba(8,13,25,.34) !important;
  overflow-y:auto !important;max-height:min(430px,72vh);
}
html.ui-v2 div[id^="submenu-"] a{
  border-bottom:none !important;border-radius:10px !important;padding:10px 12px !important;
  color:#DCE3F0 !important;font-weight:600;
}
html.ui-v2 div[id^="submenu-"] a:hover{background:rgba(255,255,255,.10);color:#fff !important}
html.ui-v2 #submenuOverlay{background:rgba(15,23,42,.08)}
html.ui-v2 #hdrSettingsDD{
  top:56px !important;border:1px solid rgba(255,255,255,.10);border-radius:15px !important;
  background:rgba(23,30,50,.98) !important;box-shadow:0 16px 42px rgba(8,13,25,.34) !important;
  padding:5px 0 !important;
}

/* ===== 마스터 아코디언/메뉴 카드 ===== */
html.ui-v2 .accordion-group{
  border:1px solid var(--border);border-radius:16px;background:var(--bg-surface);
  box-shadow:var(--shadow-sm);overflow:hidden;margin-bottom:14px;
}
html.ui-v2 .accordion-header{
  background:var(--bg-surface);color:var(--text-primary);
  padding:15px 18px;font-size:15px;font-weight:800;letter-spacing:-.015em;
}
html.ui-v2 .accordion-header:hover{background:var(--bg-subtle)}
html.ui-v2 .accordion-header.open{border-bottom:1px solid var(--border)}
html.ui-v2 .accordion-arrow{color:var(--text-muted)}
html.ui-v2 .accordion-body.open{background:var(--bg-page);padding:14px !important}
html.ui-v2 .accordion-cards-grid{grid-template-columns:repeat(auto-fit,minmax(215px,1fr)) !important;gap:12px}
html.ui-v2 .accordion-cards-grid>a{text-decoration:none;color:inherit}
html.ui-v2 .accordion-cards-grid .card{
  height:100%;margin:0 !important;padding:18px 16px !important;border-radius:15px;
  background:linear-gradient(180deg,#fff,#FAFBFD);box-shadow:none;
}
html.ui-v2 .accordion-cards-grid .card div[style*="font-size:32px"]{font-size:29px !important;line-height:1.1}
html.ui-v2 .accordion-cards-grid .card div[style*="font-weight:bold"]{color:var(--text-primary) !important;font-size:14px}
html.ui-v2 .accordion-cards-grid .card div[style*="color:#888"]{color:var(--text-muted) !important;line-height:1.45}

/* ===== 대시보드 지표 ===== */
html.ui-v2 .dashboard-metrics{display:grid !important;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px !important}
html.ui-v2 .dashboard-metrics .card{
  position:relative;overflow:hidden;margin:0 !important;padding:18px !important;
  background:linear-gradient(180deg,#fff,#FAFBFE);
}
html.ui-v2 .dashboard-metrics .card:before{
  content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--accent);opacity:.85;
}
html.ui-v2 .dashboard-metrics .card:first-child:before{background:var(--danger)}
html.ui-v2 .dashboard-metrics .card:last-child:before{background:var(--info)}
html.ui-v2 .dashboard-metrics .card>div:first-child{font-weight:700;letter-spacing:-.005em}

/* ===== 모달/공지 팝업 ===== */
html.ui-v2 #noticePopupModal{border-radius:18px;box-shadow:var(--shadow-lg)}
html.ui-v2 #noticePopupModal button,html.ui-v2 #notifSettingsModal button{border-radius:12px !important;font-weight:700}
html.ui-v2 #noticePopupOverlay,html.ui-v2 #notifSettingsModal{backdrop-filter:blur(2px)}

/* ===== 반응형 ===== */
@media (max-width:768px){
  html.ui-v2 body{padding-bottom:98px;font-size:12.5px}
  html.ui-v2 .topbar{min-height:48px;padding:6px 9px !important;gap:8px}
  html.ui-v2 .topbar>span{font-size:13px;max-width:38vw}
  html.ui-v2 .topbar>div{overflow-x:auto;scrollbar-width:none;max-width:60vw}
  html.ui-v2 .topbar>div::-webkit-scrollbar{display:none}
  html.ui-v2 .topbar a,html.ui-v2 .topbar button{min-height:30px;padding:4px 6px !important;font-size:11px !important}
  html.ui-v2 .content{padding:12px 10px 100px}
  html.ui-v2 h2{font-size:19px}
  html.ui-v2 h3{font-size:15px}
  html.ui-v2 input[type="text"],html.ui-v2 input[type="password"],html.ui-v2 input[type="number"],
  html.ui-v2 input[type="date"],html.ui-v2 input[type="search"],html.ui-v2 input[type="tel"],
  html.ui-v2 input:not([type]),html.ui-v2 select{min-height:41px;font-size:13px !important}
  html.ui-v2 th{font-size:10px !important;padding:7px 6px !important}
  html.ui-v2 td{font-size:11px;padding:8px 6px !important}
  html.ui-v2 .bottomnav{
    bottom:calc(6px + env(safe-area-inset-bottom));max-width:calc(100% - 12px);
    padding:5px !important;border-radius:19px;gap:3px;
  }
  html.ui-v2 .bottomnav a,html.ui-v2 .bottomnav button[data-submenu-trigger],html.ui-v2 .bottomnav div[onclick]{
    flex-basis:58px !important;width:58px;min-width:58px;font-size:10px !important;border-radius:13px !important;
  }
  html.ui-v2 .bottomnav a>div:first-child,html.ui-v2 .bottomnav button>div:first-child,html.ui-v2 .bottomnav div[onclick]>div:first-child{font-size:18px !important}
  html.ui-v2 div[id^="submenu-"]{bottom:76px !important}
  html.ui-v2 .dashboard-metrics{grid-template-columns:repeat(2,minmax(0,1fr))}
  html.ui-v2 .dashboard-metrics .card:first-child{grid-column:1 / -1}
  html.ui-v2 .accordion-cards-grid{grid-template-columns:1fr !important}
  html.ui-v2 .closing-notify-grid{grid-template-columns:1fr !important}
}
@media (min-width:1200px){
  html.ui-v2 .accordion-cards-grid{grid-template-columns:repeat(auto-fit,minmax(235px,1fr)) !important}
}
"""

# ── 모드 판정 (fail-safe) ──────────────────────────────────
_MODE_OFF = "off"
_MODE_PREVIEW = "preview"
_MODE_ROLES = "roles"
_MODE_ON = "on"


def _parse_mode(raw: str):
    raw = (raw or "").strip().lower()
    if raw in ("", "off", "0", "false", "no"):
        return _MODE_OFF, set()
    if raw == "on":
        return _MODE_ON, set()
    if raw == "preview":
        return _MODE_PREVIEW, set()
    if raw.startswith("roles:"):
        roles = {r.strip() for r in raw[6:].split(",") if r.strip()}
        return _MODE_ROLES, roles
    return _MODE_OFF, set()  # 알 수 없는 값 → off


def ui_v2_enabled(user=None, cookies=None) -> bool:
    """UI v2 활성 여부. 어떤 예외든 off."""
    try:
        mode, roles = _parse_mode(os.getenv("UI_V2_MODE", "on"))
        if mode == _MODE_OFF:
            return False
        if mode == _MODE_ON:
            return True
        if mode == _MODE_PREVIEW:
            if cookies is None:
                return False
            return cookies.get("ui_v2_preview") == "1"
        if mode == _MODE_ROLES:
            if not user:
                return False
            r = user.get("role") or ""
            bt = user.get("branch_type") or ""
            return r in roles or bt in roles
    except Exception:
        return False
    return False


def ui_v2_dir(cookies=None) -> str:
    """방향: A|B. 환경변수 UI_V2_DIR 우선, preview 쿠키 ui_v2_dir로 재정의 가능."""
    try:
        d = (os.getenv("UI_V2_DIR", "a") or "a").strip().lower()
        if d not in ("a", "b"):
            d = "a"
        if cookies is not None:
            cd = (cookies.get("ui_v2_dir") or "").strip().lower()
            if cd in ("a", "b"):
                d = cd
        return d
    except Exception:
        return "a"


# Pretendard Variable 다이나믹 서브셋 @font-face (OFL 1.1)
# ui_fonts/pretendard/ 의 woff2를 /ui-fonts/ 경로로 서빙. 파일 없으면 조용히 스킵.
def _pretendard_font_css() -> str:
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        css_path = os.path.join(here, "ui_fonts", "pretendard",
                                "pretendardvariable-dynamic-subset.css")
        if not os.path.isfile(css_path):
            return ""
        with open(css_path, encoding="utf-8") as f:
            css = f.read()
        return css.replace("./woff2-dynamic-subset/",
                           "/ui-fonts/pretendard/woff2-dynamic-subset/")
    except Exception:
        return ""


_FONT_CSS = _pretendard_font_css()

# 다크 테마 토큰 (P4) — html.ui-v2[data-theme='dark'] 에서만 적용
_DARK_TOKENS = """
  --bg-page:#14161A; --bg-surface:#1C1F24; --bg-subtle:#23272E; --bg-muted:#2C3138;
  --border:#333945; --border-strong:#454C56;
  --text-primary:#EDEFF2; --text-secondary:#A8B0BA; --text-muted:#7C8590;
  --accent-soft:rgba(59,91,219,.22); --accent-text:#91A7FF;
  --ok-bg:rgba(43,138,62,.18); --ok-text:#69DB7C;
  --warn-bg:rgba(232,137,12,.16); --warn-text:#FCC419;
  --danger-bg:rgba(214,69,69,.18); --danger-text:#FF8787;
  --info-bg:rgba(25,113,194,.2); --info-text:#74C0FC;
  --shadow-sm:0 1px 2px rgba(0,0,0,.4); --shadow-md:0 4px 12px rgba(0,0,0,.5);
"""


def full_css() -> str:
    return (_FONT_CSS + "\n:root{\n" + _DIR_A + "}\n"
            "html.ui-v2[data-ui-dir='b']{\n" + _DIR_B + "}\n"
            "html.ui-v2[data-theme='dark']{\n" + _DARK_TOKENS + "}\n"
            + _CSS_BODY + _CSS_MODERN)


def css_response_body() -> str:
    return full_css()


CSS_HASH = hashlib.sha256(full_css().encode("utf-8")).hexdigest()[:10]


def inject(html_str: str, user=None, cookies=None) -> str:
    """활성 시 <html>에 클래스/속성 + <head>에 css 링크 삽입. 비활성 시 원문 반환."""
    if cookies is None:
        cookies = get_request_cookies()
    if not ui_v2_enabled(user, cookies):
        return html_str
    try:
        import re
        d = ui_v2_dir(cookies)
        theme = ui_v2_theme(cookies)
        out, n1 = re.subn(
            r"<html(?=[\s>])([^>]*)>",
            lambda m: f'<html class="ui-v2" data-ui-dir="{d}" data-theme="{theme}"' + (m.group(1) or "") + '>',
            html_str, count=1)
        out, n2 = re.subn(
            r"<head(?=[\s>])([^>]*)>",
            lambda m: '<head' + (m.group(1) or "") + f'>\n<link rel="stylesheet" href="/ui-v2.css?v={CSS_HASH}">',
            out, count=1)
        if n1 == 0 or n2 == 0:  # 패턴이 없으면 원문
            return html_str
        return out
    except Exception:
        return html_str


def ui_v2_theme(cookies=None) -> str:
    """테마: light|dark. 쿠키 ui_v2_theme 우선, 환경변수 UI_V2_THEME 보조."""
    try:
        if cookies is not None:
            t = (cookies.get("ui_v2_theme") or "").strip().lower()
            if t in ("light", "dark"):
                return t
        t = (os.getenv("UI_V2_THEME", "light") or "light").strip().lower()
        return t if t in ("light", "dark") else "light"
    except Exception:
        return "light"


def mode_kind() -> str:
    """현재 UI_V2_MODE 종류: off|preview|roles|on (판정 실패 시 off)."""
    try:
        return _parse_mode(os.getenv("UI_V2_MODE", "on"))[0]
    except Exception:
        return _MODE_OFF


def resolve_user_for_mode(request_cookies):
    """roles 모드에서만 세션→유저 조회. 그 외 모드·실패 시 None."""
    try:
        if mode_kind() != _MODE_ROLES:
            return None
        token = (request_cookies or {}).get("session_token")
        if not token:
            return None
        from auth.login import get_session
        return get_session(token)
    except Exception:
        return None


def preview_page_html(enabled: bool, mode: str) -> str:
    """/_ui-preview 상태 페이지."""
    import html as _h
    on = "켜짐" if enabled else "꺼짐"
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>UI v2 미리보기</title>
<style>body{{font-family:sans-serif;max-width:520px;margin:60px auto;padding:0 16px;line-height:1.8}}
.on{{color:#0B7285;font-weight:700}}.off{{color:#868E96}}</style></head><body>
<h2>UI v2 미리보기</h2>
<p>현재 모드(UI_V2_MODE): <b>{_h.escape(mode)}</b></p>
<p>이 브라우저의 미리보기 쿠키: <span class="{'on' if enabled else 'off'}">{on}</span></p>
<p>
<a href="/ui-preview?on=1">▶ 미리보기 켜기</a> ·
<a href="/ui-preview?off=1">■ 미리보기 끄기</a> ·
<a href="/">홈으로</a>
</p>
<p style="font-size:13px;color:#666">쿠키 ui_v2_preview=1 이고 UI_V2_MODE=preview 일 때만 적용됩니다.
방향 전환: <a href="/ui-preview?dir=a">A안</a> · <a href="/ui-preview?dir=b">B안</a> ·
테마: <a href="/ui-preview?theme=light">라이트</a> · <a href="/ui-preview?theme=dark">다크</a></p>
</body></html>"""
