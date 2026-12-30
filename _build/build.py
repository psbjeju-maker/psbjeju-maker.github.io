# -*- coding: utf-8 -*-
"""메이커앤하비 홈페이지 생성기.
행사 추가·수정은 아래 EVENTS만 고치고 실행: python _build/build.py
사진은 반드시 얼굴을 동물 스티커로 가린 것만 img/에 넣는다."""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
from PIL import Image as _Im
os.makedirs("img/t", exist_ok=True)
def thumb(f):
    # 갤러리용 600px 썸네일 + 실제 크기(자리 먼저 잡아서 사진이 뜰 때 칸이 흔들리지 않게)
    t = "img/t/" + f
    if not os.path.exists(t) or os.path.getmtime(t) < os.path.getmtime("img/" + f):
        im = _Im.open("img/" + f); im.thumbnail((600, 1200)); im.save(t, quality=74)
    w, h = _Im.open(t).size
    return "t/" + f, w, h
def gimg(f, up, i, alt=""):
    tf, w, h = thumb(f)
    ld = ' fetchpriority="high"' if i < 4 else (' loading="eager"' if i < 10 else ' loading="lazy"')
    return f'<img src="{up}img/{tf}" width="{w}" height="{h}" style="aspect-ratio:{w}/{h}" alt="{alt}" decoding="async"{ld}>'

MH_IG = "https://www.instagram.com/makernhobby/"
PS_IG = "https://www.instagram.com/psbjeju/"
PS_X = "https://x.com/psbjeju"
PS_BLOG = "https://blog.naver.com/touyo555"
MAIL = "Makernhobby@gmail.com"
KAKAO = "https://open.kakao.com/o/sIYvpLqb"
DM = "https://ig.me/m/psbjeju"  # DM 문의는 전부 박서방 제주지점으로

CATS = [("fest", "페스티벌"), ("orchard", "과수원피스"), ("santa", "산타왔수다"), ("tamna", "탐라문화제"), ("culture", "문화예술축제"), ("letsrun", "렛츠런파크"), ("youth", "청소년의 달"), ("market", "플리마켓")]
CAT_NAME = dict(CATS)
CAT_COLOR = {k: "#24163a" for k, _ in CATS}

# 행사 데이터 (최신 순). img: 대표 사진, poster=True면 포스터를 통째로 보여 줌, photos: 상세 페이지 사진
EVENTS = [
 dict(slug="santa-2026", cat="santa", year=2026, title="산타왔수다", date="2026.12.12 - 13", place="중문 컨벤션 제2센터", scale="이틀",
      img="santa02.webp", photos=["santa01.webp", "santa02.webp", "santa08.webp", "santa10.webp", "santa12.webp", "attend_santa26.webp"],
      lead="크리스마스에 코스어들이 한자리에 모인 이틀. 무대, 랜덤플레이댄스, 퍼레이드까지 쉬지 않고 달렸어요.",
      points=["코스프레 퍼레이드", "무대 공연·랜덤플레이댄스", "코스어 출석표 53명", "요원 찾기 미니게임", "피규어·굿즈 플리마켓"]),
 dict(slug="orchard-2026", cat="orchard", year=2026, title="할로윈 과수원피스", date="2026.10.31", place="제주 과수원", scale="12팀 · 380명",
      img="op26_002.webp", photos=["op26_002.webp"],
      lead="과수원 하나를 통째로 보물섬으로 만든 할로윈 행사. 제3회 원피스 스탬피드를 메이커앤하비가 단독으로 기획했어요.",
      points=["폰 레이더로 찾는 황금 귤 보물찾기", "할로윈 코스프레", "피규어 플리마켓", "귤 자르기 랭킹전"]),
 dict(slug="tamna-2026", cat="tamna", year=2026, title="제65회 탐라문화제 부스", date="2026.10.17 - 21", place="탐라문화제 행사장", scale="5일 · 매일 13 - 22시",
      img="tamla_019.webp", poster="poster_tamna2026.webp", photos=["tamla_019.webp", "poster_tamna2026.webp"],
      lead="제주 신화 속 여섯 신을 코스어로 만나는 '도채비의 보물찾기'. 5일 내내 부스를 열었어요.",
      points=["설문대할망·도채비·영등할망 등 여섯 신 찾기", "가위바위보·윷놀이·오타쿠 퀴즈", "애니송 퀴즈 노래방·랜덤플레이댄스", "폰으로 하는 디지털 쿠지"]),
 dict(slug="festival-2026", cat="fest", year=2026, title="메이커앤하비 페스티벌 3회", date="2026.06.6 - 7", place="사라봉다목적체육관", scale="60팀 · 75부스 · 1,380명",
      img="fest26b_039.webp", photos=["fest26b_039.webp", "fest26b_012.webp", "fest26b_008.webp"],
      lead="지금까지 중 가장 컸던 페스티벌. 이틀 동안 1,380명이 다녀갔어요.",
      points=["코스프레 무대·랜덤플레이댄스", "피규어·굿즈 플리마켓", "프라모델·피규어 전시", "2차 창작 작가 부스"]),
 dict(slug="culture-2026", cat="culture", year=2026, title="문화예술축제 코스프레 체험", date="2026.06.13", place="제주", scale="코스프레 체험 부스",
      img="", photos=[], lead="축제 안에 코스프레 체험부스를 열었어요.", points=["코스프레 체험", "코스어와 사진 찍기"]),
 dict(slug="letsrun-2026", cat="letsrun", year=2026, title="렛츠런파크 반려견축제", date="2026.05.17", place="렛츠런파크 제주", scale="야외 부스",
      img="", photos=[], lead="반려견축제에 피규어 플리마켓과 코스프레 체험으로 함께했어요.", points=["피규어 플리마켓", "코스프레 체험"]),
 dict(slug="flea-2026", cat="market", year=2026, title="박서방 × 메이커앤하비 플리마켓", extra=True, date="2026.03 - 12", place="박서방 제주지점 (노형동)", scale="올해만 열세 번 넘게",
      img="", photos=[],
      lead="올해부터는 박서방과 메이커앤하비가 같이 여는 플리마켓이에요. 큰 행사 사이사이에 매장에서 피규어, 굿즈, 프라모델, 만화책까지 주제를 바꿔 가며 계속 열었어요.",
      points=["3 - 5월 매주 토요일 플리마켓", "5.2 - 3 · 9.5 - 6 · 11.7 - 8 피규어·굿즈", "5.23 · 6.27 - 28 · 9.26 - 27 프라모델·건프라", "7월 여름 플리마켓, 매시간 피규어 무료 나눔", "10.18 · 10.21 · 11.7 - 8 · 12.5 플리마켓"]),
 dict(slug="festival-2025", cat="fest", year=2025, title="메이커앤하비 페스티벌 2회", date="2025.12.6 - 7", place="사라봉다목적체육관", scale="48팀 · 58부스 · 850명",
      img="fest25_036.webp", poster="poster_fest2025.webp", photos=["fest25_036.webp", "poster_fest2025.webp"],
      lead="처음으로 이틀 동안 연 페스티벌. 모두의 노래 스테이지, 모두의 댄스 스테이지를 열었어요.",
      points=["모두의 노래 스테이지", "모두의 댄스 스테이지", "셀러·전시 부스 확장", "코스프레"]),
 dict(slug="orchard-2025", cat="orchard", year=2025, title="과수원피스 2회", date="2025.11.1", place="제주 과수원", scale="30팀 · 400명",
      img="op25_003.webp", photos=["op25_003.webp"],
      lead="제2회 원피스 스탬피드. 메이커앤하비는 '캡슐가챠 낚시' 부스로 함께했어요.", points=["캡슐가챠 낚시", "서브컬처 플리마켓", "코스프레"]),
 dict(slug="market-2025", cat="market", year=2025, title="메이커앤하비 마켓", extra=True, date="2025.03 - 07", place="팹랩제주", scale="네 차례",
      img="poster_market2025.webp", photos=["poster_market2025.webp", "fest24_048.webp"],
      lead="박서방과 같이 열기 전, 2025년에 메이커앤하비가 먼저 열던 마켓. 메이커와 취미러가 만나는 자리였어요. 6월과 7월에는 '이세계 플리마켓'으로 퀘스트를 깨며 굿즈를 모았어요.",
      points=["3.8 첫 메이커앤하비마켓", "4.12 박서방 낚시터", "6.14 이세계 플리마켓", "7.12 이세계 플리마켓"]),
 dict(slug="youth-2025", cat="youth", year=2025, title="청소년의 달 기념행사", date="2025.05.17", place="제주", scale="대회·체험",
      img="", photos=[], lead="청소년의 달 행사에서 e스포츠 챌린지와 게임 캐릭터 코스프레 대회를 함께했어요.", points=["e스포츠 챌린지", "게임 캐릭터 코스프레 대회"]),
 dict(slug="orchard-2024", cat="orchard", year=2024, title="과수원피스 1회", date="2024.11.3", place="제주 과수원", scale="13팀 · 250명",
      img="poster_orchard2024.webp", poster="poster_orchard2024.webp", photos=["poster_orchard2024.webp"],
      lead="과수원에서 연 첫 서브컬처 행사, 원피스 스탬피드.", points=["감귤따기 체험", "과수원 그리기", "코스어와 포토타임", "서브컬처 플리마켓"]),
 dict(slug="festival-2024", cat="fest", year=2024, title="메이커앤하비 페스티벌 1회", date="2024.08.18", place="사라봉다목적체육관", scale="36팀 · 42부스 · 600명",
      img="fest24_092.webp", poster="poster_fest2024.webp", photos=["fest24_092.webp", "poster_fest2024.webp"],
      lead="모든 게 시작된 날. 하루에 600명이 왔어요.", points=["피규어·프라모델 전시", "2차 창작 부스", "메이커 체험"]),
]

GALLERY = [  # (파일, 설명, 분류)
 ("santa02.webp", "산타왔수다 2026", "santa"), ("santa08.webp", "산타왔수다 퍼레이드", "santa"), ("santa10.webp", "산타왔수다 랜덤플레이댄스", "santa"),
 ("santa12.webp", "산타왔수다", "santa"), ("attend_santa26.webp", "산타왔수다 코스어 명단 53명", "santa"), ("santa01.webp", "산타왔수다 단체 사진", "santa"),
 ("fest26b_039.webp", "페스티벌 2026 포토존", "fest"), ("fest26b_012.webp", "페스티벌 2026 플리마켓", "fest"), ("fest26b_008.webp", "페스티벌 2026 전시", "fest"),
 ("tamla_019.webp", "탐라문화제 2026 랜플", "tamna"), ("poster_tamna2026.webp", "탐라문화제 2026 안내", "tamna"),
 ("op26_002.webp", "할로윈 과수원피스", "orchard"), ("op25_003.webp", "과수원피스 2025", "orchard"), ("poster_orchard2024.webp", "과수원피스 1회 포스터", "orchard"),
 ("fest25_036.webp", "페스티벌 2025 무대", "fest"), ("poster_fest2025.webp", "페스티벌 2025 포스터", "fest"),
 ("fest24_092.webp", "페스티벌 2024 전시", "fest"), ("fest24_048.webp", "작품 전시", "fest"), ("poster_fest2024.webp", "페스티벌 2024 포스터", "fest"),
 ("poster_market2025.webp", "메이커앤하비마켓", "market"), ("game_w.webp", "귤 자르기 랭킹전", "orchard"),
]

# D:\행사 원본에서 골라 얼굴을 가린 사진 (파일 이름 앞부분 → 행사)
import os as _os
_PREFIX = {"letsrun": "letsrun-2026", "culture": "culture-2026", "youth": "youth-2025", "flea": "flea-2026",
           "tamna26": "tamna-2026", "market25": "market-2025", "santa26": "santa-2026",
           "fest24": "festival-2024", "fest25": "festival-2025", "fest26": "festival-2026",
           "orch24": "orchard-2024", "orch25": "orchard-2025", "orch26": "orchard-2026"}
_COVER = {"letsrun-2026": "letsrun_16.webp", "culture-2026": "culture_01.webp", "youth-2025": "youth_06.webp", "flea-2026": "flea_05.webp"}
_BY = {v["slug"]: v for v in EVENTS}
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "img")
for _f in sorted(_os.listdir(_IMG)):
    _k = _f.rsplit("_", 1)[0]
    if _k in _PREFIX and _f.endswith(".webp") and len(_f.rsplit("_", 1)[1]) in (7, 8) and _f.rsplit("_", 1)[1][:2].isdigit():
        _v = _BY[_PREFIX[_k]]
        if _f not in _v["photos"]:
            _v["photos"].append(_f)
            GALLERY.append((_f, _v["title"], _v["cat"]))
for _s, _c in _COVER.items():
    if not _BY[_s]["img"]:
        _BY[_s]["img"] = _c

NAV = [("index.html", "홈"), ("events.html", "행사"), ("gallery.html", "갤러리"), ("join.html", "참여하기"), ("about.html", "소개")]
ICON = {
 "index.html": '<path d="M3 11 12 4l9 7v8a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 "events.html": '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "gallery.html": '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
 "join.html": '<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/>',
 "about.html": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
}
e = html.escape

import time as _t
_VER = _t.strftime('%m%d%H%M')
PREF = ""
# 움직이는 캐릭터: 화면이 다 뜬 뒤에 불러온다(_공용/캐릭터_라이브/build.py가 만듦)
LIVE = f'<script>addEventListener("load",function(){{if(!matchMedia("(prefers-reduced-motion: reduce)").matches){{var s=document.createElement("script");s.src="assets/live.js?v={_VER}";document.body.appendChild(s)}}}})</script>'
def page(path, title, body, desc="제주 코스프레·서브컬처 행사팀 메이커앤하비", auto_pop=False):
    depth = path.count("/")
    up = "../" * depth
    cur = path if depth == 0 else "events.html"
    gnb = "".join(f'<a href="{up}{h}"{" aria-current=page" if h == cur else ""}>{n}</a>' for h, n in NAV)
    tab = "".join(f'<a href="{up}{h}"{" aria-current=page" if h == cur else ""}><svg viewBox="0 0 24 24">{ICON[h]}</svg>{n}</a>' for h, n in NAV)
    body = body.replace("{up}", up)
    return f'''<!DOCTYPE html>
<html lang="ko" class="js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#fff6f9">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://psbjeju-maker.github.io/img/fest26b_039.webp">
<link rel="icon" href="{up}img/logo.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">
<link rel="stylesheet" href="{up}assets/site.css?v={_VER}">
{PREF.replace("{up}", up) if path != "gallery.html" else ""}</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<div id="bar"></div>
<header class="hd"><div class="wrap">
  <a class="brand" href="{up}index.html"><i><img src="{up}img/logo.png" alt=""></i>메이커앤하비</a>
  <nav class="gnb" aria-label="주 메뉴">{gnb}</nav>
  <a class="cta" href="{DM}" target="_blank" rel="noopener">사진 보내기</a>
</div></header>
<nav class="tab" aria-label="메뉴">{tab}</nav>
<main id="main">
{body}
</main>
<footer class="ft"><div class="wrap">
  <div><img src="{up}img/logo.png" alt="Maker&amp;Hobby"><p>제주 코스프레·서브컬처 행사팀 메이커앤하비</p><p>운영 거점 박서방 제주지점 · 제주시 노형동 월랑로 59, 4층</p></div>
  <div><h4>메이커앤하비</h4><a href="{MH_IG}" target="_blank" rel="noopener">인스타그램 @makernhobby</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{up}join.html">부스·협업 문의</a><a href="{up}rule.html">행사 참여 제한 안내</a></div>
  <div><h4>박서방 제주지점</h4><a href="{PS_IG}" target="_blank" rel="noopener">인스타그램 @psbjeju</a><a href="{PS_X}" target="_blank" rel="noopener">X @psbjeju</a><a href="{PS_BLOG}" target="_blank" rel="noopener">네이버 블로그</a><a href="tel:064-742-0083">064-742-0083</a></div>
  <div class="cp">© Maker &amp; Hobby · Jeju</div>
</div></footer>
{popup(up) if auto_pop else ""}
<script src="{up}assets/site.js?v={_VER}"></script>{LIVE if auto_pop else ""}
</body>
</html>'''

# 참여 제한 안내(2026-12-29 사장님 확정 문구, 시안 9). 특정인 이름·계정은 넣지 않는다.
RULE_LEAD = "SNS 논란이나 신고, DM 제보 등으로 문제가 제기된 경우 내부 검토 후 행사 참여를 제한할 수 있습니다."
RULE_WHY = ["성희롱, 원치 않는 신체 접촉", "동의를 받지 않은 도촬 및 불법 촬영", "SNS상 사진 무단 게시", "스토킹 행위", "타인에 대한 협박 및 폭행", "이 외에 타인에게 피해를 주는 행동"]
_why = "".join(f"<li>{x}</li>" for x in RULE_WHY)

def popup(up):
    return f'''<div class="pop" role="dialog" aria-modal="true" aria-labelledby="popt" data-auto>
  <div class="pbox" tabindex="-1">
    <button class="x" type="button" data-close aria-label="닫기">×</button>
    <h3 class="t" id="popt">행사 참여 제한 안내</h3>
    <p>{RULE_LEAD.replace("등으로 ", "등으로<br>").replace("검토 후 ", "검토 후<br>")}</p>
    <ul>{_why}</ul>
    <a class="pbtn" href="{up}rule.html">전체 내용 보기</a>
    <div class="bot"><button type="button" data-today>오늘 그만 보기</button><button type="button" data-close>닫기</button></div>
  </div>
</div>'''

rule_pg = f'''
<section class="ph-head"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> / 안내</div>
  <h1 class="t">행사 참여 <em class="hl">제한 안내</em></h1>
  <p class="sub bal">{RULE_LEAD}</p>
</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="rule">
  <h2 class="t">대상</h2><p>행사에 참여하는 모든 사람</p>
  <h2 class="t">참여 제한 사유</h2><ul>{_why}</ul>
  <p><b>행사장 밖이나 SNS, DM에서의 행동도 검토합니다.</b></p>
  <p class="soft">촬영 규칙을 몰라 실수한 경우 먼저 안내해 드립니다.</p>
  <h2 class="t">처리 순서</h2><ol><li>신고·제보 접수</li><li>내부 검토</li><li>참여 제한 여부 결정</li></ol>
  <p>참여 제한은 당사자에게 따로 안내하지 않습니다. 참여가 제한된 분은 행사 신청과 입장이 거절되며, 입장 후 확인될 경우 퇴장 조치합니다.</p>
</div></div></section>
'''

def ev_card(v, up="{up}", lazy=True):
    c = CAT_COLOR[v["cat"]]
    ph = f'<img src="{up}img/{v["img"]}" alt=""{" loading=lazy" if lazy else ""}>' if v["img"] else f'<div class="ty"><small>{e(CAT_NAME[v["cat"]])}</small>{v["year"]}</div>'
    return f'''<a class="ev" href="{up}events/{v["slug"]}.html" data-cat="{v["cat"]}" data-y="{"extra" if v.get("extra") else v["year"]}" style="--c:{c}">
  <div class="ph">{ph}<span class="yr">{e(CAT_NAME[v["cat"]])}</span></div>
  <div class="bd"><h3 class="t">{e(v["title"])}</h3><div class="meta">{e(v["date"])} · {e(v["place"])}</div><div class="meta">{e(v["scale"])}</div><span class="go">자세히 보기</span></div>
</a>'''

SNS = f'''<div class="sns" data-rv="kids">
  <div class="sn mh"><div class="who"><i><img src="{{up}}img/logo.png" alt=""></i><div><h3 class="t">메이커앤하비</h3><div class="id">@makernhobby</div></div></div>
    <p>행사 공지, 부스·무대 모집, 행사 사진은 여기서 제일 먼저 올라와요.</p>
    <div class="row"><a href="{MH_IG}" target="_blank" rel="noopener">메이커앤하비 인스타 바로 가기</a><a href="{DM}" target="_blank" rel="noopener">DM 문의 (박서방)</a></div></div>
  <div class="sn ps"><div class="who"><i><img src="{{up}}img/mascot.webp" alt=""></i><div><h3 class="t">박서방 제주지점</h3><div class="id">@psbjeju · 운영 거점 매장</div></div></div>
    <p>피규어·굿즈·만화책 입고 소식과 매장 플리마켓은 박서방 제주지점에서 알려요.</p>
    <div class="row"><a href="{PS_IG}" target="_blank" rel="noopener">박서방 인스타 바로 가기</a><a href="{PS_BLOG}" target="_blank" rel="noopener">블로그</a></div></div>
</div>'''

# ---------- 홈 ----------
deck_imgs = [("fest26b_039.webp", "페스티벌 2026"), ("santa02.webp", "산타왔수다 2026"), ("tamla_019.webp", "탐라문화제 랜플"), ("fest25_036.webp", "페스티벌 2025 무대"), ("op26_002.webp", "할로윈 과수원피스")]
deck = "".join(f'<figure class="cd"><img src="img/{f}" alt="{e(c)}"{"" if i == 0 else " loading=lazy"}><figcaption>{e(c)}</figcaption></figure>' for i, (f, c) in enumerate(deck_imgs))
dots = "".join("<i></i>" for _ in deck_imgs)
series = [("festival-2026", "fest26b_039.webp", "매년 여는 메인 축제", "메이커앤하비 페스티벌", "무대도 보고, 랜플도 뛰고, 플리마켓도 구경하고"),
          ("orchard-2026", "op26_002.webp", "과수원이 보물섬으로", "과수원피스", "귤밭에서 폰 레이더 켜고 황금 귤 찾기"),
          ("santa-2026", "santa02.webp", "크리스마스 코스프레", "산타왔수다", "산타도 오고 코스어도 오고, 이틀 내내 무대랑 랜플"),
          ("tamna-2026", "tamla_019.webp", "제주 신화 코스프레", "탐라문화제 부스", "제주 신화 여섯 신을 코스어로 찾고, 디지털 쿠지까지")]
rail = "".join(f'<a class="sr" href="events/{s}.html"><img src="img/{i}" alt="" loading="lazy"><div class="in"><div class="n">{e(n)}</div><h3 class="t">{e(t)}</h3><p>{e(p)}</p></div></a>' for s, i, n, t, p in series)
recent = "".join(ev_card(v) for v in [x for x in EVENTS if not x.get("extra")][:6])
marq = "".join(f"<b class=t>{x}</b>" for x in ["MAKER &amp; HOBBY FESTIVAL", "산타왔수다", "과수원피스", "탐라문화제", "메이커앤하비마켓", "랜덤플레이댄스", "코스프레"] * 2)

home = f'''
<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow up" style="--d:.05s">제주 코스프레·서브컬처 행사팀</span>
    <h1 class="t"><span class="ln up" style="--d:.12s"><em class="hl">제주</em>에서 <em class="hl">덕질</em>할 사람,</span><span class="ln up" style="--d:.24s">여기 모여</span></h1>
    <p class="lead up" style="--d:.38s">코스프레부터 랜플, 피규어 플리마켓까지.<br>좋아하는 거 같이 즐겨요.</p>
    <div class="acts up" style="--d:.5s"><a class="btn pk" href="events.html">행사 보러 가기</a><a class="btn ln" href="join.html">참여·부스 신청</a></div>
  </div>
  <div class="deck" aria-label="행사 사진, 누르거나 넘기면 다음 사진">{deck}<div class="dots">{dots}</div><div class="mascot" data-live><img src="img/mascot.webp" width="479" height="1100" alt="메이커앤하비 캐릭터"></div></div>
</div></section>

<div class="marq" aria-hidden="true"><div>{marq}</div></div>

<section class="sec tight"><div class="wrap">
  <div class="next" data-rv>
    <div class="badge">NEXT<b>2027</b></div>
    <div><h3 class="t">다음 행사 준비 중</h3><p>일정 나오면 박서방 제주지점·메이커앤하비 인스타에 제일 먼저 올려요.</p></div>
    <div class="nb"><a class="btn pk" href="{PS_IG}" target="_blank" rel="noopener">박서방 인스타</a><a class="btn ln" href="{MH_IG}" target="_blank" rel="noopener">메이커앤하비 인스타</a></div>
  </div>
</div></section>

<section class="sec tight"><div class="wrap">
  <div class="quick" data-rv="kids">
    <a class="qt a" href="events.html"><b>행사<br>모아 보기</b><span>2024년부터 지금까지</span></a>
    <a class="qt b" href="gallery.html"><b>사진<br>갤러리</b><span>그날의 현장 그대로</span></a>
    <a class="qt c" href="join.html"><b>부스·무대<br>참여하기</b><span>셀러·코스어·협업</span></a>
    <a class="qt d" href="{DM}" target="_blank" rel="noopener"><b>내 사진<br>보내기</b><span>인스타에 같이 자랑해요</span></a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head-row" data-rv><div><span class="eyebrow">SIGNATURE</span><h2 class="h2 t">우리가 <em class="hl">벌인 일들</em></h2><p class="sub">옆으로 넘겨 보세요.</p></div><a class="more" href="events.html">전체 행사</a></div>
  <div class="rail" data-rv="kids">{rail}</div>
</div></section>

<section class="sec tight"><div class="wrap">
  <div class="head-row" data-rv><div><span class="eyebrow">NUMBERS</span><h2 class="h2 t">얼마나 <em class="hl">놀러 왔냐면</em></h2></div></div>
  <div class="stats" data-rv="kids">
    <div class="st"><b data-n="600" data-s="명">600명</b><span>페스티벌 1회 · 하루</span></div>
    <div class="st"><b data-n="850" data-s="명">850명</b><span>페스티벌 2회 · 이틀</span></div>
    <div class="st k"><b data-n="1380" data-s="명">1,380명</b><span>페스티벌 3회 · 이틀</span></div>
    <div class="st"><b data-n="75" data-s="부스">75부스</b><span>1회 42부스에서 두 배 가까이</span></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head-row" data-rv><div><span class="eyebrow">RECENT</span><h2 class="h2 t">최근엔 이렇게 <em class="hl">놀았어요</em></h2></div><a class="more" href="events.html">더 보기</a></div>
  <div class="grid" data-rv="kids">{recent}</div>
</div></section>

<section class="sec tight"><div class="wrap">
  <div class="head-row" data-rv><div><span class="eyebrow">FOLLOW</span><h2 class="h2 t">소식은 <em class="hl">여기서</em> 챙겨봐</h2><p class="sub">행사 소식은 메이커앤하비, 매장·굿즈 소식은 박서방 제주지점이에요.</p></div></div>
  {SNS}
</div></section>
'''

# ---------- 행사 목록 ----------
flt = '<button type="button" data-v="all" aria-pressed="true">전체</button>' + "".join(f'<button type="button" data-v="{k}" aria-pressed="false">{n}</button>' for k, n in CATS)
lst = ""
for y in (2026, 2025, 2024):
    lst += f'<h2 class="yrh t" data-y="{y}">{y}</h2>' + "".join(ev_card(v) for v in EVENTS if v["year"] == y and not v.get("extra"))
lst += '<h2 class="yrh t" data-y="extra">번외 · 사이사이 열린 플리마켓</h2>' + "".join(ev_card(v) for v in EVENTS if v.get("extra"))
events_pg = f'''
<section class="ph-head"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> / 행사</div>
  <h1 class="t">지금까지 <em class="hl">한 행사</em></h1>
  <p class="sub">2024년 첫 페스티벌부터 지금까지. 행사를 누르면 자세히 볼 수 있어요.</p>
</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">
  <div class="filters" data-for="#evlist">{flt}</div>
  <div class="grid" id="evlist">{lst}</div>
</div></section>
'''

# ---------- 갤러리 ----------
gflt = '<button type="button" data-v="all" aria-pressed="true">전체</button>' + "".join(f'<button type="button" data-v="{k}" aria-pressed="false">{n}</button>' for k, n in CATS if any(v["cat"] == k and v["photos"] for v in EVENTS))
albums = "".join(f'''<a class="ev al" href="#{v["slug"]}" data-album="{v["slug"]}" data-cat="{v["cat"]}" style="--c:#24163a">
  <div class="ph"><img src="img/{thumb(v["img"])[0]}" alt="" loading="lazy"><span class="yr">{e(CAT_NAME[v["cat"]])}</span></div>
  <div class="bd"><h3 class="t">{e(v["title"])}</h3><div class="meta">{e(v["date"])}</div><div class="meta">사진 {len(v["photos"])}장</div><span class="go">사진 보기</span></div></a>''' for v in EVENTS if v["photos"] and v["img"])
def _alb(v):
    figs = "".join(f'<figure class="gi" data-full="img/{f}" data-cap="{e(v["title"])}"><img data-src="img/{thumb(f)[0]}" width="{thumb(f)[1]}" height="{thumb(f)[2]}" style="aspect-ratio:{thumb(f)[1]}/{thumb(f)[2]}" alt="{e(v["title"])}" decoding="async"></figure>' for f in v["photos"])
    return f'<div class="alb" data-alb="{v["slug"]}" hidden><div class="alb-h"><button type="button" class="alb-back">← 앨범 목록</button><h2 class="t">{e(v["title"])}</h2><p class="meta">{e(v["date"])} · 사진 {len(v["photos"])}장</p></div><div class="gal">{figs}</div></div>'
alb_secs = "".join(_alb(v) for v in EVENTS if v["photos"] and v["img"])
PREF = ""
gallery_pg = f'''
<section class="ph-head"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> / 갤러리</div>
  <h1 class="t">현장 <em class="hl">사진첩</em></h1>
  <p class="sub">행사를 고르면 그 행사 사진만 열려요. 사진을 누르면 크게 보여요.</p>
</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">
  <div id="albview"><div class="filters" data-for="#albums">{gflt}</div>
  <div class="grid" id="albums">{albums}</div></div>
  {alb_secs}
  <div class="next" style="margin-top:30px" data-rv><div class="badge">YOUR<b>PIC</b></div><div><h3 class="t">내 사진도 올려 주세요</h3><p>보내 주신 사진은 인스타에 소개해요.</p></div><a class="btn pk" href="{DM}" target="_blank" rel="noopener">사진 보내기</a></div>
</div></section>
<div class="lb" role="dialog" aria-label="사진 크게 보기"><button class="x" aria-label="닫기">×</button><button class="pv" aria-label="이전">‹</button><img alt=""><button class="nx" aria-label="다음">›</button><p></p></div>
'''

# ---------- 참여하기 ----------
# 모집을 열 때 RECRUIT에 값을 넣으면 "지금 모집 중"으로 크게 바뀐다. None이면 "지금은 모집 전".
# 예: RECRUIT = dict(event="메이커앤하비 페스티벌 4회", until="2027.05.10까지", link="https://forms.gle/...", what="셀러·작가, 무대, 코스어")
RECRUIT = None
_ask = f'<p class="ask">문의는 <a href="{DM}" target="_blank" rel="noopener">인스타 DM</a> · <a href="{KAKAO}" target="_blank" rel="noopener">오픈 카톡</a>으로 받아요</p>'
if RECRUIT:
    _big = f'''<div class="recruit on" data-rv><span class="rlabel">지금 모집 중</span>
    <h2 class="t">{e(RECRUIT["event"])}</h2><p>{e(RECRUIT["what"])} 모집 · {e(RECRUIT["until"])}</p>
    <a class="btn pk big" href="{RECRUIT["link"]}" target="_blank" rel="noopener">지금 신청하기</a></div>'''
    _chip = '<span class="chip open">모집 중</span>'
else:
    _big = '''<div class="recruit" data-rv>
    <h2 class="t">지금은 <em>모집 전</em></h2><p>모집이 시작되면 박서방 제주지점·메이커앤하비 인스타에 공지해요.</p></div>'''
    _chip = '<span class="chip wait">모집 전</span>'
def _jc(tag, title, desc, items, chip=True, ask=None):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'''<div class="jc"><div class="chips"><span class="chip tag">{tag}</span>{_chip if chip else ""}</div><h3 class="t">{title}</h3><p>{desc}</p>
      <ul>{li}</ul>{ask or _ask}</div>'''
join_pg = f'''
<section class="ph-head"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> / 참여하기</div>
  {_big}
  <h1 class="t" style="margin-top:34px">행사 때 <em class="hl">이런 분들</em>을 모아요</h1>
</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">
  <div class="joins" data-rv="kids">
    {_jc("셀러·작가", "부스 참가", "피규어·굿즈 플리마켓, 2차 창작, 전시, 체험 부스를 모아요.", ["피규어·굿즈 플리마켓 셀러", "2차 창작 일러스트·굿즈 작가", "피규어·건프라·디오라마 전시", "체험 부스"])}
    {_jc("무대·랜플", "무대 참가", "노래·댄스 무대와 랜덤플레이댄스 신청곡을 받아요.", ["노래·댄스 무대 참가자", "랜덤플레이댄스 신청곡", "코스프레 퍼레이드"])}
    {_jc("협업·제휴", "행사 협업", "축제 안에 코스프레·퀴즈·노래방·디지털 쿠지 부스를 통째로 운영하고, 셀러와 작가를 연결해요.", ["공동 부스·콘텐츠 운영", "IP·브랜드 제휴 (쿠지·한정 굿즈·포토존)", "지역 축제 연계"], chip=False,
         ask=f'<p class="ask">협업 문의는 <a href="mailto:{MAIL}?subject=%ED%98%91%EC%97%85%20%EB%AC%B8%EC%9D%98">메일</a> · <a href="{KAKAO}" target="_blank" rel="noopener">오픈 카톡</a>으로 받아요</p>')}
  </div>
  <div class="attend" data-rv>
    <div class="at-txt"><span class="eyebrow">COSPLAYER</span><h2 class="h2 t">코스어 <em class="hl">출석표</em></h2>
      <p>행사 때마다 인스타에 코스어 출석표를 올려요. 그날 할 코스를 댓글로 남기면 출석 완료!</p>
      <ol><li>인스타에 올라온 출석표 글 찾기</li><li>댓글에 <b>작품명 - 캐릭터명</b> 남기기</li><li>행사 전에 출석한 캐릭터를 모아 명단으로 올려요</li></ol>
      <p class="ask">출석은 신청이 아니라서 누구나 편하게 남기면 돼요.</p></div>
    <div class="at-img"><a href="img/attend_how.webp" target="_blank"><img src="img/attend_how.webp" alt="코스어 출석표 댓글로 출석" loading="lazy"></a><a href="img/attend_santa26.webp" target="_blank"><img src="img/attend_santa26.webp" alt="산타왔수다 2026 코스어 명단 53명" loading="lazy"></a></div>
  </div>
  <div class="next" style="margin-top:22px" data-rv><div class="badge">PHOTO<b>DM</b></div><div><h3 class="t">행사 사진 보내기</h3><p>찍은 사진을 보내 주시면 인스타에 소개해요.</p></div><a class="btn pk" href="{DM}" target="_blank" rel="noopener">사진 보내기</a></div>
</div></section>
'''

# ---------- 소개 ----------
tl = "".join(f'<li><small>{e(v["date"])}</small><b>{e(v["title"])}</b><span>{e(v["scale"])}</span></li>' for v in reversed([x for x in EVENTS if x["cat"] in ("fest", "orchard", "santa", "tamna")]))
about_pg = f'''
<section class="ph-head"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> / 소개</div>
  <h1 class="t">좋아하는 거<br>같이 하려고 <em class="hl">모였어요</em></h1>
</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap about">
  <div class="ph" data-rv><img src="img/fest26b_039.webp" alt="메이커앤하비 페스티벌 포토존"></div>
  <div data-rv>
    <p>메이커앤하비는 제주에서 피규어, 건프라, 코스프레, 2차 창작을 좋아하는 사람들이 한곳에 모이는 행사를 직접 기획하고 운영하는 팀이에요.</p>
    <p>셀러를 모으고, 코스어와 작가를 섭외하고, 현장 게임과 웹앱까지 직접 만들어서 행사를 돌려요.</p>
    <p>운영 거점은 제주시 노형동의 취미 매장 박서방 제주지점이에요.</p>
  </div>
</div></section>
<section class="sec tight"><div class="wrap">
  <div class="head-row" data-rv><div><span class="eyebrow">NETWORK</span><h2 class="h2 t">함께하는 <em class="hl">사람들</em></h2></div></div>
  <div class="net" data-rv="kids">
    <div><b>15~20팀</b><span>피규어·굿즈 플리마켓 셀러</span></div><div><b>10~20팀</b><span>2차 창작 작가</span></div><div><b>6~10팀</b><span>전시 작가</span></div>
    <div><b>5~10팀</b><span>체험 부스</span></div><div><b>10명</b><span>전문 코스어</span></div><div><b>약 50명</b><span>참여 코스어</span></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="head-row" data-rv><div><span class="eyebrow">HISTORY</span><h2 class="h2 t">걸어온 <em class="hl">길</em></h2></div><a class="more" href="events.html">전체 행사</a></div>
  <ul class="tl" data-rv="kids">{tl}</ul>
</div></section>
<section class="sec tight"><div class="wrap">{SNS}</div></section>
'''

def detail(v, i):
    c = CAT_COLOR[v["cat"]]
    if v.get("poster") and not v["img"].startswith("poster") and False:
        pass
    if v["img"]:
        hero = f'<div class="dt-hero" style="--c:{c}"><img src="../img/{v["img"]}" alt="{e(v["title"])}"><div class="ov"></div></div>'
    else:
        hero = f'<div class="dt-hero" style="--c:{c}"><div class="ty">{e(v["title"])}</div></div>'
    pts = "".join(f"<li>{e(p)}</li>" for p in v["points"])
    ph = ""
    if v["photos"]:
        ph = '<h2 class="h2 t" style="font-size:28px;margin-top:40px">현장 <em class="hl">사진</em></h2><div class="gal">' + "".join(
            f'<figure class="gi" data-cat="{v["cat"]}" data-full="../img/{f}" data-cap="{e(v["title"])}">{gimg(f, "../", j)}</figure>' for j, f in enumerate(v["photos"])) + "</div>"
    prev = EVENTS[i - 1] if i > 0 else None
    nxt = EVENTS[i + 1] if i + 1 < len(EVENTS) else None
    pager = '<div class="pager">' + (f'<a href="{prev["slug"]}.html"><small>최근 행사</small><b>{e(prev["title"])}</b></a>' if prev else "<span></span>") + (f'<a href="{nxt["slug"]}.html"><small>이전 행사</small><b>{e(nxt["title"])}</b></a>' if nxt else "<span></span>") + "</div>"
    return f'''
<section class="ph-head"><div class="wrap">
  <div class="crumb"><a href="../index.html">홈</a> / <a href="../events.html">행사</a> / {e(CAT_NAME[v["cat"]])}</div>
  <h1 class="t">{e(v["title"])}</h1>
</div></section>
<section class="sec" style="padding-top:6px"><div class="wrap">
  {hero}
  <div class="facts" data-rv="kids"><div class="fact"><small>언제</small><b>{e(v["date"])}</b></div><div class="fact"><small>어디서</small><b>{e(v["place"])}</b></div><div class="fact"><small>규모</small><b>{e(v["scale"])}</b></div></div>
  <div class="dt-body">
    <div class="txt" data-rv><p>{e(v["lead"])}</p><ul class="pts">{pts}</ul>{ph}</div>
    <aside class="side" data-rv><h3 class="t">다음 행사도 같이 가자</h3><p>다음 행사 소식은 박서방 제주지점·메이커앤하비 인스타에 제일 먼저 올라와요.</p>
      <a class="btn pk" href="{PS_IG}" target="_blank" rel="noopener">박서방 인스타</a><a class="btn ln" href="{MH_IG}" target="_blank" rel="noopener">메이커앤하비 인스타</a><a class="btn ln" href="{DM}" target="_blank" rel="noopener">이 행사 사진 보내기</a></aside>
  </div>
  {pager}
</div></section>
<div class="lb" role="dialog" aria-label="사진 크게 보기"><button class="x" aria-label="닫기">×</button><button class="pv" aria-label="이전">‹</button><img alt=""><button class="nx" aria-label="다음">›</button><p></p></div>
'''

def w(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(s)

w("index.html", page("index.html", "메이커앤하비 · 제주 코스프레·서브컬처 행사", home, auto_pop=True))
w("events.html", page("events.html", "행사 · 메이커앤하비", events_pg))
w("gallery.html", page("gallery.html", "갤러리 · 메이커앤하비", gallery_pg))
w("join.html", page("join.html", "참여하기 · 메이커앤하비", join_pg))
w("rule.html", page("rule.html", "행사 참여 제한 안내 · 메이커앤하비", rule_pg, desc=RULE_LEAD))
w("about.html", page("about.html", "소개 · 메이커앤하비", about_pg))
for i, v in enumerate(EVENTS):
    w(f"events/{v['slug']}.html", page(f"events/{v['slug']}.html", f"{v['title']} · 메이커앤하비", detail(v, i), desc=v["lead"]))
used = set()
for v in EVENTS:
    used.update([v["img"]] + v["photos"] + ([v["poster"]] if v.get("poster") else []))
used.update(f for f, _, _ in GALLERY); used.update(f for f, _ in deck_imgs); used.update(["logo.png", "mascot.webp", "rudolph.png"])
missing = [f for f in used if f and not os.path.exists("img/" + f)]
print("pages:", 6 + len(EVENTS), "missing:", missing)
print("unused:", sorted(set(os.listdir("img")) - used))
