# Builds the static DF site's HTML pages from the page bodies below.
# Edit the text here (not the generated .html files) and re-run: python3 _src/build.py
import pathlib, re

_here = pathlib.Path(__file__).resolve().parent
OUT = _here.parent if _here.name == "_src" else _here / "site"
LOGO_INLINE = '<img class="logo" src="img/logo-navy.svg" width="30" height="33" alt="">'
LOGO_WHITE = '<img class="logo" src="img/logo-white.svg" width="30" height="33" alt="">'

INSTA = "https://www.instagram.com/df_datafirst"
KAKAO = "https://open.kakao.com/o/simtKy9e"
ML_DOC = "https://docs.google.com/document/d/1oocM6_o0zLMmCNsCSGSwzCzKryLcHtO9P9Jh-PKJ3ok/edit"
ML_FORM = "https://forms.gle/7JMbcKHXNkwuCK9U8"
CLUB_DOC = "https://docs.google.com/document/d/1rag-B9wI-OGIZ_7aprafn_qef111h5YVJUKcBM5sy5w/edit"
CLUB_FORM = "https://forms.gle/Bh44vCNjoBb4Vert9"
SHEET = "https://docs.google.com/spreadsheets/d/1xHXDq-48LGXzBDFNHT0aXztTbpcf0U6fHYaN3oaddwk/edit?usp=sharing"

NAV = [
    ("club.html", "동아리"),
    ("awards.html", "수상·논문"),
    ("projects.html", "주요 프로젝트"),
    ("seminar.html", "선배 특강"),
    ("program.html", "단기 프로그램"),
    ("schedule.html", "일정"),
    ("qna.html", "Q&amp;A"),
]

SUBNAV = {
    "club.html": [("overview", "활동 개요"), ("session", "정기 세션"),
                  ("study", "세부 활동"), ("etc", "기타 활동"), ("rules", "회비·회칙")],
    "apply.html": [("recruit", "모집 안내"), ("evaluation", "평가 절차")],
}

def nav_item(h, t, fname):
    cur = ' aria-current="page"' if h == fname else ""
    if h not in SUBNAV:
        return f'<a href="{h}"{cur}>{t}</a>'
    subs = "".join(f'<a href="{h}#{i}">{n}</a>' for i, n in SUBNAV[h])
    return f'<div class="has-sub"><a href="{h}"{cur}>{t}</a><div class="sub">{subs}</div></div>'

SITE = "https://www.dfisdatafirst.com/"
DESCS = {
    "index.html": "DF(Data First)는 2023년 3월 설립된 서울권 대학생 데이터분석·AI 연합동아리입니다. 매주 정기 세션에서 실전 프로젝트, 연습 프로젝트, 논문 작성을 진행하며 공모전 수상과 학회 논문 게재 실적을 쌓고 있습니다.",
    "club.html": "데이터분석·AI 연합동아리 DF의 활동 소개. 매주 목요일 정기 세션(실전·연습 프로젝트, 논문 작성), 스터디·친목 세부 활동, 선배 특강·공모전 등 기타 활동, 회비와 회칙을 안내합니다.",
    "awards.html": "DF 부원들이 정기 세션을 비롯한 DF 공식 활동을 통해 거둔 데이터분석·AI 공모전 수상과 학회 논문 게재 실적(2025–2026).",
    "projects.html": "데이터분석·AI 연합동아리 DF 부원들이 정기 세션에서 진행한 주요 데이터분석·머신러닝 프로젝트를 소개합니다.",
    "seminar.html": "현직자와 대학원에 진학한 선배를 초청해 진행하는 DF 선배 특강의 연사와 내용을 소개합니다.",
    "program.html": "데이터분석·머신러닝 입문자를 위한 DF 단기 프로그램 「입문자를 위한 머신러닝」 안내. 머신러닝 핵심 개념부터 팀 프로젝트까지 경험합니다.",
    "schedule.html": "데이터분석·AI 연합동아리 DF의 시즌 흐름과 정기 세션 일정표.",
    "qna.html": "DF 지원 자격, 선발 기준, 출석, 활동 기간, 회비 등 데이터분석·AI 연합동아리 DF에 대해 자주 묻는 질문과 답변.",
    "apply.html": "데이터분석·AI 연합동아리 DF 2027 겨울 시즌 신입 부원 및 단기 프로그램 모집 안내, 평가 절차와 중복 지원 안내.",
}
ORG_LD = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "DF (Data First)",
    "alternateName": ["DF", "Data First", "데이터분석·AI 연합동아리 DF", "데이터분석 AI 연합동아리 DF"],
    "url": SITE,
    "logo": SITE + "img/logo.png",
    "image": SITE + "img/og.jpg",
    "description": DESCS["index.html"],
    "foundingDate": "2023-03-23",
    "areaServed": "서울",
    "knowsAbout": ["데이터분석", "인공지능", "머신러닝", "딥러닝", "공모전", "학술 논문"],
    "sameAs": [INSTA],
}

def page(fname, title, body, desc=None, extra_head=""):
    import json, html as _h
    desc = desc or DESCS.get(fname, DESCS["index.html"])
    url = SITE if fname == "index.html" else SITE + fname
    t_plain = _h.unescape(title)
    head_seo = f"""<link rel="canonical" href="{url}">
<meta name="naver-site-verification" content="4dc4b98656eb5f94d6c3436dadbe313c95538683">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DF (Data First)">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{_h.escape(t_plain)}">
<meta property="og:description" content="{_h.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ORG_LD, ensure_ascii=False)}</script>
{extra_head}"""
    links = "".join(nav_item(h, t, fname) for h, t in NAV + [("apply.html", "지원하기")])
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{head_seo}
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="assets/style.css?v=48">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-B2XD9648JP"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-B2XD9648JP');</script>
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html">{LOGO_INLINE}<span>DF<small>데이터분석·AI 연합동아리</small></span></a>
    <button class="menu-btn" type="button" aria-label="메뉴 열기" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    <nav class="nav" id="nav" aria-label="주 메뉴">{links}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <div>
      <a class="brand" href="index.html">{LOGO_WHITE}<span>DF<small>데이터분석·AI 연합동아리 · Data First</small></span></a>
      <p class="small" style="color:#a9b4da;margin-top:12px">서울권 대학생들이 모여 함께하는 프로젝트 기반 동아리</p>
    </div>
    <ul>
      <li>인스타그램 <a href="{INSTA}">@df_datafirst</a></li>
      <li>문의 <a href="{KAKAO}">카카오톡 오픈채팅</a></li>
    </ul>
    <p class="copy">© 2023–2027 DF. All rights reserved.</p>
  </div>
</footer>
<script src="assets/site.js?v=18"></script>
</body>
</html>
"""
    (OUT / fname).write_text(html)

def cover(title, lede="", extra=""):
    return f"""<section class="cover"><div class="wrap"><img class="mark" src="img/logo-white.svg" alt="">
<h1>{title}</h1>{f'<p>{lede}</p>' if lede else ''}{extra}</div></section>"""

def tabs(items):
    """items: list of (id, label, html). Shows one panel at a time; all panels show without JS."""
    btns = "".join(f'<button type="button" role="tab" id="t-{i}" aria-controls="{i}" aria-selected="{"true" if n==0 else "false"}">{l}</button>' for n,(i,l,_) in enumerate(items))
    panels = "".join(f'<div class="panel" id="{i}" role="tabpanel" aria-labelledby="t-{i}">{h}</div>' for i,_,h in items)
    return f'<div class="tabbar"><div class="wrap"><div class="tabs" role="tablist">{btns}</div></div></div>{panels}'

def anchors(items):
    """items: list of (id, label, band_html). All sections stay visible; a sticky bar jumps between them."""
    links = "".join(f'<a href="#{i}">{l}</a>' for i, l, _ in items)
    out = []
    for n, (i, _, h) in enumerate(items):
        h = re.sub(r'<section class="band[^"]*">', f'<section id="{i}" class="band{" tint" if n % 2 else ""} sec-anchor">', h, count=1)
        out.append(h)
    return f'<div class="tabbar jumpbar"><div class="wrap"><nav class="tabs" aria-label="동아리 페이지 목차">{links}</nav></div></div>' + "".join(out)

def split_bands(html):
    return re.findall(r'<section class="band[^"]*">.*?</section>', html, flags=re.S)

# ---------------------------------------------------------------- home
AWARDS_GRID = """  <div class="grid2">
    <div class="card">
      <h3>2026</h3>
      <table class="awards">
        <tr class="hl"><th>가을</th><td class="k">논문 게재</td><td><strong>한국정보과학회 KSC 학술대회</strong> <span class="who">이민서, 강주영, 나이현, 류현주, 오윤지</span><span class="paper">POPE의 popular 분할은 빈도 편향을 측정하는가: 객체 공기와 빈도의 분리</span></td></tr>
        <tr class="hl"><th></th><td class="k">논문 게재</td><td><strong>한국정보과학회 KSC 학술대회</strong> <span class="who">한유승, 이윤슬, 김한솜</span><span class="paper">제한된 미세조정 예산에서 시계열 파운데이션 모델의 Zero-Shot-Few-Shot 성능 전환 구간 분석</span></td></tr>
        <tr class="hl"><th></th><td class="k">논문 게재</td><td><strong>한국정보과학회 KSC 학술대회</strong> <span class="who">박준형 외</span><span class="paper">정책 탐색 강화학습 기반 적응형 디스패칭 규칙 접근법: 설비 고장이 있는 흐름공정 스케줄링</span></td></tr>
        <tr class="gap"><th>여름</th><td class="k">우수상</td><td>도서관 데이터 활용 공모전 <span class="who">강주영 외</span></td></tr>
        <tr class="gap"><th>봄</th><td class="k">우수상</td><td>한국경영컨설팅학회 경진대회 <span class="who">박예인 외</span></td></tr>
        <tr><th></th><td class="k">우수상</td><td>한국경영컨설팅학회 경진대회 <span class="who">장윤영 외</span></td></tr>
        <tr><th></th><td class="k">장려상</td><td>한국산업경영시스템학회 경진대회 <span class="who">황인철 외</span></td></tr>
        <tr class="hl"><th></th><td class="k">논문 게재</td><td><strong>한국정보처리학회 ASK 학술대회</strong> <span class="who">이채연, 최민정, 김효영</span><span class="paper">한국어 경어 체계와 사회적 위계가 LLM 아첨 행동에 미치는 영향 분석</span></td></tr>
        <tr><th></th><td class="k">포스터 논문</td><td>산재보험패널 학술대회 <span class="who">손단하, 허재희, 황사현</span><span class="paper">산재 노동자의 경제적 복귀 경로 유형화와 결정요인 분석</span></td></tr>
        <tr><th></th><td class="k">포스터 논문</td><td>산재보험패널 학술대회 <span class="who">김연비, 신아영, 김민주, 김지선, 설정석</span><span class="paper">원소속 복귀 후 직종·고용형태에 따른 소득 변화 차이 분석</span></td></tr>
        <tr><th></th><td class="k">포스터 논문</td><td>산재보험패널 학술대회 <span class="who">한유승, 이윤슬, 심지원, 황인철, 나서윤</span><span class="paper">산재근로자의 직업 복귀 유형 비교와 소요 기간 예측 모델 구축: AFT 기반 머신러닝 모델과 SHAP 알고리즘을 통한 요인 분석을 중심으로</span></td></tr>
        <tr class="gap"><th>겨울</th><td class="k">장려상</td><td>AI 트레이딩 챌린지 <span class="who">한유승 외</span></td></tr>
      </table>
    </div>
    <div class="card">
      <h3>2025</h3>
      <table class="awards">
        <tr><th>가을</th><td class="k">최우수상</td><td>서울시 빅데이터캠퍼스 공모전 <span class="who">김연비 외</span></td></tr>
        <tr><th></th><td class="k">우수상</td><td>한국경영컨설팅학회 경진대회 <span class="who">장서연 외</span></td></tr>
        <tr><th></th><td class="k">우수상</td><td>한국경영컨설팅학회 경진대회 <span class="who">김한솜 외</span></td></tr>
        <tr><th></th><td class="k">3등</td><td>분당서울대병원 M.A.R.S. 데이터톤 <span class="who">양호열 외</span></td></tr>
        <tr><th></th><td class="k">장려상</td><td>카이스트 AI × 실패 아이디어 공모전 <span class="who">임나경 외</span></td></tr>
        <tr class="gap"><th>여름</th><td class="k">우수상</td><td>도서관 데이터 활용 공모전 <span class="who">김준형 외</span></td></tr>
        <tr><th></th><td class="k">우수상</td><td>천안시 데이터 분석 아이디어 경진대회 <span class="who">서원석 외</span></td></tr>
        <tr><th></th><td class="k">장려상</td><td>소방안전 빅데이터 활용 경진대회 <span class="who">한유승 외</span></td></tr>
        <tr class="gap"><th>봄</th><td class="k">포스터 논문</td><td>산재보험패널 학술대회 <span class="who">염동근, 이채원, 설정석, 여현정, 차서은</span><span class="paper">회귀 분석을 통한 산업재해 피해자의 우울증 예측: SHAP 분석을 통한 주요 영향 요인 탐색</span></td></tr>
        <tr><th></th><td class="k">장려상</td><td>한국산업경영시스템학회 경진대회 <span class="who">설정석 외</span></td></tr>
        <tr><th></th><td class="k">우수상</td><td>한국경영컨설팅학회 경진대회 <span class="who">김준형 외</span></td></tr>
        <tr><th></th><td class="k">장려상</td><td>한국경영컨설팅학회 경진대회 (3팀)</td></tr>
        <tr class="gap"><th>겨울</th><td class="k">장려상</td><td>원자력 미래기술 경진대회 <span class="who">김민주</span></td></tr>
      </table>
    </div>
  </div>
  <p class="small" style="margin:14px 0 0">2026년 11월 기준 · 정기 세션을 비롯한 DF 공식 활동을 통한 실적만 포함</p>"""

def awards_band(cls, title, sub):
    return f'''<section class="band {cls}"><div class="wrap">
  <h2 class="sec-title">{title}</h2>
  <p class="eval-sub">{sub}</p>
{AWARDS_GRID}
</div></section>'''

home = f"""
<section class="hero"><img src="img/hero.jpg?v=2" width="2400" height="1200" alt="DF 로고 아트워크"></section>
<section class="band notice-band" data-show-to="2027-01-03T23:59:59+09:00"><div class="wrap"><a class="notice" href="apply.html#ml"><span class="ext">하루 연장</span><span class="nt">단기 프로그램 「입문자를 위한 머신러닝」 지원 기간이 <strong>1월 3일(일) 23:59</strong>까지 하루 연장되었습니다.</span><span class="go">지원하기 →</span></a></div></section>
<section class="band"><div class="wrap">
  <div class="intro">
    <div>
      <h1>함께하는 부원들이<br>프로젝트로 증명합니다</h1>
      <p>DF는 서울권 대학생들이 모여 데이터분석·AI 실전 프로젝트와 논문 작성을 함께하는 연합동아리입니다.</p>
      <div class="btns hero-btns"><a class="btn ghost" href="club.html">동아리 활동 알아보기 →</a><a class="btn ghost" href="program.html">단기 프로그램 알아보기 →</a><a class="btn" href="apply.html">2027 겨울 모집 안내 →</a><a class="btn award" href="awards.html">수상·논문 실적 보기 →</a></div>
    </div>
    <div>
    <p class="stats-cap">설립 후 3년간의 주요 성과 <span>(2023.03~)</span></p>
    <div class="stats">
      <a class="stat" href="projects.html"><b>150+</b><span>누적 진행 프로젝트 →</span><em>2026.11 기준</em></a>
      <a class="stat" href="awards.html"><b>35+</b><span>공모전 수상·논문 게재 →</span><em>2024년부터 집계</em></a>
      <div class="stat"><b>150+</b><span>역대 부원</span><em>누적</em></div>
    </div>
    </div>
  </div>
</div></section>

<section class="band tint"><div class="wrap grid2" style="align-items:center">
  <div class="prose">
    <h2 class="sec-title">About DF</h2>
    <p>DF는 2023년 3월 23일 설립되어 매 기수 30~40명의 대학생들이 모여 <strong>실전·연습 프로젝트</strong>와 <strong>논문 작성</strong>을 함께하는 <strong>프로젝트 기반 데이터분석·AI 연합동아리</strong>입니다.</p>
    <p>매주 목요일 <strong>정기 세션</strong>과 다양한 활동을 진행하며, 긴 이론 교육보다 바로 프로젝트에 투입해 <strong>결과물과 성과를 만드는 것</strong>을 지향합니다. 부원들은 프로젝트마다 <strong>공모전 수상</strong>, <strong>논문</strong>, 포트폴리오처럼 손에 남는 결과물을 목표로 활동합니다.</p>
    <p>DF에서 운영하는 단기 프로그램 <a href="program.html">「입문자를 위한 머신러닝」</a>에서는 프로젝트에 꼭 필요한 머신러닝 핵심 역량을 집중적으로 배울 수 있습니다. 입문자도 탄탄한 기초를 다지고, 이후 DF 부원 지원에 필요한 역량을 미리 갖출 수 있습니다.</p>
  </div>
  <div class="logo-panel"><img src="img/logo-navy.svg" alt="DF 로고" loading="lazy"><p><b>DF</b><span>Since 2023.03.23</span></p></div>
</div></section>

<section class="band"><div class="wrap">
  <h2 class="sec-title">DF에서 많은 것을 얻어갈 수 있는 이유</h2>
  <p class="eval-sub">설립 3년 만에 150개 이상의 프로젝트와 35회 이상의 수상·논문 게재를 만든 DF만의 방식입니다.</p>
  <div class="grid3 why">
    <article class="card why-card"><span class="num">01</span><h3>즉시 프로젝트 진행</h3><ul><li>대단한 실력보다 팀 프로젝트를 함께할 수 있는 기초 역량을 갖춘 부원들로 구성됩니다.</li><li>기초 역량은 혼자 준비하거나 「입문자를 위한 머신러닝」 수료로 갖출 수 있습니다.</li><li>동아리 안에서 별도 교육 없이 매주 정기 세션을 팀 프로젝트로 진행합니다.</li><li>활동이 끝나면 공모전 수상, 논문, 포트폴리오 등 결과물이 남습니다.</li></ul></article>
    <article class="card why-card"><span class="num">02</span><h3>트렌드를 빠르게 반영</h3><ul><li>비교적 최근 생긴 동아리로, 공모전과 최신 연구 흐름을 활동에 바로 반영합니다.</li><li>잘 쓰지 않는 기술·툴은 건너뛰고, 새로운 기술·툴은 바로 공유하며 도입합니다.</li></ul></article>
    <article class="card why-card"><span class="num">03</span><h3>다양한 아이디어가 모이는 팀</h3><ul><li>프로젝트 중심으로 활동해 고정된 선후배 관계가 없습니다.</li><li>기존 부원의 도움으로 적응한 뒤, 모두 같은 팀원으로 아이디어를 냅니다.</li><li>활동 기간보다 다양한 시각과 아이디어를 중요하게 여깁니다.</li></ul></article>
    <article class="card why-card"><span class="num">04</span><h3>쌓여 있는 공모전 정보와 노하우</h3><ul><li>150개 이상의 프로젝트와 35회 이상의 수상·게재 경험에서 쌓인 정보와 노하우를 공유합니다.</li><li>어떤 대회가 열리는지, 어떻게 준비할지 혼자 찾아다닐 필요가 없습니다.</li></ul></article>
    <article class="card why-card"><span class="num">05</span><h3>친목이 곧 네트워크</h3><ul><li>프로젝트별 뒤풀이와 연 2회 MT 등 친목 활동이 있습니다. (OT 날 첫 뒤풀이 외 자유 참여)</li><li>함께 프로젝트하고 어울리며 친해진 사이가 동아리 활동 이후에도 이어져, 대회·취업·진학 정보를 편하게 묻고 나누는 네트워크가 됩니다.</li></ul></article>
    <article class="card why-card"><span class="num">06</span><h3>취업·대학원 진학까지 연결</h3><ul><li>학생 동아리에서는 흔치 않은 논문 공동 작성과 학회 투고, 게재 승인에 도전합니다.</li><li>현직자와 대학원에 진학한 선배를 초청해 매달 특강을 엽니다.</li><li>동아리에서 친해진 선배와 동기들이 먼저 취업하거나 진학한 뒤, 준비 과정과 경험을 나누며 직접 도와주는 경우가 많습니다.</li></ul></article>
  </div>
  <div class="btns" style="margin-top:26px"><a class="btn" href="club.html">동아리 활동 자세히 보기 →</a><a class="btn award" href="awards.html">수상·논문 실적 보기 →</a></div>
</div></section>
"""

# ---------------------------------------------------------------- club
club = cover("DF 동아리 활동 안내",
    "매 시즌 약 30명의 부원들이 팀을 이뤄 실전·연습 프로젝트와 논문을 진행하고, 스터디와 친목 활동으로 함께 성장합니다.") + f"""
<section class="band"><div class="wrap">
  <h2 class="sec-title">활동 한눈에 보기</h2>
  <p class="lead-s">DF의 활동은 <strong>정기 세션</strong>을 중심으로, 필수로 참여하는 <strong>세부 활동</strong>과 자유롭게 참여하는 <strong>기타 활동</strong>으로 이루어집니다.</p>
  <div class="trio">
    <a class="cw" href="#session">
      <div class="c c1">
        <b>정기 세션</b>
        <span class="tm">매주 목요일 · 약 2시간<br>방학 17:00 / 학기 19:00</span>
        <span class="pick">3개 중 1개 선택</span>
        <div class="chips"><i>실전 프로젝트</i><i>연습 프로젝트</i><i>논문 작성</i></div>
      </div>
      <p class="cap"><b>필수</b> · 고정된 시간</p>
    </a>
    <span class="plus" aria-hidden="true">+</span>
    <a class="cw" href="#study">
      <div class="c c2">
        <b>세부 활동</b>
        <span>일정은 조별 협의</span>
        <div class="venn"><i>스터디</i><i>친목</i></div>
      </div>
      <p class="cap"><b>필수</b> · 1개 이상 참여</p>
    </a>
    <span class="plus" aria-hidden="true">+</span>
    <a class="cw" href="#etc">
      <div class="c c3">
        <b>기타 활동</b>
        <div class="grid4"><span>뒤풀이</span><span>MT</span><span>선배 특강</span><span>선택 공모전</span></div>
        <span class="etc">외 다양한 활동</span>
      </div>
      <p class="cap">선택 · 상시 진행</p>
    </a>
  </div>
  <p class="small trio-note">장소 서울 소재 대학교 강의실 또는 강남역 스터디룸 (대면) · 회비 시즌당 약 2~3만 원 · <a class="jump" href="#rules">회비·회칙 보기</a></p>
  <div class="qual">
    <div class="qual-main">
      <h3>지원 자격</h3>
      <ul class="list">
        <li>서울권에서 오프라인 활동이 가능한 대학생 (재학·휴학 무관)</li>
        <li>Python으로 데이터분석·AI 프로젝트에 바로 참여할 수 있는 기초 역량</li>
        <li>매주 목요일 정기 세션에 참여하며 6개월 이상 성실히 활동할 수 있는 분</li>
      </ul>
      <a class="more" href="apply.html">모집 안내 자세히 보기 →</a>
    </div>
    <div class="qual-bridge">
      <p class="tag">아직 기초 역량이 부족하다면</p>
      <h3>단기 프로그램 「입문자를 위한 머신러닝」</h3>
      <p>프로젝트에 꼭 필요한 머신러닝 핵심 역량을 짧은 기간에 집중적으로 갖출 수 있습니다. 수료하면 이후 DF 정규 부원 지원 시 우대합니다.</p>
      <a class="btn" href="program.html">단기 프로그램 알아보기 →</a>
    </div>
  </div>
</div></section>

<section class="band tint"><div class="wrap grid2">
  <div class="prose">
    <h2 class="sec-title">정기 세션</h2>
    <p>모든 부원은 매주 목요일 정기 세션에 참여해 팀별로 실전·연습 프로젝트 또는 논문 작성 활동을 진행합니다.</p>
    <dl class="sheet" style="margin:0 0 18px">
      <dt>시간</dt><dd>매주 목요일 · 방학 중 17시 / 학기 중 19시 (약 2시간)</dd>
      <dt>장소</dt><dd>서울 소재 대학교 강의실 또는 강남역 스터디룸 (대면)</dd>
    </dl>
    <p><strong>실전 프로젝트</strong>는 실제 데이터분석·AI 공모전과 경진대회에 참가해 수상을 목표로 합니다. 수상 이력은 <a class="jump" href="awards.html">수상·논문</a>에서 볼 수 있습니다.</p>
    <p><strong>연습 프로젝트</strong>는 캐글·데이콘 등의 플랫폼에서 CV, NLP, Tabular 프로젝트를 진행하며 실력을 쌓습니다.</p>
    <p><strong>논문 작성</strong>은 연구 주제를 맞추기 위해 사전에 팀 구성이 끝난 경우에만 참여할 수 있습니다. 완성한 논문으로 대학생 논문 경진대회에 참여하거나, 게재 승인을 목표로 학회에 투고합니다.</p>
  </div>
  <img class="photo" src="img/session.jpg" width="1100" height="824" alt="정기 세션에서 프로젝트를 발표하는 모습" loading="lazy">
</div></section>

<section class="band"><div class="wrap">
  <h2 class="sec-title">세부 활동 (스터디·친목)</h2>
  <p style="margin:0 0 18px">모든 부원은 정기 세션 외에도 매 시즌 <strong>스터디 또는 친목 테마 중 최소 한 가지</strong>에 필수로 참여합니다.</p>
  <div class="grid2">
  <div class="card">
    <h3>스터디 활동</h3>
    <p>관심사가 비슷한 부원들끼리 조를 이뤄 스터디를 진행합니다. 대면 진행이 원칙이며, 한 달에 한 번 활동 보고서를 제출하면 임원진이 진행 상황을 확인합니다.</p>
    <p class="small" style="margin:0">2026 가을 시즌 기준: 논문 리뷰 스터디, 논문 작성 스터디</p>
  </div>
  <div class="card">
    <h3>친목 테마</h3>
    <p style="margin:0">보드게임·영화·맛집 등 다양한 친목 테마를 운영합니다. 관심 있는 테마를 골라 부원들과 함께 활동합니다.</p>
  </div>
</div>
</div></section>

<section class="band tint"><div class="wrap">
  <h2 class="sec-title">기타 활동</h2>
  <p style="margin:0 0 18px">필수 활동 외에도 원하는 활동에 자유롭게 참여할 수 있습니다.</p>
  <div class="grid2">
    <div class="prose">
      <p><strong>선배 초청 특강</strong> — 취업한 현직자 선배와 대학원에 진학한 선배를 모셔 준비 과정과 노하우를 듣습니다. 정기 세션 시간에 월 1회 진행하며, 자유로운 Q&amp;A로 궁금한 점을 바로 물어볼 수 있습니다.</p>
      <p><strong>공모전 활동</strong> — 정기 세션의 실전 프로젝트 외에도, 참여하기 좋은 공모전이 있으면 팀을 나눠 단체로 도전합니다. 마음이 맞는 부원들끼리 따로 팀을 꾸려 참가하기도 합니다.</p>
      <p>지금까지의 수상과 논문 게재 내역은 <a class="jump" href="awards.html">수상·논문</a>에서 확인할 수 있습니다.</p>
    </div>
    <div class="card">
      <h3>초청 선배</h3>
      <table class="awards">
        <tr><th>2026 가을</th><td><b>김연비</b> · KAIST 디지털인문사회과학부 석사과정</td></tr>
        <tr><th></th><td><b>채예진</b> · 삼성전자 DS AX/PI센터</td></tr>
        <tr class="gap"><th>2027 겨울</th><td><b>양호열</b> · 서울대학교 데이터사이언스 석박사통합과정</td></tr>
        <tr><th></th><td><b>김경훈</b> · 현대캐피탈 Data Science 직무</td></tr>
      </table>
      <p style="margin:14px 0 0"><a href="seminar.html">특강 내용 보기 →</a></p>
    </div>
  </div>
  <h3 class="eval-h" style="margin-top:34px">친목 활동 <small class="opt">선택 참여</small></h3>
  <dl class="sheet">
    <dt>뒤풀이</dt><dd>OT 및 프로젝트가 끝날 때마다 진행합니다.</dd>
    <dt>MT</dt><dd>1년에 두 번 진행합니다.</dd>
  </dl>
  <p class="small" style="margin-top:10px">뒤풀이와 MT는 세부 활동의 친목 테마와 별개로 선택 참여입니다. (신입 부원 첫 뒤풀이 제외)</p>
</div></section>


<section class="band"><div class="wrap grid2">
  <div>
    <h2 class="sec-title">회비</h2>
    <dl class="sheet">
      <dt>금액</dt><dd>시즌당 약 2~3만 원 (시즌별 변동 가능, 합격 후 정확한 금액 안내)</dd>
      <dt>사용처</dt><dd>장소 대관 및 동아리 운영비. 장소 대관비를 제외한 사용액은 전체 회비의 50% 이내로 권고합니다.</dd>
      <dt>공개</dt><dd>사용 내역은 동아리 내부 노션에 투명하게 공개됩니다.</dd>
    </dl>
  </div>
  <div>
    <h2 class="sec-title">회칙</h2>
    <dl class="sheet">
      <dt>출결</dt><dd>한 시즌에 3회 이상 결석하면 수료가 불가능하며 퇴출될 수 있습니다. 팀 기반 활동이라 불가피한 조치입니다.</dd>
      <dt>정치·종교</dt><dd>정치·종교 활동 참여를 강요하면 경고 없이 퇴출됩니다.</dd>
      <dt>분란</dt><dd>욕설·비방 등으로 분란을 조장하거나 폭력을 행사하면 경고 없이 퇴출됩니다.</dd>
    </dl>
    <p class="small" style="margin-top:12px">자세한 회비와 회칙은 합격 후 OT에서 안내드립니다.</p>
  </div>
</div></section>
"""
_cb = split_bands(club)
club = club[:club.index('<section class="band')] + tabs(list(zip(
    ["overview","session","study","etc","rules"],
    ["활동 개요","정기 세션","세부 활동","기타 활동","회비·회칙"], _cb)))
page("club.html", "데이터분석 AI 연합동아리 DF - 동아리", club)

# ---------------------------------------------------------------- program
program = cover("입문자를 위한 머신러닝",
    "DF가 동아리와 별도로 운영하는 단기 학습 프로그램입니다. 한 시즌 동안 머신러닝의 핵심 개념부터 팀 프로젝트까지 경험합니다.") + f"""
<section class="band"><div class="wrap grid2">
  <div class="prose">
    <h2 class="sec-title">단기 프로그램이란</h2>
    <p>DF 동아리는 별도의 교육 기간 없이 바로 프로젝트에 투입되는 실전 중심 동아리입니다. 그래서 동아리와 별개로, 프로젝트에 필요한 핵심 역량인 <strong>머신러닝</strong>을 집중적으로 배울 수 있는 단기 프로그램을 운영합니다.</p>
    <p>데이터분석을 처음 시작하는 분들이 기초를 탄탄히 다지고, 나중에 DF 정규 부원으로 합류할 수 있도록 돕는 디딤돌 역할을 합니다.</p>
  </div>
  <dl class="sheet">
    <dt>운영</dt><dd>리드 멘토 1명 + DF 보조 멘토 1명</dd>
    <dt>진행</dt><dd>대면 세션 주 1회 + 팀 프로젝트 (대면·비대면 팀별 협의)</dd>
    <dt>교재</dt><dd>「파이썬 머신러닝 완벽 가이드」</dd>
    <dt>장소</dt><dd>강남역 스터디룸, 서울권 대학교 강의실</dd>
    <dt>기간</dt><dd>한 시즌 (약 2~3달)</dd>
    <dt>수료</dt><dd>수료증 지급</dd>
  </dl>
</div></section>

<section class="band tint"><div class="wrap">
  <h2 class="sec-title">진행 방식</h2>
  <div class="grid3">
    <div class="card"><h3>개인 학습</h3><p style="margin:0">참가자는 교재를 바탕으로 각자 정해진 범위를 미리 학습해 옵니다.</p></div>
    <div class="card"><h3>대면 세션</h3><p style="margin:0">학습한 내용을 발표·공유하고, 공모전 수상이나 연구 경험이 있는 DF 소속 리드 멘토가 핵심 정리와 질의응답, 피드백으로 진행 상황을 점검합니다.</p></div>
    <div class="card"><h3>팀 프로젝트</h3><p style="margin:0">팀을 이뤄 배운 내용을 바탕으로 실습 프로젝트를 수행합니다. 대면·비대면 진행 방식은 팀별로 협의해 정합니다.</p></div>
  </div>
  <p class="small" style="margin-top:16px">활동 시간은 시즌마다 달라집니다. <a href="apply.html#ml">모집 안내</a>에서 확인할 수 있습니다.</p>
</div></section>

<section class="band"><div class="wrap grid2">
  <div class="prose">
    <h2 class="sec-title">지원 자격</h2>
    <p>데이터분석과 AI에 관심 있는 대학생(재학·휴학)이라면 아래 조건을 충족할 때 지원할 수 있습니다.</p>
    <ul class="list">
      <li>서울권에서 활동할 수 있고, 매주 최소 1회 진행되는 대면 세션에 모두 참여할 수 있는 분 (시즌마다 대면 횟수 상이)</li>
      <li>기본적인 파이썬 문법을 이해하고, 파이썬을 다뤄 본 경험이 있는 분</li>
      <li>머신러닝과 데이터분석을 꾸준히 배우려는 성실한 분</li>
    </ul>
    <p class="small" style="margin-top:14px">이 프로그램은 동아리와 별개인 단기 과정입니다. DF 동아리 활동을 원하면 부원 모집에 따로 지원해야 하며, 프로그램에서 성실히 참여하고 좋은 성과를 낸 분은 수료 시점의 다음 시즌 부원 모집에서 긍정적으로 평가받을 수 있습니다.</p>
  </div>
  <div>
    <h2 class="sec-title">참가비</h2>
    <dl class="sheet">
      <dt>금액</dt><dd>시즌당 약 10만 원 (모집 공고에서 확정 금액 공지)</dd>
      <dt>운영 원칙</dt><dd>재학생들이 자발적으로 기획한 단기 학술 모임으로, 모든 비용은 실비 정산 원칙에 따라 운영합니다.</dd>
      <dt>사용처</dt><dd>장소 대관비, 조별 프로젝트 지원금, 멘토 활동비, 프로그램 운영비. 운영 후 남은 금액은 우수팀 시상 등 참가자 상품비로 사용합니다.</dd>
    </dl>
  </div>
</div></section>

<section class="band tint"><div class="wrap cta-row">
  <div>
    <h2 class="sec-title" style="margin-bottom:8px">지원 안내</h2>
    <p style="margin:0">이번 시즌 모집 일정과 지원 방법은 지원하기 페이지에서 확인할 수 있습니다.</p>
  </div>
  <a class="btn" href="apply.html#ml">단기 프로그램 지원하기 →</a>
</div></section>
"""
page("program.html", "데이터분석 AI 연합동아리 DF - 단기 프로그램", program)

# ---------------------------------------------------------------- projects
COUNTS = {"proj-0.jpg":10,"proj-1.jpg":10,"proj-2.jpg":10,"proj-3.jpg":11,"proj-4.jpg":9,"proj-5.jpg":11,"proj-6.jpg":11}
def slides_html(img, title, tall):
    if img not in COUNTS:
        return f'<div class="shot{" tall" if tall else ""}"><img src="img/{img}" alt="{title} 포스터" loading="lazy"><button type="button" class="zoom solo" aria-label="크게 보기">⤢ 크게 보기</button></div>'
    k = img.split("-")[1].split(".")[0]; n = COUNTS[img]
    figs = "".join(f'<li><img src="img/slides/p{k}_{j:02d}.jpg" alt="{title} 발표 자료 {j+1}/{n}" loading="lazy" decoding="async"></li>' for j in range(n))
    return f"""<div class="deck" data-n="{n}">
    <ul class="deck-track" tabindex="0" aria-label="{title} 발표 자료">{figs}</ul>
    <div class="deck-ctl"><button type="button" class="prev" aria-label="이전 장">‹</button><span class="deck-count"><b>1</b> / {n}</span><button type="button" class="next" aria-label="다음 장">›</button><button type="button" class="zoom" aria-label="크게 보기">⤢ 크게 보기</button></div>
  </div>"""

projects_data = [
    ("2025 가을", "폭염 취약지역 분석 및 쉼터 최적 입지 분석", "서울시 빅데이터 캠퍼스 공모전 최우수상", "proj-0.jpg", False,
     ["서울시 전역에 설치된 S-Dot 센서의 환경 데이터와 버스 정류장 승하차 인원, 유동 인구 데이터를 결합해 수행한 프로젝트입니다. 기온과 습도뿐 아니라 시민들이 실제로 더위에 노출되는 빈도를 반영한 '폭염 취약 지수'를 자체 개발해 분석의 정교함을 높였습니다.",
      "이를 통해 기존 쉼터가 커버하지 못하는 사각지대를 공간 분석으로 찾아내고, 한정된 예산 안에서 시민 안전을 극대화할 수 있는 자치구별 최적의 스마트 쉼터 입지를 도출했습니다. 사회적 약자 보호와 예산 효율성을 함께 잡은 입지 선정 모델로, 데이터가 스마트 시티 행정에 어떻게 기여할 수 있는지 보여준 사례로 평가받았습니다."]),
    ("2025 가을", "AI 시대의 실패 탐구 : AI와 인간이 공존하는 미래", "KAIST AI 실패 공모전 장려상", "proj-1.jpg", False,
     ["'실패'를 피해야 할 대상이 아닌, 인간과 AI의 공존을 위한 핵심 자원으로 새롭게 정의한 프로젝트입니다. AI의 데이터 편향 오류와 인간의 인지적 한계로 인한 실패가 구조적으로 비슷하다는 점에서 출발해, 둘을 연결하는 솔루션 'FAILMATE'를 기획했습니다. 개인의 실패 경험을 기록해 데이터화하고, 자체 개발한 '실패 유형 MBTI'로 사용자의 성향을 분석하는 애플리케이션입니다.",
      "플랫폼에 쌓인 인간의 실패 데이터는 AI에게 양질의 학습 재료가 되어 오류를 보완하고, 인간은 AI가 분석한 맞춤형 위로와 솔루션을 받는 상호 보완적 생태계를 만듭니다. 기술 발전 속에서 인간 경험의 가치를 증명하고 AI와의 협력 모델을 제시했습니다."]),
    ("2025 여름", "소설 속 인물과 대화하는 AI 챗봇", "2025 도서관 데이터 활용 공모전 우수상", "proj-2.jpg", False,
     ["독서율 감소와 대출 중심에 머무르는 도서관 서비스의 한계를 넘기 위해 기획한 프로젝트입니다. '읽는 독서'에서 '대화하는 독서'로의 전환을 목표로, 『소년이 온다』 등 소설 속 등장인물과 직접 대화하며 작품에 몰입할 수 있는 인터랙티브 챗봇을 개발했습니다.",
      "RAG(검색 증강 생성)를 도입해 LLM의 환각(Hallucination) 문제를 줄이고, ChromaDB와 GPT-4o를 연동해 원작 내용에 근거한 정확하고 맥락 있는 대화를 구현했습니다. 데이터 수집부터 UI까지 파이프라인을 체계적으로 구축해, 도서관의 디지털 전환을 이끌 수 있는 확장성 높은 프로토타입을 제시했습니다."]),
    ("2025 여름", "지속가능한 환경 친화적 폐기물 운송 전략", "천안시 데이터 분석 아이디어 공모전 우수상", "proj-3.jpg", False,
     ["천안시 산업단지 내 500여 개 사업장의 폐기물 운송 과정에서 생기는 높은 공차율, 비용 비효율, 과다한 탄소 배출 문제를 해결하기 위해 기획했습니다. 개별 운송 방식의 한계를 넘고자 물류 거점을 활용하는 허브 앤 스포크 전략을 도입했습니다.",
      "사업장 주소를 지오코딩으로 변환하고 K-Means 군집화로 지리적으로 최적화된 6개 권역을 도출했으며, 차량별 CO2 배출 계수를 반영한 가중치 모델링으로 탄소 배출과 운송 비용을 함께 최소화하는 허브 위치를 선정했습니다. 중복 운행을 없애 물류비를 줄이고 산업단지의 탄소 중립과 ESG 경영을 실현할 수 있는 '그린 로드' 솔루션을 제시했습니다."]),
    ("2025 여름", "화재 피해 규모 예측 모델과 플랫폼 적용", "소방안전 빅데이터 활용 경진대회 장려상", "proj-4.jpg", False,
     ["화재 발생 건수는 줄지만 재산 피해 규모는 오히려 커지는 상황을 해결하기 위해 기획했습니다. 신고 접수 직후 확보할 수 있는 제한된 데이터만으로 피해 규모를 조기에 예측해, 현장 지휘관의 판단을 돕는 '소방 출동 의사결정 보조 모델'을 개발했습니다.",
      "계절, 발화 원인, 풍속, 건물 구조 등 다양한 변수를 LightGBM에 적용해 피해 규모를 소·중·대로 분류하고 단계별 자원 배치 가이드를 세웠습니다. '화재 피해 위험도 지도'를 시각화해 평상시 예방 정책에도 활용할 수 있도록 설계했습니다. 골든타임 안에 최적의 자원을 투입해 인명과 재산 피해를 줄이는 실효성 높은 소방 안전 플랫폼입니다."]),
    ("2025 봄", "폭염 취약지역 대상 무더위 쉼터 네트워크 재편", "한국산업경영시스템학회 대학생 경진대회 장려상", "proj-5.jpg", False,
     ["전체 무더위 쉼터의 80%가 민간 시설에 의존해 접근성과 운영 안정성에 문제가 크다는 점에서 출발했습니다. '공공 전용 쉼터' 중심의 네트워크 재편을 목표로, 폭염 취약 지수(HVI)를 분석해 부산 중구 등 관리가 시급한 지역을 선정했습니다.",
      "한정된 자원으로 최대 효과를 내기 위해 MCLP 최적화 알고리즘을 적용하고, 고령자 수요와 도보 접근성을 고려한 최적 입지를 도출했습니다. 최적화된 입지에서 쉼터 커버율이 기존보다 약 30%p 이상 높아짐을 보였고, 야간·휴일 탄력 운영제 같은 실질적인 운영 전략까지 제시했습니다."]),
    ("2025 봄", "회귀 분석을 통한 산업재해 피해자의 우울증 예측", "산재보험패널 학술대회 포스터 논문 게재", "proj-sanjae.jpg", True,
     ["산업재해 피해자들이 겪는 우울증을 조기에 예측하고 근본 원인을 밝혀 실질적인 지원책을 마련하기 위해 수행했습니다. 산재보험 패널 데이터로 MLP, XGBoost 등 회귀 모델을 구축해 우울증 지수를 정량적으로 산출하고, 설명 가능한 AI(XAI) 기법인 SHAP으로 우울증에 영향을 주는 핵심 변수를 투명하게 시각화했습니다.",
      "분석 결과 소득 같은 경제적 요인보다 '현재 업무 수행 능력'과 '신체적 통증'이 정신 건강에 훨씬 큰 영향을 준다는 사실을 데이터로 확인했습니다. 금전 보상 위주의 정책에서 벗어나 직업 재활과 신체 회복 프로그램이 핵심이라는 점을 시사하며, 데이터 분석이 복지 정책의 근거가 될 수 있음을 보여준 프로젝트입니다."]),
    ("2024 여름", "AI를 활용한 문화·예술 콘텐츠 아이디어 : 핑츠(FINGTS)", "AI 활용 아이디어 공모전 장려상", "proj-6.jpg", False,
     ["누구나 크리에이터가 될 수 있는 시대지만, 편집 기술이 없어 아이디어를 실현하지 못하는 장벽은 여전합니다. 핑츠는 인스타그램 등 기존 게시물의 링크 하나만 입력하면 이를 분석해 유튜브 쇼츠나 블로그 포스팅 같은 전혀 다른 형태의 콘텐츠로 자동 변환해 주는 솔루션입니다.",
      "이미지 속 텍스트를 정교하게 추출하는 광학 문자 인식(OCR)과 문맥을 이해하고 재구성하는 제미나이 등 거대 언어 모델을 결합해 정보 손실 없는 콘텐츠 재생산을 구현했습니다. 사용자의 프롬프트 패턴과 선호 스타일을 학습하는 하이브리드 추천 시스템을 더해, 쓸수록 개인의 취향과 의도가 반영된 결과물을 제공하도록 설계했습니다."]),
]
seasons = []
for s, *_ in projects_data:
    if s not in seasons:
        seasons.append(s)
season_ids = {s: "s" + s.replace(" ", "-").replace("가을", "fall").replace("여름", "summer").replace("봄", "spring") for s in seasons}
items = []
seen = set()
for s, title, award, img, tall, paras in projects_data:
    anchor = ""
    seen.add(s)
    items.append((s, f"""<article class="proj"{anchor}>
  {slides_html(img, title, tall)}
  <div>
    <div class="meta"><span class="tag">{s} 시즌</span><span class="award">{award}</span></div>
    <h3>{title}</h3>
    <p>{paras[0]}</p>
    <details><summary>내용 더보기</summary><p>{paras[1]}</p></details>
  </div>
</article>"""))
season_nav = ""
projects = cover("주요 프로젝트",
    "정기 세션에서 진행한 프로젝트 중 실제 수상과 논문 게재로 이어진 시즌별 핵심 프로젝트를 소개합니다. 내부 규정상 일부 혹은 요약본만 공개합니다.",
    season_nav) + f"""
<section class="band"><div class="wrap">{"".join(h for x,h in items)}</div></section>
"""
page("projects.html", "데이터분석 AI 연합동아리 DF - 주요 프로젝트", projects)

# ---------------------------------------------------------------- seminar
def talk(who, aff, date, title, paras, soon=False):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    return f"""<article class="talk{' soon' if soon else ''}">
  <div class="who"><b>{who}</b><span class="when">{date}</span></div>
  <h3>{aff}</h3>{ps}
</article>"""

seminar = cover("선배 초청 특강",
    "DF에서 활동했던 선배들을 매 시즌 정기 세션 시간에 모십니다. 현직자와 대학원생 선배들이 준비 과정과 현업·연구 이야기를 직접 들려줍니다.") + f"""
<section class="band"><div class="wrap">
  <div class="season" id="s2027-winter">
    <h2>2027 겨울 시즌<small>예정</small></h2>
    <div class="talks">
      {talk("양호열 선배", "서울대학교 데이터사이언스 석박사통합과정", "2027.01.07 (목)", "서울대 데이터사이언스 대학원 진학 이야기",
        ["양호열 선배는 서울대학교 데이터사이언스 석박사통합과정에 재학 중이십니다. 대학원 진학을 준비하신 과정과 지금 하고 계신 연구, 그리고 DF 활동이 진학에 어떻게 도움이 됐는지 나눠 주실 예정입니다."], True)}
      {talk("김경훈 선배", "현대캐피탈 Data Science", "2027.01.14 (목)", "현대캐피탈 Data Science 직무 취업 이야기",
        ["김경훈 선배는 현대캐피탈에서 Data Science 직무를 맡고 계십니다. 취업을 준비하신 과정과 현업에서 하고 계신 일, 그리고 DF 활동이 취업에 어떻게 도움이 됐는지 나눠 주실 예정입니다."], True)}
    </div>
  </div>
  <div class="season" id="s2026-fall">
    <h2>2026 가을 시즌<small>진행 완료</small></h2>
    <div class="talks">
      {talk("김연비 선배", "KAIST 디지털인문사회과학부 석사과정", "2026.11.12 (목)", "정치외교학·소프트웨어AI 복수전공생의 대학원 진학기",
        ["김연비 선배는 정치외교학과 소프트웨어AI를 복수전공하셨고, DF에서 1년간 기획국장으로 활동하셨습니다. 지금은 KAIST 디지털인문사회과학부 석사과정에서 AI가 사용자의 정치적 편향에 미치는 영향을 다루는 HCI 연구와 소셜미디어 텍스트 데이터를 활용한 연구를 하고 계십니다.",
         "이번 특강에서는 개발과 데이터 분석 사이에서 진로를 고민하다 대학원을 택하게 된 계기부터, 2023년에 생긴 디지털인문사회과학부가 어떤 곳인지, 그리고 교수님 컨택과 서류 준비, 발표·논문·인성 면접으로 이어지는 입시 과정을 차례로 소개해 주셨습니다.",
         "지원 당시 내세운 서울시 빅데이터 캠퍼스 공모전 최우수상, 산재보험패널 포스터논문 게재, 한국경영컨설팅대회 장려상은 모두 DF 프로젝트에서 나왔다고 하셨고, 기획국장 활동과 논문 스터디가 입시에 실제로 도움이 됐다는 이야기도 들려주셨습니다. 마지막으로 관심 분야와 꼭 맞지 않는 프로젝트라도 결국 어딘가에는 도움이 된다는 조언을 전해 주셨습니다."])}
      {talk("채예진 선배", "삼성전자 DS AX/PI센터 Data Center팀", "2026.11.26 (목)", "삼성전자 DS 현직자가 들려준 취업 준비 과정",
        ["채예진 선배는 한양대 데이터사이언스학부 20학번으로, DF 2기 2시즌에 활동하셨습니다. 지금은 삼성전자 DS부문 Data Center팀에서 3년째 데이터센터 인프라 설계와 운영을 맡고 계십니다.",
         "이번 특강에서는 학부연구생, 해외 인턴십, DF 프로젝트, 공모전과 논문 발표까지 대학 시절 해 오신 활동을 하나씩 짚어 주시면서, 이 경험들을 자소서와 면접에서 어떻게 풀어내셨는지 이야기해 주셨습니다. 4학년 2학기에 취업과 대학원 사이에서 고민하셨던 이야기부터 서류, 인적성과 코딩테스트, 면접을 거쳐 최종 합격하시기까지의 과정도 솔직하게 들려주셨고, 마지막에는 부원들의 질문에 하나하나 답해 주셨습니다."])}
    </div>
  </div>
  <p class="small">특강 내용은 발표 자료를 바탕으로 요약해 소개합니다.</p>
</div></section>
"""
page("seminar.html", "데이터분석 AI 연합동아리 DF - 선배 특강", seminar)

# ---------------------------------------------------------------- apply
import datetime as _dt0
def _after(x):
    d = _dt0.datetime.fromisoformat(x) + _dt0.timedelta(seconds=1)
    return d.strftime("%Y-%m-%dT%H:%M:%S")
_KST = _dt0.timezone(_dt0.timedelta(hours=9))
_NOW = _dt0.datetime.now(_KST)
def _t(x):
    return _dt0.datetime.fromisoformat(x + "+09:00") if x else None

def when(html, frm=None, to=None, tag="span", cls=""):
    """Shown only between frm and to (KST, inclusive)."""
    on = (not frm or _NOW >= _t(frm)) and (not to or _NOW <= _t(to))
    a = (f' data-show-from="{frm}+09:00"' if frm else "") + (f' data-show-to="{to}+09:00"' if to else "")
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{a}{"" if on else " hidden"}>{html}</{tag}>'

def steps(items):
    """items: (title, detail, frm, to, live_label, done_label)."""
    out = []
    for title, detail, frm, to, live, done in items:
        st = "done" if to and _NOW > _t(to) else ("hot" if (not frm or _NOW >= _t(frm)) else "")
        badge = f'<span class="live">{live}</span>' if st == "hot" and live else (f'<span class="tag-done">{done}</span>' if st == "done" else "")
        a = (f' data-from="{frm}+09:00"' if frm else "") + f' data-to="{to}+09:00" data-live="{live}" data-done="{done}"'
        out.append(f'<li class="{st}"{a}><b>{title} {badge}</b><span>{detail}</span></li>')
    return '<ol class="steps tl">' + "\n".join(out) + "</ol>"

def links_block(doc, form, close_at=None):
    first = (when(f'<a class="btn" href="{form}">지원서 작성</a>', to=close_at) +
             when('<span class="btn off" aria-disabled="true">서류 접수 마감</span>', frm=_after(close_at))) if close_at else f'<a class="btn" href="{form}">지원서 작성</a>'
    return f"""<div class="btns">
  {first}
  <a class="btn ghost" href="{doc}">모집 공고 전문</a>
</div>
<p class="small" style="margin:0">문의: <a href="{KAKAO}">카카오톡 오픈채팅</a> · 인스타그램 <a href="{INSTA}">@df_datafirst</a></p>"""

apply = cover("모집 안내",
    "DF는 매 시즌 동아리 신입 부원과 단기 프로그램 「입문자를 위한 머신러닝」 참가자를 모집합니다. 지원 전에 이번 시즌 모집 안내와 함께 <a href=\"#evaluation\">평가 절차</a>도 꼭 확인하시기 바랍니다.") + f"""
<section class="band"><div class="wrap">
  <h2 class="sec-title">2027 겨울 시즌 모집 안내</h2>
  {when('두 과정은 동시에 활동할 수 없으니, 둘 다 관심이 있다면 아래 <a href="#dup">중복 지원 안내</a>를 먼저 확인하시기 바랍니다.', to="2026-12-24T23:59:59", tag="p", cls="eval-sub")}{when('동아리 신입 부원 서류 접수는 마감되었습니다. 단기 프로그램 「입문자를 위한 머신러닝」은 <strong>1월 3일(일) 23:59</strong>까지 지원할 수 있습니다(하루 연장).', frm="2026-12-25T00:00:00", to="2027-01-03T23:59:59", tag="p", cls="eval-sub")}{when('2027 겨울 시즌 모집이 모두 마감되었습니다. 다음 시즌 모집 소식은 인스타그램 <a href="https://www.instagram.com/df_datafirst/">@df_datafirst</a>에서 안내합니다.', frm="2027-01-04T00:00:00", tag="p", cls="eval-sub")}
  <div class="tracks">
  <article class="track" id="club">
    <div class="head">
      <h2>DF 동아리 신입 부원</h2>
      <p>정기 세션 활동 · 모집 인원 OO명</p>
      <div class="dd">{when('서류 마감 12월 24일(목) 23:59 <span class="live">접수 중</span>', to="2026-12-24T23:59:59")}{when('서류 접수 마감 <span class="live">면접 예정</span>', frm="2026-12-25T00:00:00", to="2026-12-26T23:59:59")}{when('서류 접수 마감 <span class="live">면접 진행 중</span>', frm="2026-12-27T00:00:00", to="2026-12-28T23:59:59")}{when('면접 완료 <span class="live">최종 발표 예정</span>', frm="2026-12-29T00:00:00", to="2026-12-29T21:59:59")}{when('합격자 발표 완료 <span class="tag-done">모집 종료</span>', frm="2026-12-29T22:00:00")}</div>
    </div>
    <div class="body">
      <div>
        <h3>지원 자격</h3>
        <ul class="list">
          <li>서울권에서 오프라인 활동이 가능한 대학생 (재학·휴학 무관)</li>
          <li>Python으로 바로 데이터분석·AI 프로젝트를 수행할 수 있는 분<br><span class="small">입문자라면 「입문자를 위한 머신러닝」 과정을 먼저 권장합니다.</span></li>
          <li>2026년 12월 31일(목)부터 6개월 이상 성실히 활동할 수 있는 분</li>
          <li>우대: 1년 이상 활동 가능하거나 기획부 부원으로 활동 가능한 분</li>
        </ul>
      </div>
      <dl class="sheet">
        <dt>정기 세션</dt><dd>매주 목요일 오프라인 필수 참여<br>방학 17시~ / 학기 19시~ (약 2시간)</dd>
        <dt>장소</dt><dd>강남역 스터디룸, 서울 소재 대학교 강의실</dd>
      </dl>
      <div>
        <h3>모집 일정</h3>
        {steps([
          ("서류 마감", "12월 24일(목) 23:59", None, "2026-12-24T23:59:59", "접수 중", "완료"),
          ("면접", "12월 27일(일) ~ 28일(월) · Zoom 비대면", "2026-12-27T00:00:00", "2026-12-28T23:59:59", "진행 중", "완료"),
          ("최종 발표", "12월 29일(화) · 합격자 개별 안내", "2026-12-29T00:00:00", "2026-12-29T21:59:59", "발표 예정", "발표 완료"),
          ("첫 활동(OT)", "12월 31일(목) 17:00 · 강남역 스터디룸 · 필참", "2026-12-31T00:00:00", "2026-12-31T23:59:59", "오늘", "완료"),
        ])}
      </div>
      {links_block(CLUB_DOC, CLUB_FORM, close_at="2026-12-24T23:59:59")}
      <details class="poster"><summary>모집 포스터 보기</summary><img src="img/poster-club.jpg" width="891" height="1260" alt="DF 2027 겨울 시즌 신입 부원 모집 포스터" loading="lazy"></details>
    </div>
  </article>

  <article class="track" id="ml">
    <div class="head">
      <h2>단기 프로그램 「입문자를 위한 머신러닝」</h2>
      <p>머신러닝 입문 과정 · 30명 내외</p>
      <div class="dd">{when('서류 마감 1월 3일(일) 23:59 <span class="ext">하루 연장</span> <span class="live">접수 중</span>', to="2027-01-03T23:59:59")}{when('서류 접수 마감 <span class="live">최종 발표 예정</span>', frm="2027-01-04T00:00:00", to="2027-01-04T23:59:59")}{when('최종 발표 완료 <span class="tag-done">모집 종료</span>', frm="2027-01-05T00:00:00")}</div>
    </div>
    <div class="body">
      <div>
        <h3>지원 자격</h3>
        <ul class="list">
          <li>서울권에서 오프라인 활동이 가능한 대학생 (재학·휴학 무관)</li>
          <li>Python 기초 문법을 이해하고 있는 분</li>
          <li>전공 무관, 머신러닝·데이터분석 입문자 환영</li>
        </ul>
      </div>
      <dl class="sheet">
        <dt>활동 기간</dt><dd>2027년 1월 5일(화) ~ 2월 23일(화)</dd>
        <dt>대면 세션</dt><dd>매주 화요일 17시 · 핵심 내용 정리, 개인 학습 점검</dd>
        <dt>팀 프로젝트</dt><dd>팀 기반 실습 프로젝트 (대면·비대면 팀별 협의)</dd>
        <dt>장소</dt><dd>강남역 스터디룸, 서울 소재 대학교 강의실</dd>
        <dt>참가비</dt><dd>10만 원 (장소 대관·운영비, 교재비 별도)</dd>
        <dt>혜택</dt><dd>수료증 발급, 이후 DF 정규 부원 지원 시 우대</dd>
      </dl>
      <div>
        <h3>모집 일정</h3>
        {steps([
          ("서류 마감", "1월 3일(일) 23:59 · 하루 연장", None, "2027-01-03T23:59:59", "접수 중", "완료"),
          ("최종 합격 발표", "1월 4일(월)", "2027-01-04T00:00:00", "2027-01-04T23:59:59", "발표 예정", "발표 완료"),
          ("첫 활동(OT)", "1월 5일(화) 17시 · 필참", "2027-01-05T00:00:00", "2027-01-05T23:59:59", "오늘", "완료"),
        ])}
      </div>
      {links_block(ML_DOC, ML_FORM, close_at="2027-01-03T23:59:59")}
      <details class="poster"><summary>모집 포스터 보기</summary><img src="img/poster-ml.jpg" width="891" height="1260" alt="DF 2027 겨울 시즌 입문자를 위한 머신러닝 모집 포스터" loading="lazy"></details>
    </div>
  </article>
</div>
</div></section>

<section class="band tint"><div class="wrap">
  <h2 class="sec-title">평가 절차</h2>
  <p class="eval-lead">DF는 공정하고 투명한 선발 과정으로 최고의 동료를 찾습니다.</p>
  <p class="eval-sub">모든 지원자가 동등한 기회 속에서 평가받도록 공정성을 최우선으로 둡니다. 동아리와 단기 프로그램 모두 과정별 세 가지 기준으로 지원자를 평가하며, 평가 위원회가 독립적으로 심사한 뒤 수치화한 점수로 합격자를 선발합니다.</p>

  <div class="eval-track">
    <h3 class="eval-h">동아리 신입 부원</h3>
    <p class="eval-part">평가 요소</p>
    <div class="grid3 eval-criteria">
      <div class="card"><span class="num">01</span><h3>기본 자격</h3><p>데이터분석·AI 기초 역량을 갖춰 즉시 프로젝트에 투입할 수 있는지</p></div>
      <div class="card"><span class="num">02</span><h3>적극성</h3><p>프로젝트와 동아리 활동에 주도적으로 참여하려는 태도</p></div>
      <div class="card"><span class="num">03</span><h3>팀 활동 역량</h3><p>함께 프로젝트를 해 나갈 협업 태도</p></div>
    </div>
    <p class="eval-part">평가 절차</p>
    <ol class="eval-flow">
      <li><b>서류 심사</b><span>지원서 검토</span></li>
      <li><b>면접</b><span>Zoom 비대면</span></li>
      <li><b>독립 심사</b><span>운영진과 장기 활동 우수 부원으로 구성된 4인 평가 위원회</span></li>
      <li class="last"><b>최종 선발</b><span>모든 평가 항목을 수치화한 정량 점수로 결정</span></li>
    </ol>
  </div>

  <div class="eval-track">
    <h3 class="eval-h">단기 프로그램 「입문자를 위한 머신러닝」</h3>
    <p class="eval-part">평가 요소</p>
    <div class="grid3 eval-criteria">
      <div class="card"><span class="num">01</span><h3>기본 자격</h3><p>매주 대면 세션에 빠짐없이 참여할 수 있고, 파이썬 기초 문법을 이해하고 있는지</p></div>
      <div class="card"><span class="num">02</span><h3>학습 의지</h3><p>머신러닝·데이터분석을 꾸준히 배우려는 성실함과 동기</p></div>
      <div class="card"><span class="num">03</span><h3>팀 활동 역량</h3><p>팀 실습 프로젝트를 함께 해 나갈 협업 태도</p></div>
    </div>
    <p class="eval-part">평가 절차</p>
    <ol class="eval-flow c3">
      <li><b>서류 심사</b><span>지원서 검토</span></li>
      <li><b>독립 심사</b><span>프로그램을 운영하는 멘토들이 각자 평가</span></li>
      <li class="last"><b>최종 선발</b><span>모든 평가 항목을 수치화한 정량 점수로 결정</span></li>
    </ol>
  </div>
</div></section>

<section class="band"><div class="wrap prose">
  <h2 class="sec-title" id="dup">중복 지원 안내</h2>
  <p>동아리와 단기 프로그램은 활동 집중도를 위해 동시에 활동할 수 없습니다.</p>
  <p><strong>두 과정 모두 관심이 있다면 동아리에 먼저 지원하시기 바랍니다.</strong> 동아리에 합격하지 못했다면, 결과를 확인한 뒤 단기 프로그램 모집 기간 안에 단기 프로그램에 지원할 수 있습니다.</p>
  <p>단기 프로그램 참여가 더 우선이라면, 아쉽지만 동아리에는 지원하지 않고 단기 프로그램에만 지원하시는 것을 권장드립니다. 어느 쪽으로 지원할지는 각자의 상황에 맞게 판단하시기 바랍니다.</p>
  <p><a href="qna.html">자주 묻는 질문 보기 →</a></p>
</div></section>
"""
_ab = split_bands(apply)
apply = apply[:apply.index('<section class="band')] + tabs([
    ("recruit", "모집 안내", _ab[0] + _ab[2]),
    ("evaluation", "평가 절차", _ab[1]),
])
page("apply.html", "데이터분석 AI 연합동아리 DF - 지원하기", apply)

page("index.html", "데이터분석 AI 연합동아리 DF", home)

# ---------------------------------------------------------------- awards
awards_page = cover("수상 · 논문 실적",
    "DF 부원들이 정기 세션을 비롯한 DF 공식 활동을 통해 거둔 수상과 논문 게재 실적입니다. 2024년부터 35회 이상의 수상·논문 게재를 이어 오고 있습니다.") + f"""
<section class="band"><div class="wrap">
{AWARDS_GRID}
  <div class="btns" style="margin-top:26px"><a class="btn" href="projects.html">주요 프로젝트 보기 →</a><a class="btn ghost" href="club.html">동아리 활동 알아보기 →</a></div>
</div></section>
"""
page("awards.html", "데이터분석 AI 연합동아리 DF - 수상·논문", awards_page)

import datetime
TODAY = datetime.date.today()
SEASONS = [("겨울","12~2월"),("봄","3~5월"),("여름","6~8월"),("가을","9~11월")]
def season_of(d):
    m = d.month
    return (d.year + 1, 0) if m == 12 else (d.year, {1:0,2:0,3:1,4:1,5:1,6:2,7:2,8:2,9:3,10:3,11:3}[m])
def seasons_html(d):
    y, cur = season_of(d)
    chip = lambda yy, k, cls="": f'<div class="ss{cls}"><b>{yy} {SEASONS[k][0]}</b></div>'
    arr = '<i class="arr" aria-hidden="true"></i>'
    row = arr.join(chip(y, k, " now" if k == cur else (" past" if k < cur else "")) for k in range(4))
    return (chip(y-1, 3, " past") + arr + f'<div class="ss-year"><p class="ss-label">DF의 {y}년</p><div class="ss-row">{row}</div></div>'
            + arr + chip(y+1, 0))

# ---------------------------------------------------------------- schedule
rows = [
    ("2026-12-29", "2027-01-02", "0주차", ("12/29(화)", "활동 없음", True), ("12/31(목)", "OT", "")),
    ("2027-01-03", "2027-01-09", "1주차", ("1/5(화)", "OT", False), ("1/7(목)", "1차 프로젝트 1", "선배 특강 · 양호열")),
    ("2027-01-10", "2027-01-16", "2주차", ("1/12(화)", "스터디 1", False), ("1/14(목)", "1차 프로젝트 2", "선배 특강 · 김경훈")),
    ("2027-01-17", "2027-01-23", "3주차", ("1/19(화)", "스터디 2", False), ("1/21(목)", "1차 프로젝트 3", "")),
    ("2027-01-24", "2027-01-30", "4주차", ("1/26(화)", "스터디 3", False), ("1/28(목)", "1차 프로젝트 발표", "")),
    ("2027-01-31", "2027-02-06", "5주차", ("2/2(화)", "스터디 4", False), ("2/4(목)", "2차 프로젝트 1", "")),
    ("2027-02-07", "2027-02-13", "6주차", ("2/9(화)", "스터디 5 · 공휴일 비대면", False), ("2/11(목)", "2차 프로젝트 2", "")),
    ("2027-02-14", "2027-02-20", "7주차", ("2/16(화)", "스터디 6", False), ("2/18(목)", "2차 프로젝트 3", "")),
    ("2027-02-21", "2027-02-27", "8주차", ("2/23(화)", "스터디 7 · 마지막 활동", False), ("2/25(목)", "2차 프로젝트 발표", "")),
]
def cell(label, d, txt, note="", off=False):
    pill = f'<a class="pill" href="seminar.html#s2027-winter">{note} →</a>' if note else ""
    return f'<td data-l="{label}"{" class=\"off\"" if off else ""}><span><b class="d">{d}</b> {txt}{pill}</span></td>'
trs = "".join(
    f'<tr data-from="{a}" data-to="{b}"><td>{w}</td>{cell("단기 프로그램", p[0], p[1], off=p[2])}{cell("동아리", c[0], c[1], c[2])}</tr>'
    for a, b, w, p, c in rows
)
schedule = cover("2027 겨울 시즌 일정",
    "동아리 정기 세션은 매주 목요일 17:00, 단기 프로그램 대면 세션은 매주 화요일 17:00에 진행됩니다. 이번 주는 노란색으로 표시됩니다.") + f"""
<section class="band"><div class="wrap">
  <h2 class="sec-title">시즌 흐름</h2>
  <div class="seasons" id="seasons" aria-label="DF 시즌 순서">{seasons_html(TODAY)}</div>
  <p class="ss-note">DF는 <strong>겨울 시즌부터 한 해를 시작</strong>합니다. 12월에 시작하는 겨울 시즌에는 다음 해 연도를 붙여, 예를 들어 2026년 12월에 시작하는 겨울 시즌을 <strong>2027 겨울</strong>이라고 부릅니다. 시즌은 학생 일정에 맞춰 겨울(겨울방학) · 봄(1학기) · 여름(여름방학) · 가을(2학기)로 나뉘며, 시즌별 정확한 시작일은 아래 주차별 일정에서 확인할 수 있습니다.</p>

  <h2 class="sec-title" style="margin-top:44px">2027 겨울 주차별 일정</h2>
  <table class="tbl">
    <thead><tr><th>주차</th><th>단기 프로그램<small>매주 화요일 17:00</small></th><th>동아리 정기 세션<small>매주 목요일 17:00</small></th></tr></thead>
    <tbody>{trs}</tbody>
  </table>
  <p class="small" style="margin-top:16px">일정은 사정에 따라 바뀔 수 있습니다. 최신 일정표는 <a href="{SHEET}">구글 시트</a>에서 확인할 수 있습니다.</p>
</div></section>
"""
page("schedule.html", "데이터분석 AI 연합동아리 DF - 일정", schedule)

# ---------------------------------------------------------------- qna
faq = [
    ("DF는 어떤 동아리인가요?",
     """<p>DF(Data First)는 2023년 3월 설립된 <strong>서울권 대학생 데이터분석·AI 연합동아리</strong>입니다. 여러 대학 학생들이 모여 매주 목요일 정기 세션에서 실전 프로젝트, 연습 프로젝트, 논문 작성 중 하나를 팀으로 진행합니다.</p>
<p>설립 이후 150개 이상의 프로젝트를 진행했고, 2024년부터 부원들이 35회 이상의 공모전 수상과 학회 논문 게재를 이뤄 왔습니다. 정기 세션 외에도 스터디·친목 테마, 현직자·대학원 선배 특강, 공모전 참가 등 다양한 활동을 함께합니다. 데이터분석 입문자를 위한 단기 프로그램 「입문자를 위한 머신러닝」도 따로 운영합니다.</p>"""),
    ("지원 자격은 어떻게 되나요?",
     """<p>서울권에서 활동할 수 있는 대학생(재·휴학생) 중 데이터분석과 AI에 관심 있는 분을 모집합니다. 정기 세션은 방학 중 매주 목요일 17시, 학기 중 매주 목요일 19시에 진행되며, 이 시간에 참여할 수 있고 최소 6개월 이상 성실히 활동할 수 있어야 합니다. 파이썬으로 데이터분석·AI 프로젝트에 바로 참여할 수 있는 역량이 있다면 지원할 수 있습니다.</p>
<p>아직 역량이 부족하다고 느낀다면 파이썬 기본 문법과 데이터분석·머신러닝 기초를 먼저 공부한 뒤 지원하는 것을 추천합니다. 혼자 공부하기 어렵다면 DF에서 운영하는 <a href="program.html">「입문자를 위한 머신러닝」</a>을 수료한 뒤 지원하시기 바랍니다. 자세한 자격은 모집 공고에서도 확인할 수 있습니다.</p>"""),
    ("동아리는 실력 순으로 선발하나요?",
     """<p>아닙니다. DF는 실력이 가장 뛰어난 사람을 뽑기보다, <strong>함께 프로젝트를 해 나갈 동료</strong>를 찾습니다. 데이터분석·AI 프로젝트에 바로 참여할 수 있는 기초 역량을 갖췄다면, 그 위에서는 실력만큼 <strong>적극성</strong>과 <strong>협업 능력</strong>을 중요하게 봅니다.</p>
<p>평가는 기본 자격, 적극성, 팀 활동 역량 세 가지를 함께 반영합니다. 실력도 고려하지만, 기초 역량을 갖추고 활동에 주도적으로 참여하려는 태도와 팀원과 함께 일하는 자세를 잘 보여 준다면 충분히 합격할 수 있습니다. 프로젝트 경험이나 수상 이력이 많지 않아도 괜찮습니다. 기초 역량이 아직 부족하다고 느낀다면 <a href="program.html">「입문자를 위한 머신러닝」</a>으로 먼저 준비한 뒤 지원하시기 바랍니다.</p>"""),
    ("부원들의 나이와 성비는 어떻게 되나요?",
     """<p>나이와 성별 제한은 없습니다. 부원은 주로 02~06년생 대학생이며 성비는 약 5:5입니다. (2026년 12월 기준, 시즌마다 다를 수 있습니다.)</p>"""),
    ("불가피한 사정으로 몇 번 빠질 것 같은데 괜찮나요?",
     """<p>DF는 팀 단위 프로젝트 활동이라 원활한 협업을 위해 엄격한 출석 제도를 운영합니다. 모든 정기 세션은 원칙적으로 필참입니다.</p>
<ul class="list"><li>직계 가족·형제 경조사와 예비군 훈련 같은 공적 사유는 증빙 서류를 내면 출석으로 인정됩니다.</li><li>질병을 포함한 개인 사유는 출석 점수 감점 대상입니다.</li><li>정규 시즌: 시즌 내 3회 이상 결석하면 제명(퇴출)될 수 있습니다.</li><li>단기 프로그램: 3회 이상 결석하면 수료가 불가능할 수 있습니다.</li></ul>
<p>팀원들에게 피해가 가지 않도록 지원 전에 일정을 꼭 확인하시기 바랍니다.</p>"""),
    ("활동을 중단하면 나중에 다시 활동할 수 있나요?",
     """<p>최소 활동 기간(6개월 또는 1년)을 채웠는지에 따라 다릅니다.</p>
<ul class="list"><li><b>채운 경우:</b> 활동 중단 후 복귀 면접을 거치면 언제든 다시 활동할 수 있습니다.</li><li><b>채우지 못한 경우:</b> 운영 원칙에 따라 자동 퇴출되며 이후 복귀할 수 없습니다.</li><li><b>예외:</b> 질병 치료나 인턴 등 불가피한 사유가 있으면, 중단 전에 사유를 확인받는 조건으로 최대 한 시즌까지 활동을 유예할 수 있습니다. 사전 확인 없이 중단하면 예외 없이 자동 퇴출됩니다.</li></ul>
<p>정상적으로 활동을 중단한 뒤에도 약 1년 이상 연락 없이 활동하지 않으면 '유령 회원'으로 분류되어, 인원 관리를 위해 전체 공지방에서 제외될 수 있습니다.</p>"""),
    ("최소 활동 기간을 채운 뒤에도 계속 활동할 수 있나요?",
     """<p>네, 물론입니다. DF는 장기 활동을 적극 권장합니다. 회칙 위반 등 퇴출 사유가 없다면 의무 기간 이후에도 자유롭게 활동을 이어갈 수 있고, 실제로 많은 부원이 장기 활동하며 더 깊이 있는 프로젝트를 하고 있습니다.</p>"""),
    ("단기 프로그램과 동아리에 중복 지원할 수 있나요?",
     """<p>두 과정은 활동 집중도를 위해 동시에 활동할 수 없습니다. 그래서 두 과정 모두 관심이 있다면 <strong>동아리에 먼저 지원</strong>하고, 동아리에 합격하지 못한 경우에 단기 프로그램에 지원하시기 바랍니다. 단기 프로그램 지원은 동아리 결과를 확인한 뒤 단기 프로그램 모집 기간 안에 하시면 됩니다. 시즌별 모집 일정은 <a href="apply.html">지원하기</a> 페이지에서 확인할 수 있습니다.</p>
<p>단기 프로그램 참여가 더 우선이라면, 아쉽지만 동아리에는 지원하지 않고 단기 프로그램에만 지원하시는 것을 권장드립니다. 어느 쪽으로 지원할지는 각자의 상황에 맞게 판단하시기 바랍니다.</p>"""),
    ("모집 절차는 공정하게 진행되나요?",
     """<p class="quote">DF는 공정하고 투명한 선발 과정으로 최고의 동료를 찾습니다.</p>
<p>모든 지원자가 동등한 기회 속에서 평가받도록 공정성을 최우선으로 둡니다. 평가는 ① 데이터분석·AI 기초 역량을 갖춰 즉시 프로젝트에 투입할 수 있는지(기본 자격), ② 활동에 주도적으로 참여하려는 태도(적극성), ③ 협업 태도(팀 활동 역량) 세 가지 기준으로 서류와 면접에서 다각도로 진행합니다.</p>
<p>객관성을 위해 운영진과 장기 활동 우수 부원으로 구성된 4인 평가 위원회가 독립적으로 심사하며, 모든 평가 항목을 수치화한 정량 데이터로 최종 합격자를 선발합니다. 단기 프로그램은 운영 멘토들이 서류를 같은 방식으로 심사합니다. 자세한 평가 기준은 <a href="apply.html#evaluation">지원하기 › 평가 절차</a>에서 확인할 수 있습니다.</p>"""),
    ("그 밖의 질문은 어디로 문의하나요?",
     f"""<p><a href="{KAKAO}">카카오톡 오픈채팅방</a>으로 편하게 문의하시기 바랍니다.</p>"""),
]
faq_html = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for i, (q, a) in enumerate(faq))
qna = cover("자주 묻는 질문", "지원 자격, 출석, 활동 기간처럼 자주 받는 질문을 모았습니다. 더 궁금한 점은 카카오톡 오픈채팅으로 문의하시기 바랍니다.") + f"""
<section class="band"><div class="wrap"><div class="faq">{faq_html}</div></div></section>
"""
def _plain(h):
    import html as _h
    return re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", "", h))).strip()
import json as _json
_faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": _plain(q),
                           "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in faq]}
page("qna.html", "데이터분석 AI 연합동아리 DF - Q&amp;A", qna,
     extra_head=f'<script type="application/ld+json">{_json.dumps(_faq_ld, ensure_ascii=False)}</script>')
print("built", sorted(p.name for p in OUT.glob("*.html")))

# ---------------------------------------------------------------- search engines & AI
import datetime as _dt
_today = _dt.date.today().isoformat()
_pages = ["index.html", "club.html", "awards.html", "projects.html", "seminar.html",
          "program.html", "schedule.html", "qna.html", "apply.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE if p == 'index.html' else SITE + p}</loc><lastmod>{_today}</lastmod></url>\n" for p in _pages) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"""User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE}sitemap.xml
""")
(OUT / "llms.txt").write_text(f"""# DF (Data First) — 데이터분석·AI 연합동아리

> {DESCS["index.html"]}

## 기본 정보
- 이름: DF (Data First), 데이터분석·AI 연합동아리 DF
- 설립: 2023년 3월 23일
- 대상: 서울권에서 오프라인 활동이 가능한 대학생 (재학·휴학 무관, 여러 대학 연합)
- 정기 세션: 매주 목요일 (방학 17:00 / 학기 19:00, 약 2시간), 서울 소재 대학교 강의실 또는 강남역 스터디룸 (대면)
- 정기 세션 활동: 실전 프로젝트, 연습 프로젝트, 논문 작성 중 1개를 팀으로 진행
- 세부 활동(필수): 스터디 테마 또는 친목 테마 중 1개 이상
- 기타 활동(선택): 선배 특강(월 1회), 공모전 참가, 뒤풀이, MT
- 실적: 누적 프로젝트 150개 이상, 2024년부터 공모전 수상·논문 게재 35회 이상, 역대 부원 150명 이상
- 단기 프로그램: 입문자를 위한 머신러닝 (동아리와 별도 운영)
- 인스타그램: {INSTA}
- 문의: 카카오톡 오픈채팅 {KAKAO}

## 페이지
- [홈]({SITE}): 동아리 소개와 주요 성과
- [동아리 활동]({SITE}club.html): 정기 세션, 세부 활동, 기타 활동, 회비·회칙
- [수상·논문]({SITE}awards.html): 공모전 수상과 학회 논문 게재 실적
- [주요 프로젝트]({SITE}projects.html): 부원들이 진행한 대표 프로젝트
- [선배 특강]({SITE}seminar.html): 현직자·대학원 선배 초청 특강
- [단기 프로그램]({SITE}program.html): 입문자를 위한 머신러닝
- [일정]({SITE}schedule.html): 시즌 흐름과 정기 세션 일정
- [Q&A]({SITE}qna.html): 자주 묻는 질문
- [지원하기]({SITE}apply.html): 모집 안내와 평가 절차
""")

# ---------------------------------------------------------------- 404: send old Google Sites URLs to the new pages
(OUT / "404.html").write_text("""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>데이터분석 AI 연합동아리 DF - 페이지 이동</title>
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
<script>
(function () {
  var p = decodeURIComponent(location.pathname).toLowerCase();
  var rules = [
    [/apply|지원|모집|recruit/, "/apply.html"],
    [/단기|learning|머신러닝|program/, "/program.html"],
    [/수상|논문|award/, "/awards.html"],
    [/프로젝트|project/, "/projects.html"],
    [/특강|seminar/, "/seminar.html"],
    [/일정|schedule|calendar/, "/schedule.html"],
    [/faq|qna|q&a|질문|문의/, "/qna.html"],
    [/동아리-소개|활동|club|회칙|회비|세션/, "/club.html"]
  ];
  var to = "/";
  for (var i = 0; i < rules.length; i++) { if (rules[i][0].test(p)) { to = rules[i][1]; break; } }
  window.__dfTo = to;
  location.replace(to + location.hash);
})();
</script>
</head>
<body>
<main id="main"><section class="band"><div class="wrap prose" style="padding:80px 0;text-align:center">
<h1 class="sec-title">페이지 주소가 바뀌었습니다</h1>
<p>새 홈페이지로 이동하고 있습니다. 자동으로 이동하지 않으면 <a href="/">홈으로 가기</a>를 눌러 주세요.</p>
</div></section></main>
</body></html>
""")
