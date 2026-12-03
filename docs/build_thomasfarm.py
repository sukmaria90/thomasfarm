#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""토마스농장 멀티페이지 홈페이지 빌더
   실행: python3 websites/build_thomasfarm.py
   산출: websites/thomasfarm/ 아래 5개 페이지 + sitemap.xml + robots.txt + favicon
"""
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "thomasfarm")
SITE = "https://thomasfarm.netlify.app"  # 도메인 연결 시 이 값만 바꾸면 전체 반영

NAME = "토마스농장"
TEL = "010-4234-5145"
TEL_LINK = "tel:01042345145"
EMAIL = "sukmaria@naver.com"
EMAIL2 = "sukmaria@hanmail.net"
ADDR = "경상남도 사천시 용현면 통양1길 221-67"
HOURS = "매일 09:00 ~ 18:00"
TALK = "https://talk.naver.com/WC0I7A"
STORE = "https://smartstore.naver.com/kthomas"
HEALING = "https://smartstore.naver.com/kthomas/products/12714622201"
BLOG = "https://blog.naver.com/sukmaria"
IG = "https://www.instagram.com/kthomas_anne"
YT = "https://www.youtube.com/@kthomas4000"
FB = "https://www.facebook.com/kthomasfarm"
LITTLY = "https://litt.ly/thomasfarm"

NAV = [
    ("홈", "index.html", "home"),
    ("농장소개", "about/index.html", "about"),
    ("체험·치유", "programs/index.html", "programs"),
    ("스토어·채널", "store/index.html", "store"),
    ("오시는 길·문의", "contact/index.html", "contact"),
]

# ---------------------------------------------------------------- icons
I = {
    "leaf": '<path d="M4 20c0-8 6-14 16-15-1 10-6 15-16 15z"/><path d="M4 20c3-5 7-8 12-10"/>',
    "bug": '<ellipse cx="12" cy="13" rx="5.5" ry="6.5"/><path d="M12 6.5V3M8.5 5 6.5 2.8M15.5 5l2-2.2M6.8 11H3.2M20.8 11h-3.6M6.8 15.5H3.4M20.6 15.5h-3.4M12 6.5a2 2 0 0 1 0 0"/>',
    "sprout": '<path d="M12 21v-8"/><path d="M12 13C12 8 8 6 4 6c0 5 4 7 8 7z"/><path d="M12 15c0-5 4-7 8-7 0 5-4 7-8 7z"/>',
    "flower": '<circle cx="12" cy="9" r="2.4"/><path d="M12 6.6c0-2.2 1-3.6 2.4-3.6 1.3 0 2 1 1.6 2.4-.4 1.4-2 2.4-4 1.2zM12 6.6c0-2.2-1-3.6-2.4-3.6-1.3 0-2 1-1.6 2.4.4 1.4 2 2.4 4 1.2zM14.4 9c2.2 0 3.6 1 3.6 2.4 0 1.3-1 2-2.4 1.6-1.4-.4-2.4-2-1.2-4zM9.6 9c-2.2 0-3.6 1-3.6 2.4 0 1.3 1 2 2.4 1.6 1.4-.4 2.4-2 1.2-4z"/><path d="M12 21v-7"/>',
    "field": '<path d="M3 20h18M5 20v-6M10 20v-9M15 20v-6M20 20v-10"/><path d="M3 12c3-1 4.5-3 5-5M12 8c2-1 3-2 3.5-4M18 7c2 0 3-1 3-3"/>',
    "heart": '<path d="M12 20s-7-4.3-7-9a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 4.7-7 9-7 9z"/>',
    "award": '<circle cx="12" cy="9" r="5"/><path d="M9 13.5 8 22l4-2 4 2-1-8.5"/>',
    "medal": '<circle cx="12" cy="14" r="5"/><path d="M12 12v4M9.5 3h5L13 9h-2z"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/><path d="M16 5.2A3.2 3.2 0 0 1 16 11M17.5 14.8c2 .8 3.5 2.6 3.5 5.2"/>',
    "school": '<path d="M3 10 12 5l9 5-9 5-9-5z"/><path d="M6 12.5V18h12v-5.5M12 10h.01M20 11v5"/>',
    "family": '<circle cx="8" cy="8" r="2.6"/><circle cx="16" cy="8" r="2.6"/><path d="M3 20c0-2.9 2.2-4.8 5-4.8s5 1.9 5 4.8M14 20c0-2.9 1.6-4.8 4-4.8"/>',
    "elder": '<circle cx="12" cy="7" r="3"/><path d="M6 21c0-4 2.7-6.5 6-6.5S18 17 18 21M12 14v3"/>',
    "store": '<path d="M4 9h16l-1-5H5L4 9z"/><path d="M5 9v11h14V9"/><path d="M9.5 20v-6h5v6"/>',
    "chat": '<path d="M20 12a7.5 7.5 0 0 1-11 6.7L4 20l1.3-4A7.5 7.5 0 1 1 20 12z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/>',
    "phone": '<path d="M6.5 3h3l1.5 4-2 1.5a11 11 0 0 0 5.5 5.5l1.5-2 4 1.5v3c0 1-.8 1.8-1.8 1.7C10 17.7 6.3 14 5.3 5.8 5.2 4.8 5.5 3 6.5 3z"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    "pin": '<path d="M12 21s7-5.7 7-11a7 7 0 1 0-14 0c0 5.3 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="16" rx="3"/><path d="M8 3v4M16 3v4M3.5 10h17"/>',
    "check": '<path d="m4 12.5 5 5L20 6.5"/>',
    "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>',
    "arrow-up-right": '<path d="M7 17 17 7M8 7h9v9"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17 7v.01"/>',
    "youtube": '<rect x="2.5" y="6" width="19" height="12" rx="4"/><path d="m10.5 9.5 5 2.5-5 2.5z"/>',
    "facebook": '<path d="M14.5 8.5h2.5V5h-2.6C11.9 5 10.5 6.6 10.5 9v2H8v3.5h2.5V21H14v-6.5h2.6l.4-3.5H14V9.2c0-.5.2-.7.5-.7z"/>',
    "blog": '<path d="M5 4h11l3 3v13H5z"/><path d="M8 9h8M8 12.5h8M8 16h5"/>',
    "link": '<path d="M10.5 13.5a4 4 0 0 0 5.7 0l2.3-2.3a4 4 0 0 0-5.7-5.7L11.5 6.8"/><path d="M13.5 10.5a4 4 0 0 0-5.7 0l-2.3 2.3a4 4 0 0 0 5.7 5.7l1.3-1.3"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8v.01"/>',
    "target": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.3 3.8 5.3 3.8 8.5S14.5 18.2 12 20.5c-2.5-2.3-3.8-5.3-3.8-8.5S9.5 5.8 12 3.5z"/>',
    "home": '<path d="M4 11 12 4l8 7v9H4z"/><path d="M9.5 20v-5.5h5V20"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}


def ico(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (
        f'<svg{c} width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true" focusable="false">{I[name]}</svg>'
    )


# ---------------------------------------------------------------- layout
def head(title, desc, canon, jsonld_blocks, og_type="website", depth=0):
    ld = "\n".join(
        '  <script type="application/ld+json">\n'
        + json.dumps(b, ensure_ascii=False, indent=2).replace("\n", "\n  ")
        + "\n  </script>"
        for b in jsonld_blocks
    )
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta name="author" content="토마스농장">
  <meta name="theme-color" content="#1E4D3B">
  <link rel="canonical" href="{canon}">
  <link rel="icon" href="{"../" * depth}assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{"../" * depth}assets/og-image.png">
  <link rel="stylesheet" href="{"../" * depth}assets/style.css">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="토마스농장">
  <meta property="og:locale" content="ko_KR">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/assets/og-image.png">
{ld}
</head>
<body>
<a class="skip-link" href="#main">본문 바로가기</a>
"""


def header(prefix, active):
    items = []
    for label, href, key in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'        <li><a href="{prefix}{href}"{cur}>{label}</a></li>')
    nav_items = "\n".join(items)
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{prefix}index.html" aria-label="토마스농장 홈으로">
      <span class="brand-mark" aria-hidden="true">{ico('sprout')}</span>
      <span class="brand-text"><strong>토마스농장</strong><small>Thomas Farm · Sacheon</small></span>
    </a>
    <nav class="nav" id="primary-nav" aria-label="주요 메뉴">
      <ul>
{nav_items}
      </ul>
      <a class="btn btn-primary btn-sm nav-cta" href="{TALK}" target="_blank" rel="noopener">체험 예약 문의</a>
    </nav>
    <button class="nav-toggle" type="button" aria-controls="primary-nav" aria-expanded="false" aria-label="메뉴 열기">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
"""


FOOTER = f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="__P__index.html" aria-label="토마스농장 홈으로">
          <span class="brand-mark" aria-hidden="true">{ico('sprout')}</span>
          <span class="brand-text"><strong>토마스농장</strong><small>Thomas Farm · Sacheon</small></span>
        </a>
        <p class="footer-about">경남 사천의 곤충·원예 교육·치유농장. 복지원예사와 곤충산업전문가가 함께 운영하며, 오감으로 만나는 자연과 쉼의 시간을 나눕니다.</p>
      </div>
      <div class="footer-col">
        <h4>바로가기</h4>
        <ul>
          <li><a href="__P__index.html">홈</a></li>
          <li><a href="__P__about/index.html">농장소개</a></li>
          <li><a href="__P__programs/index.html">체험·치유 프로그램</a></li>
          <li><a href="__P__store/index.html">스토어·채널</a></li>
          <li><a href="__P__contact/index.html">오시는 길·문의</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>프로그램</h4>
        <ul>
          <li><a href="__P__programs/index.html#p1">오감 곤충체험</a></li>
          <li><a href="__P__programs/index.html#p2">사육상자 만들기</a></li>
          <li><a href="__P__programs/index.html#p3">굼벵이 허브화분</a></li>
          <li><a href="__P__programs/index.html#p4">생태틀밭·텃밭·정원</a></li>
          <li><a href="__P__programs/index.html#p5">들이좋아 치유힐링</a></li>
        </ul>
      </div>
      <div class="footer-col footer-col--contact">
        <h4>연락처</h4>
        <ul class="footer-contact">
          <li><a href="{TEL_LINK}">{TEL}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{ADDR}</li>
          <li>{HOURS} · 사전 예약제</li>
          <li style="margin-top:12px;display:flex;gap:14px;">
            <a href="{BLOG}" target="_blank" rel="noopener">블로그</a>
            <a href="{IG}" target="_blank" rel="noopener">인스타</a>
            <a href="{YT}" target="_blank" rel="noopener">유튜브</a>
            <a href="{LITTLY}" target="_blank" rel="noopener">리틀리</a>
          </li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 토마스농장. All rights reserved.</p>
      <p>대표 석영미 · {ADDR}</p>
    </div>
  </div>
</footer>
<script>
(function () {{
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('primary-nav');
  function onScroll() {{
    if (header) header.classList.toggle('is-scrolled', window.scrollY > 8);
  }}
  onScroll();
  window.addEventListener('scroll', onScroll, {{ passive: true }});
  if (toggle && nav) {{
    toggle.addEventListener('click', function () {{
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
    }});
    nav.addEventListener('click', function (e) {{
      if (e.target.closest('a')) {{
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', '메뉴 열기');
      }}
    }});
    document.addEventListener('keydown', function (e) {{
      if (e.key === 'Escape' && nav.classList.contains('is-open')) {{
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', '메뉴 열기');
        toggle.focus();
      }}
    }});
  }}
}})();
</script>
</body>
</html>
"""


def breadcrumb(prefix, label):
    return f"""    <ol class="breadcrumb">
      <li><a href="{prefix}index.html">홈</a></li>
      <li aria-current="page">{label}</li>
    </ol>"""


def breadcrumb_ld(prefix, label, url):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": SITE + url},
        ],
    }


ORG = {
    "@context": "https://schema.org",
    "@type": ["LocalBusiness", "EducationalOrganization"],
    "@id": SITE + "/#organization",
    "name": "토마스농장",
    "alternateName": "Thomas Farm",
    "description": "경남 사천시 용현면에서 곤충·원예 교육과 치유 프로그램을 운영하는 교육·치유농장. 복지원예사·곤충산업전문가인 석영미 대표가 직접 운영합니다.",
    "url": SITE + "/",
    "telephone": "+82-10-4234-5145",
    "email": "sukmaria@naver.com",
    "image": SITE + "/assets/og-image.png",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "통양1길 221-67",
        "addressLocality": "사천시",
        "addressRegion": "경상남도",
        "addressCountry": "KR",
    },
    "areaServed": {"@type": "AdministrativeArea", "name": "경상남도 사천시"},
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "09:00",
            "closes": "18:00",
        }
    ],
    "founder": {
        "@type": "Person",
        "name": "석영미",
        "jobTitle": "대표",
        "description": "복지원예사, 곤충산업전문가, 한국산업곤충사업단 영농조합법인 운영이사, 사천미래교육지구 마을강사, 사천시농업기술센터 귀농닥터",
    },
    "award": [
        "2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회 최우수상 (굼벵이 분변토 활용 장미·허브 화분 만들기)",
        "2025년 경상남도 농촌자원사업 종합평가회 치유농업 활성화 유공 경상남도지사 표창",
    ],
    "knowsAbout": ["곤충체험", "원예치유", "곤충치유", "생태전환교육", "생물다양성", "치유농업"],
    "sameAs": [BLOG, IG, YT, FB, LITTLY, STORE, TALK],
}

FAQ_HOME = [
    ("예약 없이 방문해도 체험할 수 있나요?",
     "토마스농장은 사전 예약제로 운영됩니다. 원하시는 날짜와 인원을 전화(010-4234-5145)나 네이버 톡톡으로 알려 주시면 일정을 안내해 드립니다."),
    ("운영 시간은 어떻게 되나요?",
     "매일 09:00부터 18:00까지 운영합니다. 체험과 치유 프로그램은 사전 예약제로 진행됩니다."),
    ("어떤 체험 프로그램이 있나요?",
     "오감으로 만나는 곤충체험, 장수풍뎅이·넓적사슴벌레 사육상자 만들기, 굼벵이 분변토 허브화분 만들기, 생태틀밭·생태텃밭·생태정원 체험, 들이좋아 치유힐링 프로그램이 있습니다."),
    ("학교나 기관 단체도 참여할 수 있나요?",
     "네. 그동안 학교와 기관, 장애인·복지 단체와 함께 프로그램을 진행해 왔습니다. 인원과 일정에 맞춰 프로그램을 협의해 드립니다."),
    ("들이좋아 치유힐링 프로그램은 어떻게 예약하나요?",
     "네이버 스마트스토어의 들이좋아 치유힐링 예약 상품에서 예약하시거나 전화·톡톡으로 문의하실 수 있습니다. 2시간 프로그램과 다회차 과정으로 운영됩니다."),
]

FAQ_ALL = FAQ_HOME + [
    ("단체 체험 비용은 어떻게 되나요?",
     "프로그램의 종류와 인원, 일정에 따라 달라집니다. 전화나 네이버 톡톡으로 문의해 주시면 내용에 맞춰 안내해 드립니다."),
    ("농장은 어디에 있나요?",
     "경상남도 사천시 용현면 통양1길 221-67에 있습니다. 네이버지도나 카카오맵에서 ‘토마스농장’을 검색하시면 쉽게 찾아오실 수 있습니다."),
    ("체험 프로그램은 연령에 상관없이 참여할 수 있나요?",
     "곤충 관찰과 만들기 체험은 유아부터 어르신까지 참여할 수 있습니다. 연령과 인원에 맞춰 진행 방식을 조정해 드리니 예약 시 알려 주세요."),
]


def faq_html(items):
    rows = []
    for q, a in items:
        rows.append(
            f"""      <details>
        <summary><span><span class="q-mark">Q.</span>{q}</span><span class="chev" aria-hidden="true">{ico('chevron')}</span></summary>
        <div class="answer"><p>{a}</p></div>
      </details>"""
        )
    return '<div class="faq">\n' + "\n".join(rows) + "\n    </div>"


def faq_ld(items):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }


CTA = f"""<section class="section">
  <div class="wrap">
    <div class="cta-band">
      <div>
        <p class="eyebrow">VISIT &amp; RESERVE</p>
        <h2>체험과 치유, 함께 계획해 보세요</h2>
        <p>날짜와 인원, 대상만 알려 주시면 토마스농장이 맞춤으로 안내해 드립니다. 학교·기관 단체 상담도 환영합니다.</p>
      </div>
      <div class="cta-actions">
        <a class="btn btn-gold" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}네이버 톡톡 문의</a>
        <a class="btn btn-ghost" style="background:#fff;" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
        <small>{HOURS} · 사전 예약제</small>
      </div>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- program data
PROGRAMS = [
    {
        "id": "p1",
        "num": "01",
        "title": "오감으로 만나는 곤충체험",
        "short": "살아 있는 곤충을 보고 만지며 오감으로 관찰하는 토마스농장의 기본 체험",
        "body": "살아 있는 곤충을 눈으로 보고 손으로 만지며 오감으로 관찰합니다. 곤충의 몸 구조와 한살이를 놀이처럼 익히고, 작은 생명을 소중히 여기는 마음을 기릅니다.",
        "tags": ["곤충 관찰", "오감 체험", "유아·초등"],
        "icon": "bug",
    },
    {
        "id": "p2",
        "num": "02",
        "title": "장수풍뎅이·넓적사슴벌레 사육상자 만들기",
        "short": "직접 만든 사육상자에서 곤충을 키우며 생명 돌봄을 배우는 체험",
        "body": "장수풍뎅이와 넓적사슴벌레를 직접 키울 수 있는 사육상자를 만듭니다. 흙과 먹이를 채우고 집을 꾸미는 과정에서 생명을 돌보는 책임감을 배웁니다.",
        "tags": ["만들기", "생명 돌봄", "가족"],
        "icon": "leaf",
    },
    {
        "id": "p3",
        "num": "03",
        "title": "굼벵이 분변토를 활용한 허브화분 만들기",
        "short": "2023년 농촌진흥청 중앙경진대회 최우수상을 받은 대표 프로그램",
        "body": "식용곤충 굼벵이의 분변토를 활용해 장미·허브 화분을 만듭니다. 곤충의 부산물이 식물의 흙으로 다시 살아나는 과정을 직접 경험합니다. 2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회에서 최우수상을 받은 토마스농장의 대표 프로그램입니다.",
        "tags": ["농촌진흥청 최우수상", "허브·장미", "만들기", "생태전환"],
        "icon": "flower",
        "award": True,
    },
    {
        "id": "p4",
        "num": "04",
        "title": "생태틀밭·생태텃밭·생태정원 체험",
        "short": "흙과 씨앗, 계절의 변화를 몸으로 배우는 생태 체험",
        "body": "생태틀밭과 생태텃밭, 생태정원을 걸으며 흙과 씨앗, 계절의 변화를 몸으로 배웁니다. 기후생태와 생물다양성, 생태전환의 이야기를 자연 속에서 나눕니다.",
        "tags": ["생태틀밭", "생태텃밭", "생태정원", "계절 체험"],
        "icon": "field",
    },
    {
        "id": "p5",
        "num": "05",
        "title": "들이좋아 치유힐링 프로그램",
        "short": "들멍·논멍·싱잉볼 테라피·어싱·곤충치유·원예치유로 쉬어 가는 시간",
        "body": "들이좋아 치유힐링 프로그램은 들멍·논멍·싱잉볼 테라피·어싱·곤충치유·원예치유로 구성됩니다. 2시간 프로그램과 다회차 과정으로 운영되며, 네이버 스마트스토어에서 예약할 수 있습니다.",
        "tags": ["2시간", "다회차", "싱잉볼 테라피", "어싱", "곤충·원예치유"],
        "icon": "heart",
        "store": True,
    },
]


def program_cards(items, prefix, show_arrow=True, short=False):
    out = []
    for p in items:
        tags = "".join(f"<li>{t}</li>" for t in p["tags"])
        go = f'<span class="program-go" aria-hidden="true">{ico("arrow")}</span>' if show_arrow else ""
        out.append(
            f"""      <a class="program-card" id="{p['id']}" href="{prefix}programs/index.html#{p['id']}">
        <span class="program-num" aria-hidden="true">{p['num']}</span>
        <span class="program-body">
          <h3>{p['title']}</h3>
          <p>{p['body']}</p>
          <ul class="tags">{tags}</ul>
        </span>
        {go}
      </a>"""
        )
    return '<div class="program-list">\n' + "\n".join(out) + "\n    </div>"


# ================================================================ HOME
def build_home():
    prefix = ""
    title = "토마스농장 | 사천 곤충·원예 교육·치유농장 · 체험 예약"
    desc = "경남 사천시 용현면 토마스농장. 복지원예사·곤충산업전문가가 운영하는 곤충·원예 교육·치유농장으로, 곤충체험·사육상자·굼벵이 허브화분·생태텃밭·들이좋아 치유힐링 프로그램을 운영합니다. 매일 09:00~18:00, 사전 예약제."
    canon = SITE + "/"

    hero_scene = f"""          <div class="hero-scene">
            <svg viewBox="0 0 500 540" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
              <defs>
                <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0" stop-color="#3B7A5E"/><stop offset="1" stop-color="#1E4D3B"/>
                </linearGradient>
                <radialGradient id="glowG" cx="74%" cy="22%" r="48%">
                  <stop offset="0" stop-color="#F4E6C4" stop-opacity=".55"/>
                  <stop offset="1" stop-color="#F4E6C4" stop-opacity="0"/>
                </radialGradient>
              </defs>
              <rect width="500" height="540" fill="url(#skyG)"/>
              <rect width="500" height="540" fill="url(#glowG)"/>
              <circle cx="368" cy="120" r="56" fill="#F2E3C0" opacity=".85"/>
              <circle cx="368" cy="120" r="86" fill="none" stroke="#F2E3C0" stroke-opacity=".2"/>
              <path d="M0 366C90 326 152 342 222 328 302 312 362 336 500 306V540H0Z" fill="#2A6049" opacity=".72"/>
              <path d="M0 406C110 376 192 400 272 384 352 368 422 392 500 376V540H0Z" fill="#1B4735"/>
              <g stroke="#9DBBA6" stroke-opacity=".3" fill="none" stroke-width="1.5">
                <path d="M-20 472C120 442 222 454 300 438"/>
                <path d="M-20 502C120 472 242 488 332 466"/>
                <path d="M-20 532C130 502 262 518 362 494"/>
              </g>
              <g stroke="#E7EFE4" stroke-opacity=".62" fill="none" stroke-width="2" stroke-linecap="round">
                <path d="M64 470V396a74 74 0 0 1 148 0v74"/>
                <path d="M64 470h148"/>
                <path d="M138 322v148"/>
                <path d="M86 362c18-16 36-22 52-22M190 362c-18-16-36-22-52-22"/>
                <path d="M64 428h148"/>
              </g>
              <g stroke="#DFEBDD" stroke-opacity=".85" fill="none" stroke-width="2.4" stroke-linecap="round">
                <path d="M330 478v-52"/>
                <path d="M330 448c-24-2-34-18-34-30 18-2 32 12 34 30Z" fill="#9DBBA6" fill-opacity=".45"/>
                <path d="M330 436c22-2 34-16 34-30-20-2-32 12-34 30Z" fill="#9DBBA6" fill-opacity=".3"/>
              </g>
              <g transform="translate(392 452)">
                <ellipse rx="15" ry="12" fill="#C6953F" opacity=".95"/>
                <path d="M0-12V12" stroke="#1E4D3B" stroke-opacity=".55" stroke-width="1.4"/>
                <circle cx="-5" cy="-3" r="2.3" fill="#1E4D3B" opacity=".8"/>
                <circle cx="5" cy="2" r="2" fill="#1E4D3B" opacity=".8"/>
              </g>
            </svg>
            <div class="hero-scene-caption">
              <strong>곤충 · 원예 · 치유</strong>
              <span>사천 용현, 연간 1,100명이 찾아온 교육농장</span>
            </div>
          </div>"""

    body = f"""<main id="main">
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy reveal">
        <p class="eyebrow">사천 곤충·원예 교육 · 치유농장</p>
        <h1>오감으로 만나는 자연,<br><span class="accent">마음이 쉬어가는</span> 농장</h1>
        <p class="hero-lead">토마스농장은 복지원예사와 곤충산업전문가가 함께 운영하는 교육·치유농장입니다. 곤충 한 마리, 흙 한 줌에서 시작하는 생태 감수성과 쉼의 시간을 사천 용현에서 만나 보세요.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="programs/index.html">{ico('bug')}체험 프로그램 보기</a>
          <a class="btn btn-ghost" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}네이버 톡톡 문의</a>
        </div>
        <ul class="hero-meta">
          <li>{ico('clock')}{HOURS} · 사전 예약제</li>
          <li>{ico('pin')}경남 사천시 용현면</li>
          <li>{ico('phone')}<a href="{TEL_LINK}" style="color:inherit;text-decoration:none;">{TEL}</a></li>
        </ul>
      </div>
      <div class="hero-visual reveal">
{hero_scene}
        <div class="float-card float-card--award">
          <span class="fc-icon">{ico('award')}</span>
          <span><strong>2023 농촌진흥청 최우수상</strong><small>농촌교육농장 교육프로그램 중앙경진대회</small></span>
        </div>
        <div class="float-card float-card--visitors">
          <span class="fc-icon">{ico('users')}</span>
          <span><strong>2025 경상남도지사 표창</strong><small>치유농업 활성화 유공</small></span>
        </div>
      </div>
    </div>
  </section>

  <section class="trust" aria-label="토마스농장 주요 인증과 실적">
    <div class="wrap trust-grid">
      <div class="trust-item">
        <strong>2023 농촌진흥청 최우수상</strong>
        <span>농촌교육농장 교육프로그램 중앙경진대회</span>
      </div>
      <div class="trust-item">
        <strong>2025 경상남도지사 표창</strong>
        <span>농촌자원사업 종합평가회 · 치유농업 유공</span>
      </div>
      <div class="trust-item">
        <strong>연간 1,100명 이상 방문</strong>
        <span>학교·기관·장애인 단체가 함께하는 농장</span>
      </div>
      <div class="trust-item">
        <strong>복지원예사 · 곤충산업전문가</strong>
        <span>대표 석영미가 직접 운영합니다</span>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">THOMAS FARM</p>
        <h2>토마스농장에서 만날 수 있는 것</h2>
        <p>농장 이야기부터 체험 예약, 농산물과 채널, 오시는 길까지 한눈에 살펴보세요.</p>
      </div>
      <div class="grid grid-4">
        <a class="card" href="about/index.html">
          <span class="card-icon">{ico('sprout')}</span>
          <h3>농장소개</h3>
          <p>복지원예사·곤충산업전문가 석영미 대표와 토마스농장의 교육·치유 철학을 소개합니다.</p>
          <span class="card-link">자세히 보기 {ico('arrow')}</span>
        </a>
        <a class="card" href="programs/index.html">
          <span class="card-icon">{ico('bug')}</span>
          <h3>체험·치유</h3>
          <p>곤충체험부터 굼벵이 허브화분, 생태텃밭, 들이좋아 치유힐링까지 5가지 프로그램.</p>
          <span class="card-link">프로그램 보기 {ico('arrow')}</span>
        </a>
        <a class="card" href="store/index.html">
          <span class="card-icon">{ico('store')}</span>
          <h3>스토어·채널</h3>
          <p>네이버 스마트스토어 예약 상품과 블로그·인스타그램·유튜브 공식 채널을 모았습니다.</p>
          <span class="card-link">채널 보기 {ico('arrow')}</span>
        </a>
        <a class="card" href="contact/index.html">
          <span class="card-icon">{ico('pin')}</span>
          <h3>오시는 길·문의</h3>
          <p>주소와 운영시간, 지도 링크, 전화·톡톡·이메일과 자주 묻는 질문을 확인하세요.</p>
          <span class="card-link">문의하기 {ico('arrow')}</span>
        </a>
      </div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">PROGRAMS</p>
        <h2>다섯 가지 체험과 치유</h2>
        <p>아이에게는 첫 자연이, 어른에게는 쉼이 되는 프로그램입니다. 모든 체험은 사전 예약제로 진행됩니다.</p>
      </div>
{program_cards(PROGRAMS, prefix, short=True)}
      <div class="btn-row">
        <a class="btn btn-primary" href="programs/index.html">체험·치유 프로그램 자세히 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap split">
      <div>
        <p class="eyebrow">WHY THOMAS FARM</p>
        <h2>곤충과 원예로 사람을 돌보는 농장</h2>
        <p>토마스농장은 경상남도 사천시 용현면에서 곤충·원예 교육과 치유 프로그램을 운영하는 교육·치유농장입니다. 복지원예사이자 곤충산업전문가인 석영미 대표가 직접 농장을 가꾸고 프로그램을 진행합니다.</p>
        <p>아이들에게 곤충은 가장 가까운 자연입니다. 살아 있는 곤충을 관찰하고, 흙을 만지고, 화분을 만들어 보는 동안 자연을 이해하는 힘이 자랍니다. 어른에게는 들과 논에서 잠시 멈추어 쉬어 가는 시간이 됩니다.</p>
        <p>지속가능한 지구 삶을 위한 기후생태·생물다양성·생태전환 교육을 체험 속에 담아, 놀이와 배움이 함께 가도록 운영하고 있습니다.</p>
        <div class="btn-row">
          <a class="btn btn-ghost" href="about/index.html">농장과 대표 이야기 {ico('arrow')}</a>
        </div>
      </div>
      <div class="split-media">
        <div class="quote-card">
          <p style="font-size:0.86rem;font-weight:800;letter-spacing:0.1em;color:var(--gold);margin-bottom:14px;">AWARD PROGRAM</p>
          <h3 style="margin-bottom:10px;">굼벵이 분변토를 활용한<br>장미·허브 화분 만들기</h3>
          <p style="font-size:0.95rem;color:var(--muted);">2023년 농촌진흥청 ‘농촌교육농장 교육프로그램 중앙경진대회’ 최우수상 수상 프로그램입니다. 식용곤충의 부산물이 식물의 흙으로 다시 태어나는 과정을 체험합니다.</p>
          <div class="who">
            <span class="avatar" aria-hidden="true">{ico('award')}</span>
            <span><strong>농촌진흥청 최우수상</strong><span>2023 · 토마스농장 대표 프로그램</span></span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--forest">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">NUMBERS</p>
        <h2>숫자로 보는 토마스농장</h2>
        <p>학교와 기관, 가족이 함께 찾아온 시간이 쌓여 오늘의 농장이 되었습니다.</p>
      </div>
      <div class="stats">
        <div class="stat"><strong>1,100명+</strong><span>연간 방문 인원</span></div>
        <div class="stat"><strong>5가지</strong><span>체험·치유 프로그램</span></div>
        <div class="stat"><strong>2023 · 2025</strong><span>농촌진흥청 최우수상 · 경상남도지사 표창</span></div>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">FAQ</p>
        <h2>자주 묻는 질문</h2>
        <p>예약과 프로그램에 대해 가장 많이 받는 질문을 모았습니다.</p>
      </div>
{faq_html(FAQ_HOME)}
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-ghost" href="contact/index.html">문의·오시는 길 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    jsonld = [
        ORG,
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "@id": SITE + "/#website",
            "name": "토마스농장",
            "url": SITE + "/",
            "inLanguage": "ko-KR",
            "publisher": {"@id": SITE + "/#organization"},
        },
        faq_ld(FAQ_HOME),
    ]
    return head(title, desc, canon, jsonld, depth=0), header(prefix, "home"), body


# ================================================================ ABOUT
def build_about():
    prefix = "../"
    title = "농장소개 | 토마스농장 — 복지원예사·곤충산업전문가 석영미"
    desc = "경남 사천 토마스농장은 복지원예사·곤충산업전문가 석영미 대표가 운영하는 곤충·원예 교육·치유농장입니다. 대표 이력과 교육 철학, 2023 농촌진흥청 최우수상·2025 경상남도지사 표창 연혁을 소개합니다."
    canon = SITE + "/about/"

    creds = [
        "복지원예사",
        "곤충산업전문가",
        "한국산업곤충사업단 영농조합법인 운영이사",
        "사천미래교육지구 마을강사",
        "사천시농업기술센터 귀농닥터",
    ]
    cred_html = "\n".join(f"          <li>{c}</li>" for c in creds)

    body = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
{breadcrumb(prefix, '농장소개')}
      <p class="eyebrow">ABOUT THOMAS FARM</p>
      <h1>흙과 곤충, 사람을 잇는 농장</h1>
      <p class="lead">사천 용현의 작은 농장에서 곤충을 가르치고, 흙을 만지고, 마음을 쉬게 합니다. 복지원예사이자 곤충산업전문가인 석영미 대표가 직접 운영하는 교육·치유농장 토마스농장입니다.</p>
      <div class="page-hero-meta">
        <span class="pill">{ico('award')}2023 농촌진흥청 최우수상</span>
        <span class="pill">{ico('medal')}2025 경상남도지사 표창</span>
        <span class="pill">{ico('users')}연간 1,100명 이상 방문</span>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap profile-grid">
      <aside class="profile-card">
        <div class="profile-avatar" aria-hidden="true">석</div>
        <h2>석영미</h2>
        <p class="role">토마스농장 대표</p>
        <ul class="credential-list">
{cred_html}
        </ul>
        <div class="divider"></div>
        <a class="btn btn-primary btn-block btn-sm" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}대표에게 톡톡 문의</a>
      </aside>

      <div>
        <p class="eyebrow">OUR STORY</p>
        <h2>곤충과 원예로 사람을 돌보는 일</h2>
        <p>토마스농장은 경상남도 사천시 용현면에서 곤충·원예 교육과 치유 프로그램을 운영하는 교육·치유농장입니다. 복지원예사이자 곤충산업전문가인 석영미 대표가 농장을 가꾸고, 프로그램을 기획하고, 현장에서 직접 사람들을 만납니다.</p>
        <p>곤충은 아이들에게 가장 가까운 자연입니다. 살아 있는 곤충을 눈으로 보고 손으로 만지고, 직접 사육상자와 화분을 만드는 과정에서 자연을 이해하는 힘과 생명을 돌보는 마음이 자랍니다. 어른들에게는 들과 논, 정원을 걸으며 잠시 멈추어 쉬어 가는 시간이 됩니다.</p>
        <p>지속가능한 지구 삶을 위한 기후생태·생물다양성·생태전환 교육을 체험 속에 담고 있습니다. 놀이처럼 시작한 체험이 오래 남는 배움이 되도록, 대상과 계절에 맞추어 프로그램을 운영합니다.</p>

        <ul class="values">
          <li>
            <h3>오감으로 배우는 생태교육</h3>
            <p>보고, 만지고, 심고, 키우는 과정을 통해 기후생태와 생물다양성을 몸으로 익힙니다.</p>
          </li>
          <li>
            <h3>돌봄이 있는 체험</h3>
            <p>작은 생명을 키우는 경험이 책임감과 배려로 이어지도록 프로그램을 설계합니다.</p>
          </li>
          <li>
            <h3>지역과 함께하는 농장</h3>
            <p>학교와 기관, 장애인·복지 단체와 함께하며 지역의 교육과 치유를 이어 왔습니다.</p>
          </li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">HISTORY &amp; AWARDS</p>
        <h2>수상과 연혁</h2>
        <p>프로그램의 완성도와 현장에서의 꾸준한 실천을 인정받아 온 기록입니다.</p>
      </div>
      <div class="split" style="gap:48px;">
        <ol class="timeline">
          <li>
            <span class="year">2023</span>
            <h3>농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회 최우수상</h3>
            <p>‘굼벵이 분변토를 활용한 장미·허브 화분 만들기’ 프로그램으로 최우수상을 받았습니다. 식용곤충의 부산물을 활용한 생태전환 교육으로 높은 평가를 받았습니다.</p>
          </li>
          <li>
            <span class="year">2025</span>
            <h3>경상남도 농촌자원사업 종합평가회 — 경상남도지사 표창</h3>
            <p>치유농업 활성화 유공으로 경상남도지사 표창을 수상했습니다. 곤충 테마 농장 운영과 다양한 체험 프로그램, 장애인 단체·학교와의 협업이 공로로 인정받았습니다.</p>
          </li>
          <li>
            <span class="year">TODAY</span>
            <h3>연간 1,100명 이상이 찾아오는 교육·치유농장</h3>
            <p>매일 09:00~18:00 사전 예약제로 운영하며, 곤충체험·원예체험·치유 프로그램을 이어 가고 있습니다.</p>
          </li>
        </ol>
        <div class="grid" style="gap:20px;">
          <div class="award-card">
            <span class="medal" aria-hidden="true">{ico('award')}</span>
            <div>
              <span class="award-year">2023 · 농촌진흥청</span>
              <h3>농촌교육농장 교육프로그램 중앙경진대회 최우수상</h3>
              <p>굼벵이 분변토를 활용한 장미 허브 화분 만들기</p>
            </div>
          </div>
          <div class="award-card">
            <span class="medal" aria-hidden="true">{ico('medal')}</span>
            <div>
              <span class="award-year">2025 · 경상남도</span>
              <h3>농촌자원사업 종합평가회 경상남도지사 표창</h3>
              <p>치유농업 활성화 유공 · 연간 1,100명 이상 방문</p>
            </div>
          </div>
          <div class="note">
            {ico('info')}
            <span>토마스농장의 수상과 활동은 사천시와 지역 언론을 통해 소개되었습니다. 방문 전 최신 운영 일정은 전화나 네이버 톡톡으로 확인해 주세요.</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">WHO WE WELCOME</p>
        <h2>이런 분들이 찾아옵니다</h2>
        <p>대상과 인원에 맞춰 프로그램을 조정해 드립니다.</p>
      </div>
      <div class="audience-grid">
        <div class="audience">
          <span class="ico">{ico('school')}</span>
          <h3>학교·유치원</h3>
          <p>현장학습과 생태교육, 곤충·원예 체험</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('users')}</span>
          <h3>기관·복지·장애인 단체</h3>
          <p>단체 체험과 맞춤형 치유 프로그램</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('family')}</span>
          <h3>가족·개인</h3>
          <p>주말 나들이, 아이와 함께하는 체험</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('heart')}</span>
          <h3>쉼이 필요한 분</h3>
          <p>들이좋아 치유힐링 2시간·다회차 과정</p>
        </div>
      </div>
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-primary" href="{prefix}programs/index.html">체험·치유 프로그램 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    jsonld = [
        ORG,
        {
            "@context": "https://schema.org",
            "@type": "Person",
            "@id": SITE + "/about/#seokyeongmi",
            "name": "석영미",
            "jobTitle": "토마스농장 대표",
            "description": "복지원예사, 곤충산업전문가. 한국산업곤충사업단 영농조합법인 운영이사, 사천미래교육지구 마을강사, 사천시농업기술센터 귀농닥터.",
            "worksFor": {"@id": SITE + "/#organization"},
            "knowsAbout": ["복지원예", "곤충산업", "치유농업", "생태전환교육"],
        },
        breadcrumb_ld(prefix, "농장소개", "/about/"),
    ]
    return head(title, desc, canon, jsonld, depth=1), header(prefix, "about"), body


# ================================================================ PROGRAMS
def build_programs():
    prefix = "../"
    title = "체험·치유 프로그램 | 토마스농장 — 곤충체험·허브화분·들이좋아 치유힐링"
    desc = "토마스농장의 5가지 체험·치유 프로그램. 오감 곤충체험, 장수풍뎅이·넓적사슴벌레 사육상자 만들기, 굼벵이 분변토 허브화분(농촌진흥청 최우수상), 생태틀밭·생태텃밭·생태정원, 들이좋아 치유힐링(2시간·다회차). 학교·기관·장애인 단체·가족 예약 안내."
    canon = SITE + "/programs/"

    details = []
    icons = {"p1": "bug", "p2": "leaf", "p3": "flower", "p4": "field", "p5": "heart"}
    for p in PROGRAMS:
        tags = "".join(f"<li>{t}</li>" for t in p["tags"])
        extra = ""
        if p.get("store"):
            extra = f"""
          <div class="btn-row" style="margin-top:18px;">
            <a class="btn btn-primary btn-sm" href="{HEALING}" target="_blank" rel="noopener">{ico('calendar')}치유힐링 2시간 예약</a>
            <a class="btn btn-ghost btn-sm" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}톡톡 문의</a>
          </div>"""
        elif p.get("award"):
            extra = f"""
          <div class="note" style="margin-top:18px;">
            {ico('award')}
            <span>2023년 농촌진흥청 ‘농촌교육농장 교육프로그램 중앙경진대회’ 최우수상 수상 프로그램입니다.</span>
          </div>"""
        details.append(
            f"""      <article class="program-card" id="{p['id']}" style="align-items:flex-start;">
        <span class="program-num" aria-hidden="true">{ico(icons[p['id']])}</span>
        <div class="program-body">
          <h3>{p['title']}</h3>
          <p>{p['body']}</p>
          <ul class="tags">{tags}</ul>{extra}
        </div>
      </article>"""
        )
    detail_html = '<div class="program-list">\n' + "\n".join(details) + "\n    </div>"

    services = [
        {
            "@type": "Service",
            "name": p["title"],
            "description": p["body"],
            "serviceType": "농촌체험·치유 프로그램",
            "provider": {"@id": SITE + "/#organization"},
            "areaServed": {"@type": "AdministrativeArea", "name": "경상남도 사천시"},
            "url": SITE + "/programs/#" + p["id"],
        }
        for p in PROGRAMS
    ]

    body = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
{breadcrumb(prefix, '체험·치유')}
      <p class="eyebrow">PROGRAMS</p>
      <h1>체험하고, 가꾸고, 쉬어 가는 시간</h1>
      <p class="lead">곤충을 만나고 흙을 만지고, 들과 논에서 마음을 쉬게 하는 다섯 가지 프로그램. 유아부터 어르신까지, 학교·기관·장애인 단체까지 대상에 맞추어 진행합니다.</p>
      <div class="page-hero-meta">
        <span class="pill">{ico('calendar')}사전 예약제</span>
        <span class="pill">{ico('clock')}매일 09:00~18:00</span>
        <span class="pill">{ico('heart')}치유힐링 2시간 · 다회차</span>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">5 PROGRAMS</p>
        <h2>토마스농장의 체험·치유 프로그램</h2>
        <p>프로그램의 내용과 소요 시간, 준비물은 대상과 인원에 맞추어 안내해 드립니다. 원하시는 프로그램을 예약 시 말씀해 주세요.</p>
      </div>
{detail_html}
      <div class="note" style="margin-top:28px;">
        {ico('info')}
        <span>프로그램의 세부 내용과 일정은 농장 사정과 계절에 따라 조정될 수 있습니다. 방문 전 전화(010-4234-5145)나 네이버 톡톡으로 확인해 주세요.</span>
      </div>
    </div>
  </section>

  <section class="section section--forest">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">HOW TO RESERVE</p>
        <h2>예약은 이렇게 진행됩니다</h2>
        <p>날짜와 인원, 대상만 알려 주시면 나머지는 농장이 맞춰 드립니다.</p>
      </div>
      <ol class="steps">
        <li>
          <h3>문의</h3>
          <p>전화나 네이버 톡톡으로 방문 희망 날짜와 인원, 대상(학교·기관·가족 등)을 알려 주세요.</p>
        </li>
        <li>
          <h3>프로그램 협의</h3>
          <p>인원과 연령, 계절에 맞는 프로그램과 일정을 함께 정합니다. 단체는 상담 후 확정합니다.</p>
        </li>
        <li>
          <h3>방문·체험</h3>
          <p>예약이 확정되면 정해진 시간에 방문해 체험을 진행합니다. 편한 복장과 신발을 준비해 주세요.</p>
        </li>
      </ol>
      <div class="btn-row" style="justify-content:center;margin-top:36px;">
        <a class="btn btn-gold" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}네이버 톡톡 문의</a>
        <a class="btn btn-ghost" style="border-color:rgba(255,255,255,.4);color:#fff;" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">FOR EVERYONE</p>
        <h2>대상별로 맞춰 드립니다</h2>
        <p>같은 체험도 대상에 따라 이야기와 활동을 달리합니다.</p>
      </div>
      <div class="audience-grid">
        <div class="audience">
          <span class="ico">{ico('school')}</span>
          <h3>학교·유치원</h3>
          <p>현장학습·생태교육 연계, 학급 단위 체험</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('users')}</span>
          <h3>기관·복지·장애인 단체</h3>
          <p>단체 인원에 맞춘 체험과 치유 프로그램</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('family')}</span>
          <h3>가족·개인</h3>
          <p>아이와 함께하는 곤충·원예 체험</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('heart')}</span>
          <h3>어르신·쉼이 필요한 분</h3>
          <p>들이좋아 치유힐링 2시간·다회차</p>
        </div>
      </div>
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-primary" href="{prefix}store/index.html">스토어·채널에서 예약 상품 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    jsonld = [
        ORG,
        *services,
        breadcrumb_ld(prefix, "체험·치유", "/programs/"),
    ]
    return head(title, desc, canon, jsonld, depth=1), header(prefix, "programs"), body


# ================================================================ STORE
def build_store():
    prefix = "../"
    title = "스토어·채널 | 토마스농장 — 스마트스토어·블로그·인스타그램·유튜브"
    desc = "토마스농장의 네이버 스마트스토어와 들이좋아 치유힐링 2시간 예약 상품, 네이버 톡톡, 공식 블로그·인스타그램·유튜브·페이스북·리틀리 채널을 한곳에서 확인하세요."
    canon = SITE + "/store/"

    channels = [
        ("store", "네이버 스마트스토어", "토마스농장의 체험·치유 상품과 농장 이야기를 만나보세요", STORE, "smartstore.naver.com/kthomas"),
        ("chat", "네이버 톡톡", "예약·프로그램 문의를 가장 빠르게 주고받을 수 있습니다", TALK, "talk.naver.com/WC0I7A"),
        ("blog", "네이버 블로그", "농장의 계절과 프로그램 소식을 사진으로 기록합니다", BLOG, "blog.naver.com/sukmaria"),
        ("instagram", "인스타그램", "현장의 순간과 일상을 짧은 영상과 사진으로 전합니다", IG, "@kthomas_anne"),
        ("youtube", "유튜브", "농장 소개와 체험 현장을 영상으로 볼 수 있습니다", YT, "@kthomas4000"),
        ("facebook", "페이스북", "토마스농장의 소식과 활동을 공유합니다", FB, "kthomasfarm"),
        ("link", "리틀리", "토마스농장의 여러 채널을 한 번에 연결합니다", LITTLY, "litt.ly/thomasfarm"),
    ]
    ch_html = []
    for icon, name, desc_, url, handle in channels:
        ch_html.append(
            f"""        <a class="channel" href="{url}" target="_blank" rel="noopener">
          <span class="ch-icon" aria-hidden="true">{ico(icon)}</span>
          <span class="ch-body"><strong>{name}</strong><span>{desc_}<br>{handle}</span></span>
          <span class="arrow" aria-hidden="true">{ico('arrow-up-right')}</span>
        </a>"""
        )
    ch_html = "\n".join(ch_html)

    body = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
{breadcrumb(prefix, '스토어·채널')}
      <p class="eyebrow">STORE &amp; CHANNELS</p>
      <h1>예약하고, 구경하고, 이어지는 채널</h1>
      <p class="lead">치유힐링 프로그램은 스마트스토어에서 예약하실 수 있습니다. 농장의 일상과 프로그램 소식은 블로그·인스타그램·유튜브에서 가장 먼저 만나보세요.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap split" style="align-items:stretch;">
      <div class="hero-card">
        <div>
          <span class="badge-line">{ico('calendar')}스마트스토어 예약 상품</span>
          <h3>들이좋아 치유힐링<br>2시간 프로그램</h3>
          <p>들멍·논멍·싱잉볼 테라피·어싱·곤충치유·원예치유로 구성된 토마스농장의 치유힐링 프로그램입니다. 2시간 과정과 다회차 과정으로 운영됩니다.</p>
        </div>
        <div>
          <div class="btn-row" style="margin-top:0;">
            <a class="btn btn-gold" href="{HEALING}" target="_blank" rel="noopener">{ico('store')}예약 상품 보기</a>
            <a class="btn btn-ghost" style="border-color:rgba(255,255,255,.45);color:#fff;" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}톡톡 상담</a>
          </div>
          <p style="margin:14px 0 0;font-size:0.8rem;color:#b9cfc1;">예약·일정은 스마트스토어 상품 페이지와 톡톡에서 확인해 주세요.</p>
        </div>
      </div>
      <div>
        <p class="eyebrow">SMARTSTORE</p>
        <h2>토마스농장 스마트스토어</h2>
        <p>토마스농장은 네이버 스마트스토어에서 체험·치유 프로그램을 예약받고 있습니다. 굼벵이 분변토 허브화분 만들기처럼 농촌진흥청 최우수상을 받은 프로그램도 만나보실 수 있습니다.</p>
        <p>스토어에서 예약이 어려우시면 전화나 톡톡으로 문의해 주세요. 인원과 일정에 맞춰 안내해 드립니다.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어 바로가기</a>
        </div>
        <div class="note" style="margin-top:24px;">
          {ico('info')}
          <span>상품 구성과 운영 일정은 스마트스토어 페이지의 안내를 기준으로 합니다. 방문 전 최신 정보를 확인해 주세요.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">OFFICIAL CHANNELS</p>
        <h2>공식 채널</h2>
        <p>토마스농장의 소식은 아래 채널에서 전합니다. 채널을 누르면 새 창에서 열립니다.</p>
      </div>
      <div class="channel-grid">
{ch_html}
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">VISIT</p>
        <h2>예약 전에 확인해 주세요</h2>
      </div>
      <div class="grid grid-3">
        <div class="card" style="box-shadow:none;">
          <span class="card-icon">{ico('clock')}</span>
          <h3>매일 09:00 ~ 18:00</h3>
          <p>체험과 치유 프로그램은 사전 예약제로 운영됩니다.</p>
        </div>
        <div class="card" style="box-shadow:none;">
          <span class="card-icon">{ico('calendar')}</span>
          <h3>날짜·인원 먼저</h3>
          <p>방문 희망 날짜와 인원, 대상을 알려 주시면 맞춰 안내해 드립니다.</p>
        </div>
        <div class="card" style="box-shadow:none;">
          <span class="card-icon">{ico('phone')}</span>
          <h3>전화·톡톡 상담</h3>
          <p>{TEL} · 네이버 톡톡으로 편하게 문의하세요.</p>
        </div>
      </div>
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-ghost" href="{prefix}contact/index.html">오시는 길·FAQ 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    jsonld = [
        ORG,
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "토마스농장 공식 채널",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "item": {"@type": "WebSite", "name": name, "url": url},
                }
                for i, (icon, name, desc_, url, handle) in enumerate(channels)
            ],
        },
        breadcrumb_ld(prefix, "스토어·채널", "/store/"),
    ]
    return head(title, desc, canon, jsonld, depth=1), header(prefix, "store"), body


# ================================================================ CONTACT
def build_contact():
    prefix = "../"
    title = "오시는 길·문의 | 토마스농장 — 경남 사천시 용현면 통양1길 221-67"
    desc = "토마스농장 오시는 길과 문의 안내. 주소 경상남도 사천시 용현면 통양1길 221-67, 운영시간 매일 09:00~18:00(사전 예약제), 전화 010-4234-5145, 이메일 sukmaria@naver.com, 네이버 톡톡 상담. 자주 묻는 질문 수록."
    canon = SITE + "/contact/"

    naver_map = "https://map.naver.com/p/search/" + "%ED%86%A0%EB%A7%88%EC%8A%A4%EB%86%8D%EC%9E%A5"
    kakao_map = "https://map.kakao.com/link/search/" + "%ED%86%A0%EB%A7%88%EC%8A%A4%EB%86%8D%EC%9E%A5"

    body = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
{breadcrumb(prefix, '오시는 길·문의')}
      <p class="eyebrow">CONTACT &amp; DIRECTIONS</p>
      <h1>사천 용현, 토마스농장으로 오시는 길</h1>
      <p class="lead">경상남도 사천시 용현면 통양1길 221-67. 체험과 치유 프로그램은 사전 예약제로 운영되니, 방문 전에 날짜와 인원을 알려 주세요.</p>
      <div class="page-hero-meta">
        <span class="pill">{ico('clock')}{HOURS}</span>
        <span class="pill">{ico('phone')}{TEL}</span>
        <span class="pill">{ico('pin')}경남 사천시 용현면</span>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap contact-grid">
      <div class="info-card">
        <h2 style="font-size:1.45rem;margin-bottom:18px;">연락처와 운영 안내</h2>
        <ul class="info-list">
          <li>
            <span class="ico" aria-hidden="true">{ico('pin')}</span>
            <div>
              <span class="dt">주소</span>
              <span class="dd">{ADDR}<span class="sub">네이버지도·카카오맵에서 ‘토마스농장’ 검색</span></span>
            </div>
          </li>
          <li>
            <span class="ico" aria-hidden="true">{ico('clock')}</span>
            <div>
              <span class="dt">운영시간</span>
              <span class="dd">{HOURS}<span class="sub">체험·치유 프로그램은 사전 예약제</span></span>
            </div>
          </li>
          <li>
            <span class="ico" aria-hidden="true">{ico('phone')}</span>
            <div>
              <span class="dt">전화</span>
              <span class="dd"><a href="{TEL_LINK}">{TEL}</a><span class="sub">예약·프로그램 문의</span></span>
            </div>
          </li>
          <li>
            <span class="ico" aria-hidden="true">{ico('mail')}</span>
            <div>
              <span class="dt">이메일</span>
              <span class="dd"><a href="mailto:{EMAIL}">{EMAIL}</a><span class="sub">보조: {EMAIL2}</span></span>
            </div>
          </li>
          <li>
            <span class="ico" aria-hidden="true">{ico('chat')}</span>
            <div>
              <span class="dt">네이버 톡톡</span>
              <span class="dd"><a href="{TALK}" target="_blank" rel="noopener">톡톡으로 문의하기</a><span class="sub">가장 빠르게 답변드립니다</span></span>
            </div>
          </li>
        </ul>
      </div>

      <div>
        <div class="map-panel">
          <svg class="map-bg" viewBox="0 0 600 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
            <rect width="600" height="420" fill="#EEF2E7"/>
            <path d="M-20 300C80 250 150 290 220 265 300 236 350 268 430 240 500 216 560 240 620 214V420H-20Z" fill="#DDE8D8"/>
            <path d="M-20 150C70 120 130 150 200 128 280 104 330 132 410 110 480 92 550 112 620 92" fill="none" stroke="#C9D8C9" stroke-width="26"/>
            <path d="M90 -20V440" stroke="#fff" stroke-width="16"/>
            <path d="M420 -20V440" stroke="#fff" stroke-width="12"/>
            <path d="M-20 340H620" stroke="#fff" stroke-width="10"/>
            <circle cx="120" cy="120" r="26" fill="#CFDEC9"/>
            <circle cx="500" cy="330" r="34" fill="#CFDEC9"/>
            <circle cx="300" cy="200" r="18" fill="#CFDEC9"/>
            <path d="M180 60h70v46h-70zM470 120h80v60h-80zM60 240h64v54H60z" fill="#E4EADB" stroke="#CBD9C6"/>
          </svg>
          <div class="map-pin" aria-hidden="true">
            <span class="pin">{ico('pin')}</span>
            <span class="label">토마스농장</span>
          </div>
          <div class="map-actions">
            <a class="btn btn-primary" href="{naver_map}" target="_blank" rel="noopener">{ico('pin')}네이버지도</a>
            <a class="btn btn-ghost" style="background:#fff;" href="{kakao_map}" target="_blank" rel="noopener">{ico('pin')}카카오맵</a>
          </div>
        </div>
        <div class="note" style="margin-top:18px;">
          {ico('info')}
          <span>지도는 검색 링크로 연결됩니다. 길 안내는 네이버지도·카카오맵에서 ‘토마스농장’ 또는 ‘{ADDR}’로 검색해 주세요.</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">FAQ</p>
        <h2>자주 묻는 질문</h2>
        <p>방문 전에 자주 확인하시는 내용을 모았습니다.</p>
      </div>
{faq_html(FAQ_ALL)}
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head center">
        <p class="eyebrow">BEFORE YOU VISIT</p>
        <h2>방문 전 확인 사항</h2>
      </div>
      <div class="grid grid-3">
        <div class="card" style="box-shadow:none;">
          <span class="card-icon">{ico('check')}</span>
          <h3>사전 예약</h3>
          <p>체험과 치유 프로그램은 예약 후 방문해 주세요. 당일 방문은 일정에 따라 어려울 수 있습니다.</p>
        </div>
        <div class="card" style="box-shadow:none;">
          <span class="card-icon">{ico('users')}</span>
          <h3>단체 상담</h3>
          <p>학교·기관·장애인 단체는 인원과 일정을 알려 주시면 맞춤으로 협의해 드립니다.</p>
        </div>
        <div class="card" style="box-shadow:none;">
          <span class="card-icon">{ico('heart')}</span>
          <h3>편한 복장</h3>
          <p>흙과 물을 만지는 체험이 있으니 편한 복장과 신발을 준비해 주세요.</p>
        </div>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    jsonld = [
        ORG,
        faq_ld(FAQ_ALL),
        breadcrumb_ld(prefix, "오시는 길·문의", "/contact/"),
    ]
    return head(title, desc, canon, jsonld, depth=1), header(prefix, "contact"), body


# ================================================================ write
FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="16" fill="#1E4D3B"/>
  <g fill="none" stroke="#F0E3CB" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M32 52V30"/>
    <path d="M32 34c0-9-7-13-15-13 0 9 7 13 15 13z"/>
    <path d="M32 40c0-9 7-13 15-13 0 9-7 13-15 13z"/>
  </g>
</svg>
"""

SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{site}/</loc>
    <lastmod>2026-12-03</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>{site}/about/</loc>
    <lastmod>2026-12-03</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>{site}/programs/</loc>
    <lastmod>2026-12-03</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>{site}/store/</loc>
    <lastmod>2026-12-03</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
  <url>
    <loc>{site}/contact/</loc>
    <lastmod>2026-12-03</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
</urlset>
""".format(site=SITE)

ROBOTS = """User-agent: *
Allow: /

Sitemap: {site}/sitemap.xml
""".format(site=SITE)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", os.path.relpath(full, os.path.dirname(ROOT)), len(content))


def main():
    pages = {
        "index.html": build_home(),
        "about/index.html": build_about(),
        "programs/index.html": build_programs(),
        "store/index.html": build_store(),
        "contact/index.html": build_contact(),
    }
    for path, (head_html, header_html, body_html) in pages.items():
        depth = path.count("/")
        prefix = "../" * depth
        html = head_html + header_html + body_html.replace("__P__", prefix) + FOOTER.replace("__P__", prefix)
        write(path, html)
    write("assets/favicon.svg", FAVICON)
    write("sitemap.xml", SITEMAP)
    write("robots.txt", ROBOTS)


if __name__ == "__main__":
    main()
