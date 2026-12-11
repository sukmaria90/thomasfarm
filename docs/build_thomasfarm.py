#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""토마스농장 홈페이지 빌더 (v3)

  실행: python3 docs/build_thomasfarm.py
  산출: 저장소 루트의 5개 페이지 + sitemap.xml + robots.txt + favicon
  원칙: 확인된 사실만 표기(Naver 스마트스토어 2026-12-03 확인값), SEO·AEO·GEO 구조화 데이터 포함
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # 저장소 루트
SITE = "https://thomasfarm.kr"  # 도메인 연결 시 이 값만 바꾸면 전체 반영

NAME = "토마스농장"
TEL = "010-4234-5145"
TEL_LINK = "tel:01042345145"
TEL2 = "010-3465-5145"
TEL2_LINK = "tel:01034655145"
EMAIL = "sukmaria@hanmail.net"
EMAIL2 = "songtoma88@gmail.com"
EMAIL_NAME = "석영미"
EMAIL2_NAME = "송광희"

OWNERS = "석영미 · 송광희"
OWNER_TITLE = "토마스농장 대표부부"
OWNER_ROLE = "복지원예사·곤충산업전문가"
CREDS = [
    "복지원예사, 평생교육사, 중등정교사",
    "곤충산업전문가, 굼벵이사육사",
    "한국산업곤충사업단 영농조합법인 운영이사",
    "경상국립대학교 산학협력단 친환경농산물 품질인증센터 공정성위원",
]
OWNER_DESC = (
    "복지원예사·평생교육사·중등정교사, 곤충산업전문가·굼벵이사육사. "
    "한국산업곤충사업단 영농조합법인 운영이사, "
    "경상국립대학교 산학협력단 친환경농산물 품질인증센터 공정성위원."
)
HEALING_TARGET = "장애인·성인·어르신 단체"
ADDR = "경상남도 사천시 용현면 통양1길 221-67"
HOURS = "매일 09:00 ~ 18:00"
LAT = 35.036923
LNG = 128.061509
TALK = "https://talk.naver.com/WC0I7A"
STORE = "https://smartstore.naver.com/kthomas"
PRODUCT_BASE = STORE + "/products/"
HEALING = PRODUCT_BASE + "12714622201"
BLOG = "https://blog.naver.com/sukmaria"
IG = "https://www.instagram.com/kthomas_anne"
YT = "https://www.youtube.com/@kthomas4000"
FB = "https://www.facebook.com/kthomasfarm"
LITTLY = "https://litt.ly/thomasfarm"
NAVER_MAP = "https://map.naver.com/p/search/" + "%ED%86%A0%EB%A7%88%EC%8A%A4%EB%86%8D%EC%9E%A5"
KAKAO_MAP = "https://map.kakao.com/link/search/" + "%ED%86%A0%EB%A7%88%EC%8A%A4%EB%86%8D%EC%9E%A5"
GOOGLE_MAP = "https://www.google.com/maps/search/?api=1&query=35.036923,128.061509"
OSM_EMBED = (
    "https://www.openstreetmap.org/export/embed.html"
    "?bbox=128.0555%2C35.0324%2C128.0675%2C35.0414&layer=mapnik&marker=35.036923%2C128.061509"
)

# 내부 링크는 index.html을 쓰지 않고 폴더 경로로 통일한다(canonical·sitemap의 대표 URL과 일치).
#   루트 페이지(prefix="")  → "about/", "programs/" …  / 홈은 "./"
#   하위 페이지(prefix="../") → "../about/", "../programs/" … / 홈은 "../"
NAV = [
    ("홈", "", "home"),
    ("농장소개", "about/", "about"),
    ("체험·프로그램", "programs/", "programs"),
    ("스토어·상품", "store/", "store"),
    ("오시는 길", "contact/", "contact"),
]


# AEO: 온라인 예약 인원 기준과 치유힐링 가격 기준 — 모든 안내에서 같은 문장으로 쓴다.
GROUP_NOTE = (
    "온라인(스마트스토어) 예약은 5명 이상 단체 기준이며, "
    "개인·소규모(2~4명) 방문은 전화(010-4234-5145·010-3465-5145) 또는 "
    "네이버 톡톡으로 문의해 주세요."
)
HEALING_PRICE_NOTE = (
    "들이좋아 치유힐링과 기관·단체 맞춤형 프로그램은 2시간 1인 40,000원 기준이며, "
    "시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내)."
)

# GEO: 수상·실적 검증 출처
SRC_FNNEWS = "https://www.fnnews.com/news/202311201128377831"
SRC_NEWSRO = "https://www.newsro.kr/articles/1474442"
SRC_SACHEON = "https://www.sacheon.go.kr/agriculture/4000gaza/04451.web"


def ext_link(href, text, cls=""):
    """새 창으로 여는 외부 출처 링크."""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{text}</a>'


def nav_href(prefix, path):
    """내부 폴더 링크 — index.html 없이 prefix와 폴더 경로만 합친다."""
    if not path:
        return prefix or "./"
    return prefix + path

# ---------------------------------------------------------------- icons
I = {
    "leaf": '<path d="M4 20c0-8 6-14 16-15-1 10-6 15-16 15z"/><path d="M4 20c3-5 7-8 12-10"/>',
    "bug": '<ellipse cx="12" cy="13" rx="5.5" ry="6.5"/><path d="M12 6.5V3M8.5 5 6.5 2.8M15.5 5l2-2.2M6.8 11H3.2M20.8 11h-3.6M6.8 15.5H3.4M20.6 15.5h-3.4"/>',
    "sprout": '<path d="M12 21v-8"/><path d="M12 13C12 8 8 6 4 6c0 5 4 7 8 7z"/><path d="M12 15c0-5 4-7 8-7 0 5-4 7-8 7z"/>',
    "flower": '<circle cx="12" cy="9" r="2.4"/><path d="M12 6.6c0-2.2 1-3.6 2.4-3.6 1.3 0 2 1 1.6 2.4-.4 1.4-2 2.4-4 1.2zM12 6.6c0-2.2-1-3.6-2.4-3.6-1.3 0-2 1-1.6 2.4.4 1.4 2 2.4 4 1.2zM14.4 9c2.2 0 3.6 1 3.6 2.4 0 1.3-1 2-2.4 1.6-1.4-.4-2.4-2-1.2-4zM9.6 9c-2.2 0-3.6 1-3.6 2.4 0 1.3 1 2 2.4 1.6 1.4-.4 2.4-2 1.2-4z"/><path d="M12 21v-7"/>',
    "field": '<path d="M3 20h18M5 20v-6M10 20v-9M15 20v-6M20 20v-10"/><path d="M3 12c3-1 4.5-3 5-5M12 8c2-1 3-2 3.5-4M18 7c2 0 3-1 3-3"/>',
    "heart": '<path d="M12 20s-7-4.3-7-9a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 4.7-7 9-7 9z"/>',
    "award": '<circle cx="12" cy="9" r="5"/><path d="M9 13.5 8 22l4-2 4 2-1-8.5"/>',
    "medal": '<circle cx="12" cy="14" r="5"/><path d="M12 12v4M9.5 3h5L13 9h-2z"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/><path d="M16 5.2A3.2 3.2 0 0 1 16 11M17.5 14.8c2 .8 3.5 2.6 3.5 5.2"/>',
    "school": '<path d="M3 10 12 5l9 5-9 5-9-5z"/><path d="M6 12.5V18h12v-5.5M12 10h.01M20 11v5"/>',
    "family": '<circle cx="8" cy="8" r="2.6"/><circle cx="16" cy="8" r="2.6"/><path d="M3 20c0-2.9 2.2-4.8 5-4.8s5 1.9 5 4.8M14 20c0-2.9 1.6-4.8 4-4.8"/>',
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
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.3 3.8 5.3 3.8 8.5S14.5 18.2 12 20.5c-2.5-2.3-3.8-5.3-3.8-8.5S9.5 5.8 12 3.5z"/>',
    "home": '<path d="M4 11 12 4l8 7v9H4z"/><path d="M9.5 20v-5.5h5V20"/>',
    "truck": '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>',
    "won": '<circle cx="12" cy="12" r="8.5"/><path d="M7.5 9.5 10 16l2-4.5 2 4.5 2.5-6.5M7 12h10"/>',
}


def ico(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (
        f'<svg{c} width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true" focusable="false">{I[name]}</svg>'
    )


# ---------------------------------------------------------------- data
PROGRAMS = [
    {
        "id": "p1",
        "num": "01",
        "cat": "곤충체험",
        "title": "오감으로 만나는 곤충체험",
        "img": "store-eco3.jpg",
        "alt": "사육통 안에서 장수풍뎅이와 넓적사슴벌레를 관찰하는 토마스농장 곤충체험",
        "answer": "살아 있는 곤충을 보고 만지며 곤충의 몸 구조와 한살이를 익히는 2시간 체험입니다.",
        "points": [
            "살아 있는 곤충을 눈으로 보고 손으로 만지기",
            "곤충의 몸 구조와 한살이를 놀이처럼 익히기",
            "작은 생명을 소중히 여기는 마음 기르기",
        ],
        "time": "2시간",
        "target": "유아·초등·가족",
        "price": "20,000원",
        "product": "12712232730",
        "cta": "곤충체험 포함 상품 보기",
    },
    {
        "id": "p2",
        "num": "02",
        "cat": "만들기",
        "title": "장수풍뎅이·넓적사슴벌레 사육상자 만들기",
        "img": "store-eco1.jpg",
        "alt": "아이들이 참나무발효톱밥과 먹이를 채워 곤충 사육상자를 만드는 토마스농장 만들기 체험",
        "answer": "참나무발효톱밥과 먹이를 채운 사육상자를 직접 만들고, 집으로 가져가 곤충을 키우는 체험입니다.",
        "points": [
            "유충 사육상자(20,000원) 또는 성충 사육상자(40,000원)",
            "참나무발효톱밥과 먹이를 채우고 집을 꾸미기",
            "집에서 곤충을 키우며 생명 돌봄 익히기",
        ],
        "time": "2시간",
        "target": "유아·초등·가족",
        "price": "20,000원 · 40,000원",
        "product": "12714239439",
        "cta": "사육상자 상품 보기",
    },
    {
        "id": "p3",
        "num": "03",
        "cat": "원예·만들기",
        "title": "굼벵이 분변토를 활용한 허브화분(반려화분) 만들기",
        "img": "store-eco2.jpg",
        "alt": "굼벵이 분변토를 활용해 만든 반려화분을 든 토마스농장 원예체험",
        "answer": "굼벵이 분변토로 반려화분을 만드는 토마스농장의 대표 프로그램입니다. 2023년 농촌진흥청 최우수상을 받았습니다.",
        "points": [
            "식용곤충 굼벵이의 분변토로 화분 만들기",
            "곤충의 부산물이 식물의 흙으로 다시 살아나는 과정 체험",
            "식물은 계절에 따라 달라집니다",
        ],
        "time": "2시간",
        "target": "유아·초등·가족·어르신",
        "price": "20,000원",
        "product": "12712381293",
        "cta": "반려화분 상품 보기",
        "award": True,
    },
    {
        "id": "p4",
        "num": "04",
        "cat": "생태교육",
        "title": "생태틀밭·생태텃밭·생태정원 체험",
        "img": "fields.jpg",
        "alt": "논과 밭 사이에 자리한 토마스농장의 생태틀밭과 생태텃밭 전경",
        "answer": "흙과 씨앗, 계절의 변화를 몸으로 배우는 생태 체험입니다. 기후생태·생물다양성을 자연 속에서 나누고 생태감수성이 자연스럽게 키워가는 “생태전환교육”입니다.",
        "points": [
            "생태틀밭·생태텃밭·생태정원 걷기",
            "흙과 씨앗, 계절의 변화 관찰",
            "기후생태·생물다양성·생태전환 이야기",
        ],
        "time": "협의",
        "target": "학교·기관·가족",
        "price": "문의",
        "product": None,
        "cta": "전화로 문의하기",
    },
    {
        "id": "p5",
        "num": "05",
        "cat": "치유·힐링",
        "title": "들이좋아 치유힐링 프로그램",
        "img": "store-healing.jpg",
        "alt": "들이좋아 치유힐링 프로그램에서 사용하는 싱잉볼테라피 도구",
        "answer": "들멍·논멍·싱잉볼테라피·어싱·곤충치유·원예치유로 구성된 2시간 힐링 프로그램입니다.",
        "points": [
            "들멍·논멍으로 들과 논을 천천히 걷기",
            "싱잉볼테라피와 어싱",
            "곤충치유·원예치유, 1회부터 다회차 연간 프로그램까지",
        ],
        "time": "2시간 · 다회차",
        "target": HEALING_TARGET,
        "price": "40,000원",
        "product": "12714622201",
        "cta": "치유힐링 예약하기",
    },
]

PRODUCTS = [
    {
        "id": "12714622201", "group": "program", "img": "store-healing.jpg",
        "name": "들이좋아 치유힐링 2시간",
        "spec": "싱잉볼테라피 · 곤충치유 · 원예체험 · 생태농장누리기",
        "desc": "대상자에 맞춰 1회부터 다회기 연간 프로그램까지 기획하는 맞춤형 치유힐링입니다.",
        "price": 40000, "rating": None, "reviews": None,
        "meta": "2시간 · 장애인·성인·어르신 단체 · 5명 이상 예약",
        "mcat": "체험 프로그램", "mmeta": "2시간 · 5명 이상 단체 예약",
        "badge": "체험 예약", "sold": False, "cta": "스마트스토어에서 예약하기",
        "official": "들이좋아 치유힐링 프로그램(싱잉볼테라피, 곤충치유, 원예체험, 생태농장누리기 등)2시간",
    },
    {
        "id": "12712232730", "group": "program", "img": "store-eco1.jpg",
        "name": "생태전환교육 1 · 유충 사육상자",
        "spec": "곤충 유충 사육상자 만들기 + 곤충체험 + 생태농장 탐방",
        "desc": "장수풍뎅이·넓적사슴벌레 유충 사육상자를 만들고 곤충을 만지고 생태농장을 둘러봅니다.",
        "price": 20000, "rating": "5", "reviews": "1",
        "meta": "2시간 · 1인 20,000원 · 5명 이상 단체 예약",
        "mcat": "체험 프로그램", "mmeta": "2시간 · 5명 이상 단체 예약",
        "badge": None, "sold": False, "cta": "스마트스토어에서 예약하기",
        "official": "생태전환교육1(곤충유충사육상자만들기+곤충체험+생태농장 탐방)2시간",
    },
    {
        "id": "12712381293", "group": "program", "img": "store-eco2.jpg",
        "name": "생태전환교육 2 · 원예체험(반려화분)",
        "spec": "굼벵이 분변토 반려화분 만들기 + 곤충체험 + 생태농장 탐방",
        "desc": "굼벵이 분변토로 나만의 반려화분을 만들고, 곤충체험과 생태농장 탐방을 함께 합니다.",
        "price": 20000, "rating": None, "reviews": None,
        "meta": "2시간 · 1인 20,000원 · 5명 이상 단체 예약",
        "mcat": "체험 프로그램", "mmeta": "2시간 · 5명 이상 단체 예약",
        "badge": None, "sold": False, "cta": "스마트스토어에서 예약하기",
        "official": "생태전환교육2(원예체험+곤충체험+생태농장 탐방)2시간",
    },
    {
        "id": "12714239439", "group": "program", "img": "store-eco3.jpg",
        "name": "생태전환교육 3 · 성충 사육상자",
        "spec": "곤충 성충 사육상자 만들기 + 곤충체험 + 생태농장 탐방",
        "desc": "곤충 성충 사육상자를 만들고 곤충체험과 생태농장 탐방을 함께 합니다.",
        "price": 40000, "rating": None, "reviews": None,
        "meta": "2시간 · 5명 이상 단체 예약 · 날짜와 프로그램은 전화 문의",
        "mcat": "체험 프로그램", "mmeta": "2시간 · 5명 이상 단체 예약",
        "badge": None, "sold": False, "cta": "스마트스토어에서 예약하기",
        "official": "생태전환교육3(곤충성충 사육상자만들기+곤충체험+생태농장 탐방)2시간",
    },
    {
        "id": "7055104290", "group": "food", "img": "store-hwante.jpg",
        "name": "굼벵이환 선물세트 (2g×30포×3통)",
        "spec": "국산 꽃벵이 · 무첨가 청정건조 · 3통 선물세트",
        "desc": "국산 꽃벵이로 만든 고단백 건강환 선물세트입니다. 무첨가 청정건조 공법으로 만들었습니다.",
        "price": 120000, "was": 150000, "disc": "20", "rating": "4.93", "reviews": "14",
        "meta": "2g × 30포 × 3통 선물세트",
        "mcat": "굼벵이환", "mmeta": "2g×30포 3통 선물세트",
        "badge": "선물세트", "sold": False, "cta": "스마트스토어에서 구매하기",
        "official": "굼벵이환 선물세트(2gx30포 3통) 국산 꽃벵이환 고단백 건강환 깐깐한농부",
    },
    {
        "id": "7056069726", "group": "food", "img": "store-hwan1.jpg",
        "name": "굼벵이환 1통 (2g×30포)",
        "spec": "국산 꽃벵이 · 무첨가 청정건조",
        "desc": "국산 꽃벵이로 만든 프리미엄 건강환입니다. 활력과 면역을 채우는 자연단백질환입니다.",
        "price": 50000, "rating": None, "reviews": None,
        "meta": "2g × 30포 1통",
        "mcat": "굼벵이환", "mmeta": "2g×30포 1통",
        "badge": None, "sold": False, "cta": "스마트스토어에서 구매하기",
        "official": "굼벵이환 고단백 자연단백질 국산 꽃벵이환 2gx30포 1통 건강환 깐깐한농부",
    },
    {
        "id": "5008943132", "group": "food", "img": "store-gunjaengi.jpg",
        "name": "굼벵이 건조 100g (33g×3통)",
        "spec": "국산 굼벵이 100% · 저온 순환 건조 · 무료배송 안내",
        "desc": "굼벵이 100% 원물만 사용해 저온 순환 건조했습니다. 환·파우더로 모두 활용할 수 있습니다.",
        "price": 50000, "rating": "5", "reviews": "11",
        "meta": "33g × 3통(100g) · 상품 설명에 무료배송 안내",
        "mcat": "굼벵이 건조", "mmeta": "33g×3통 · 100g",
        "badge": "베스트", "sold": False, "cta": "스마트스토어에서 구매하기",
        "official": "굼벵이 건조 100g(33g×3통) 국산 자연단백질 부모님 선물 건강 영양 간식 토마스농장",
    },
    {
        "id": "10689705491", "group": "food", "img": "store-gosoae.jpg",
        "name": "국내산 고소애환 90포",
        "spec": "2g×30포×3통 · HACCP 인증 · 유산균 플러스",
        "desc": "첨가물 없이 국내에서 사육한 고소애(갈색거저리 유충)만으로 만든 건강 간식입니다.",
        "price": 63000, "rating": None, "reviews": None,
        "meta": "90포 · HACCP 인증",
        "mcat": "고소애환", "mmeta": "2g×30포×3통 · HACCP",
        "badge": None, "sold": True, "cta": "스마트스토어에서 보기",
        "official": "국내산 고소애환 90포 (2g×30포×3통) [HACCP 인증] 유산균 플러스",
    },
    {
        "id": "5007851893", "group": "food", "img": "store-jo.jpg",
        "name": "조영손박사 굼벵이환 100포",
        "spec": "귀농생태마을 상품 · 100포",
        "desc": "조영손박사 굼벵이환 100포입니다. 귀농생태마을 상품입니다.",
        "price": 129000, "rating": "5", "reviews": "7",
        "meta": "100포",
        "mcat": "굼벵이환", "mmeta": "100포",
        "badge": None, "sold": True, "cta": "스마트스토어에서 보기",
        "official": "조영손박사 굼벵이환 100포 [귀농생태마을]",
    },
    {
        "id": "7191627559", "group": "farm", "img": "store-chunnyeoncho.jpg",
        "name": "돌자매천년초 생 줄기 5kg",
        "spec": "가시 제거 안함 · 산지직송",
        "desc": "돌자매천년초 생 줄기 5kg입니다. 가족이 텃밭에서 직접 기르기 시작한 천년초입니다.",
        "price": 70000, "was": 90000, "disc": "22", "rating": "5", "reviews": "1",
        "meta": "5kg · 가시 제거 안함",
        "mcat": "천년초", "mmeta": "5kg · 산지직송",
        "badge": None, "sold": True, "cta": "스마트스토어에서 보기",
        "official": "돌자매천년초 생 줄기 5kg(가시 제거 안함)",
    },
    {
        "id": "5029839250", "group": "farm", "img": "store-noodle.jpg",
        "name": "건강을 담은 단백쌀국수 8개입",
        "spec": "귀농생태마을 · 8개입 · 배송비 3,000원",
        "desc": "건강을 담은 단백쌀국수 8개입입니다. 배송비 3,000원이 있습니다.",
        "price": 24000, "rating": "4", "reviews": "1",
        "meta": "8개입 · 배송비 3,000원",
        "mcat": "단백쌀국수", "mmeta": "8개입 · 배송비 3,000원",
        "badge": None, "sold": True, "cta": "스마트스토어에서 보기",
        "official": "건강을 담은 단백쌀국수 8개입 [귀농생태마을]",
    },
]

HOME_PRODUCT_IDS = ["12714622201", "12712232730", "7055104290", "5008943132"]


def won(n):
    return f"{n:,}"


# 상품 상세 사진 슬라이더 — 좌우 버튼·점·스와이프·키보드
CAROUSEL_JS = """<script>
(function () {
  var root = document.querySelector('[data-carousel]');
  if (!root) return;
  var track = root.querySelector('.pd-track');
  var slides = Array.prototype.slice.call(track.children);
  var dots = Array.prototype.slice.call(root.querySelectorAll('.pd-dot'));
  var prev = root.querySelector('.pd-arrow--prev');
  var next = root.querySelector('.pd-arrow--next');
  var cap = document.querySelector('.pd-caption');
  var cur = 0;
  function width() { return track.clientWidth || 1; }
  function sync() {
    dots.forEach(function (d, n) {
      d.classList.toggle('is-active', n === cur);
      if (n === cur) { d.setAttribute('aria-current', 'true'); } else { d.removeAttribute('aria-current'); }
    });
    if (prev) { prev.disabled = cur === 0; }
    if (next) { next.disabled = cur === slides.length - 1; }
    if (cap) { cap.textContent = slides[cur].getAttribute('data-caption') || ''; }
  }
  function go(i) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    track.scrollTo({ left: cur * width(), behavior: 'smooth' });
    sync();
  }
  var t;
  track.addEventListener('scroll', function () {
    window.clearTimeout(t);
    t = window.setTimeout(function () {
      var i = Math.round(track.scrollLeft / width());
      if (i !== cur) { cur = i; sync(); }
    }, 90);
  }, { passive: true });
  dots.forEach(function (d, n) { d.addEventListener('click', function () { go(n); }); });
  if (prev) { prev.addEventListener('click', function () { go(cur - 1); }); }
  if (next) { next.addEventListener('click', function () { go(cur + 1); }); }
  track.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); }
  });
  window.addEventListener('resize', function () { track.scrollLeft = cur * width(); });
  sync();
})();
</script>"""


# ---------------------------------------------------------------- layout
def head(title, desc, path, ld_blocks, og_image="assets/og-image.jpg", depth=0):
    canon = SITE + path
    prefix = "../" * depth
    ld = "\n".join(
        '  <script type="application/ld+json">\n'
        + json.dumps(b, ensure_ascii=False, indent=2).replace("\n", "\n  ")
        + "\n  </script>"
        for b in ld_blocks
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
  <meta name="theme-color" content="#1C1F1D">
  <link rel="canonical" href="{canon}">
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{prefix}assets/og-image.jpg">
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;600;700&display=swap">
  <link rel="stylesheet" href="{prefix}assets/style.css?v=15">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="토마스농장">
  <meta property="og:locale" content="ko_KR">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}/{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/{og_image}">
{ld}
</head>
<body>
<a class="skip-link" href="#main">본문 바로가기</a>
"""


def header(prefix, active):
    items = []
    for label, href, key in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'        <li><a href="{nav_href(prefix, href)}"{cur}>{label}</a></li>')
    nav_items = "\n".join(items)
    return f"""<header class="site-header">
  <div class="wrap header-in">
    <a class="brand brand-logo-link" href="{nav_href(prefix, '')}" aria-label="토마스농장 홈으로">
      <img class="brand-logo" src="{prefix}assets/logo-transparent.png" alt="토마스농장" width="440" height="195" fetchpriority="high">
    </a>
    <nav class="nav main-nav" id="primary-nav" aria-label="주요 메뉴">
      <ul>
{nav_items}
      </ul>
    </nav>
    <a class="header-tel" href="{TEL_LINK}">{ico('phone')}<span class="tel-text">{TEL}</span></a>
    <button class="nav-toggle" type="button" aria-controls="primary-nav" aria-expanded="false" aria-label="메뉴 열기">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
"""


def channel_strip(variant="top"):
    cls = "channel-strip channel-strip--footer" if variant == "footer" else "channel-strip"
    yt_ico = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4" fill="#FF0000"/><path d="M10 9l5.5 3-5.5 3V9z" fill="#fff"/></svg>'
    ig_ico = '<svg viewBox="0 0 24 24" aria-hidden="true"><defs><linearGradient id="igG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#F58529"/><stop offset="0.5" stop-color="#DD2A7B"/><stop offset="1" stop-color="#8134AF"/></linearGradient></defs><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="url(#igG)" stroke-width="2.2"/><circle cx="12" cy="12" r="4" fill="none" stroke="url(#igG)" stroke-width="2"/><circle cx="17.2" cy="6.8" r="1.2" fill="#DD2A7B"/></svg>'
    blog_ico = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="#03C75A"/><text x="12" y="15.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="#fff" font-family="sans-serif">blog</text></svg>'
    store_ico = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="#03C75A"/><path d="M7.5 10.5L12 7l4.5 3.5V17h-9v-6.5z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/><path d="M10.5 17v-3.5h3V17" fill="none" stroke="#fff" stroke-width="1.6"/></svg>'
    talk_ico = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="11.5" r="8.5" fill="#FEE500"/><path d="M8.5 17.5l-1.5 3 3.5-1.5" fill="#FEE500"/><text x="12" y="14" text-anchor="middle" font-size="6.8" font-weight="800" fill="#191919" font-family="sans-serif">TALK</text></svg>'
    return f"""<section class="{cls}" aria-label="토마스농장 공식 채널 바로가기">
  <div class="wrap channel-grid">
    <a class="channel-btn" href="{YT}" target="_blank" rel="noopener">{yt_ico}<span>유튜브 바로가기</span></a>
    <a class="channel-btn" href="{IG}" target="_blank" rel="noopener">{ig_ico}<span>인스타그램 바로가기</span></a>
    <a class="channel-btn" href="{BLOG}" target="_blank" rel="noopener">{blog_ico}<span>블로그 바로가기</span></a>
    <a class="channel-btn" href="{STORE}" target="_blank" rel="noopener">{store_ico}<span>스마트스토어 바로가기</span></a>
    <a class="channel-btn channel-btn--wide" href="{TALK}" target="_blank" rel="noopener">{talk_ico}<span>톡톡 문의 바로가기</span></a>
  </div>
</section>"""


def footer(prefix):
    return f"""{channel_strip("footer")}

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand-wrap">
        <a class="brand brand-logo-link footer-logo-link" href="{nav_href(prefix, '')}" aria-label="토마스농장 홈으로">
          <img class="footer-logo" src="{prefix}assets/logo-white.png" alt="토마스농장" width="440" height="195" loading="lazy">
        </a>
        <p class="footer-tag">경남 사천의 곤충·원예 교육·치유농장. 복지원예사·곤충산업전문가인 석영미·송광희 대표부부가 함께 운영하며, 곤충 한 마리와 흙 한 줌에서 시작하는 배움과 쉼을 나눕니다.</p>
        <a class="btn btn-gold btn-sm footer-store" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어 바로가기</a>
      </div>
      <nav class="footer-links" aria-label="바로가기">
        <a href="{nav_href(prefix, '')}">홈</a>
        <a href="{nav_href(prefix, 'about/')}">농장소개</a>
        <a href="{nav_href(prefix, 'programs/')}">체험·프로그램</a>
        <a href="{nav_href(prefix, 'store/')}">스토어·상품</a>
        <a href="{nav_href(prefix, 'contact/')}">오시는 길</a>
        <a href="{STORE}" target="_blank" rel="noopener">스마트스토어</a>
        <a href="{BLOG}" target="_blank" rel="noopener">블로그</a>
        <a href="{IG}" target="_blank" rel="noopener">인스타그램</a>
        <a href="{YT}" target="_blank" rel="noopener">유튜브</a>
        <a href="{LITTLY}" target="_blank" rel="noopener">리틀리</a>
      </nav>
    </div>
    <div class="biz">
      <div class="biz-line"><span>토마스농장</span><span class="sep">·</span><span>대표 석영미·송광희</span><span class="sep">·</span><span>{ADDR}</span><span class="sep">·</span><span>전화 <a href="{TEL_LINK}">{TEL}</a> · <a href="{TEL2_LINK}">{TEL2}</a></span><span class="sep">·</span><span>{HOURS} · 사전 예약제</span></div>
      <div class="biz-line"><span>이메일 <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="mailto:{EMAIL2}">{EMAIL2}</a></span></div>
    </div>
    <p class="copy">© 2026 토마스농장. All rights reserved.</p>
    <div class="copy-meta">
      <div>사업자등록번호 188-07-01588</div>
      <div>통신판매업신고 제2020-경남사천-0135호</div>
    </div>
  </div>
</footer>

<div class="mobile-cta" aria-label="빠른 예약">
  <a class="mc-call" href="{TEL_LINK}">{ico('phone')}전화</a>
  <a class="mc-store" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어 예약</a>
</div>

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


def breadcrumb(label, prefix="../"):
    return f"""    <ol class="breadcrumb">
      <li><a href="{nav_href(prefix, '')}">홈</a></li>
      <li aria-current="page">{label}</li>
    </ol>"""


def page_hero(img, alt, width, height, crumb, kicker, title, lead, pills, caption="", prefix="../"):
    """메뉴 히어로 — 제목·소개 글 바로 밑에 와이드 사진, 배지(pills)는 사진 아래."""
    pill_html = "\n        ".join(f'<span class="pill">{ico(i)}{t}</span>' for i, t in pills)
    cap_html = f"\n    <figcaption>{caption}</figcaption>" if caption else ""
    return f"""  <!-- 히어로 사진 교체: 아래 img의 src·width·height만 바꾸면 됩니다 (권장 16:9, 1800×1012) -->
  <section class="page-hero">
    <div class="wrap page-hero-in">
{breadcrumb(crumb, prefix)}
      <p class="eyebrow">{kicker}</p>
      <h1>{title}</h1>
      <p class="lead">{lead}</p>
    </div>
    <figure class="page-hero-band">
      <img src="{prefix}assets/{img}" width="{width}" height="{height}" alt="{alt}" fetchpriority="high" decoding="async">{cap_html}
    </figure>
    <div class="wrap page-hero-in page-hero-in--tail">
      <div class="page-hero-meta">
        {pill_html}
      </div>
    </div>
  </section>"""


def split_page_hero(img, alt, width, height, crumb, kicker, title, lead, pills, figcap, prefix="../"):
    """스토어 히어로 — 제목·소개 글 바로 밑에 사진(데스크톱은 오른쪽 단, 모바일은 글 밑), 배지는 사진 아래.

    데스크톱: 2단 그리드(왼쪽 글+배지 / 오른쪽 사진). 모바일: 글 → 사진 → 배지 순서.
    """
    pill_html = "\n        ".join(f'<span class="pill">{ico(i)}{t}</span>' for i, t in pills)
    return f"""  <!-- 히어로 사진 교체: 아래 img의 src만 바꾸면 됩니다. 제품 모음 가로 사진(1600×1000 내외)을 권장합니다 -->
  <section class="page-hero page-hero--split">
    <div class="wrap page-hero-split">
      <div class="page-hero-copy">
{breadcrumb(crumb, prefix)}
        <p class="eyebrow">{kicker}</p>
        <h1>{title}</h1>
        <p class="lead">{lead}</p>
      </div>
      <figure class="page-hero-figure">
        <img src="{prefix}assets/{img}" width="{width}" height="{height}" alt="{alt}" fetchpriority="high" decoding="async">
        <figcaption>{figcap}</figcaption>
      </figure>
      <div class="page-hero-meta">
        {pill_html}
      </div>
    </div>
  </section>"""


def breadcrumb_ld(label, path):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": SITE + path + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": SITE + path},
        ],
    }


ORG = {
    "@context": "https://schema.org",
    "@type": ["LocalBusiness", "EducationalOrganization", "TouristAttraction"],
    "@id": SITE + "/#organization",
    "name": "토마스농장",
    "alternateName": "Thomas Farm",
    "description": "경남 사천시 용현면에서 곤충·원예 교육과 치유 프로그램을 운영하는 교육·치유농장. 복지원예사·곤충산업전문가인 석영미·송광희 대표부부가 직접 운영합니다.",
    "url": SITE + "/",
    "telephone": ["+82-10-4234-5145", "+82-10-3465-5145"],
    "email": EMAIL,
    "contactPoint": [
        {
            "@type": "ContactPoint",
            "contactType": "customer service",
            "name": EMAIL_NAME,
            "email": EMAIL,
            "telephone": "+82-10-4234-5145",
        },
        {
            "@type": "ContactPoint",
            "contactType": "customer service",
            "name": EMAIL2_NAME,
            "email": EMAIL2,
            "telephone": "+82-10-3465-5145",
        },
    ],
    "image": [SITE + "/assets/og-image.jpg", SITE + "/assets/hero-farm.jpg"],
    "logo": SITE + "/assets/og-image.jpg",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "통양1길 221-67",
        "addressLocality": "사천시",
        "addressRegion": "경상남도",
        "addressCountry": "KR",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
    "hasMap": NAVER_MAP,
    "areaServed": [
        {"@type": "AdministrativeArea", "name": "경상남도 사천시"},
        {"@type": "AdministrativeArea", "name": "경상남도"},
    ],
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "09:00",
            "closes": "18:00",
        }
    ],
    "founder": [
        {
            "@type": "Person",
            "name": "석영미",
            "jobTitle": "대표",
            "description": OWNER_DESC,
        },
        {
            "@type": "Person",
            "name": "송광희",
            "jobTitle": "공동대표",
            "description": OWNER_DESC,
        },
    ],
    "award": [
        "2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회 최우수상 (굼벵이 분변토 활용 장미·허브 화분 만들기)",
        "2025년 경상남도 농촌자원사업 종합평가회 치유농업 활성화 유공 경상남도지사 표창",
        "교육부 진로체험 인증기관",
    ],
    "knowsAbout": ["곤충체험", "원예치유", "곤충치유", "생태전환교육", "생물다양성", "치유농업", "굼벵이"],
    "sameAs": [BLOG, IG, YT, FB, LITTLY, STORE, TALK],
}

WEBSITE = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": SITE + "/#website",
    "name": "토마스농장",
    "url": SITE + "/",
    "inLanguage": "ko-KR",
    "publisher": {"@id": SITE + "/#organization"},
}


def webpage(path, title, desc, image="assets/og-image.jpg"):
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": SITE + path + "#webpage",
        "url": SITE + path,
        "name": title,
        "description": desc,
        "inLanguage": "ko-KR",
        "isPartOf": {"@id": SITE + "/#website"},
        "about": {"@id": SITE + "/#organization"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/" + image},
    }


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
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in items
        ],
    }


FAQ_HOME = [
    (
        "경남 사천에서 곤충·원예 체험은 어디서 할 수 있나요?",
        "토마스농장은 경상남도 사천시 용현면 통양1길 221-67에 있습니다. 곤충체험, 사육상자·허브화분(반려화분) 만들기, 생태텃밭 체험, 들이좋아 치유힐링을 운영합니다. 복지원예사·곤충산업전문가인 석영미·송광희 대표부부가 직접 진행하며, 매일 09:00~18:00 사전 예약제로 운영합니다.",
    ),
    (
        "체험은 어떻게 예약하나요?",
        "네이버 스마트스토어(smartstore.naver.com/kthomas)에서 체험 상품을 예약하거나 전화 010-4234-5145·010-3465-5145, 네이버 톡톡으로 문의하시면 됩니다. 온라인(스마트스토어) 예약은 5명 이상 단체 기준이며, 개인·소규모(2~4명) 방문은 전화(010-4234-5145·010-3465-5145) 또는 네이버 톡톡으로 문의해 주세요. 날짜와 인원, 대상(학교·기관·가족 등)을 알려 주세요.",
    ),
    (
        "체험 가격은 얼마인가요?",
        "스마트스토어 판매가 기준으로 생태전환교육1·2(2시간)는 1인 20,000원, 생태전환교육3(성충 사육상자)과 들이좋아 치유힐링은 2시간 1인 40,000원입니다. 기관·단체 맞춤형 프로그램도 2시간 1인 40,000원 기준이며, 시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내).",
    ),
    (
        "유치원·학교 단체도 참여할 수 있나요?",
        "네. 생태전환교육 프로그램은 2시간 과정으로 5명 이상 단체 예약을 받습니다. 그동안 학교와 기관, 장애인·복지 단체와 함께 프로그램을 진행해 왔으며, 인원과 일정에 맞춰 내용을 협의해 드립니다.",
    ),
    (
        "굼벵이 제품은 어디서 살 수 있나요?",
        "네이버 스마트스토어 토마스농장(kthomas)에서 굼벵이환 선물세트 120,000원, 굼벵이환 1통 50,000원, 굼벵이 건조 100g 50,000원 등을 판매합니다. 가격과 재고는 스마트스토어 상품 페이지가 기준입니다.",
    ),
    (
        "발달장애인 등 기관 대상 프로그램도 있나요?",
        "네. 발달장애인 등 기관대상자를 위한 참여자 맞춤 다회기 치유농업 프로그램을 운영하고 있습니다. 운영기간과 프로그램 내용, 비용은 기관맞춤으로 기획 가능합니다. 방문 날짜와 인원, 대상만 알려 주시면 상담해 드립니다.",
    ),
]

FAQ_PROGRAMS = [
    (
        "체험 프로그램은 몇 시간인가요?",
        "스마트스토어에서 예약하는 체험 상품은 2시간 과정입니다. 들이좋아 치유힐링은 2시간 프로그램과 다회차 과정으로 운영하며, 생태틀밭·텃밭·정원 체험은 인원과 일정에 맞춰 협의합니다.",
    ),
    (
        "최소 예약 인원이 있나요?",
        "온라인(스마트스토어) 예약은 5명 이상 단체 기준이며, 개인·소규모(2~4명) 방문은 전화(010-4234-5145·010-3465-5145) 또는 네이버 톡톡으로 문의해 주세요.",
    ),
    (
        "아이도 참여할 수 있나요?",
        "네. 곤충 관찰과 만들기 체험은 유아부터 초등, 가족 단위까지 참여할 수 있습니다. 연령과 인원에 맞춰 진행 방식을 조정해 드리니 예약 시 알려 주세요.",
    ),
    (
        "체험 비용은 얼마인가요?",
        "생태전환교육1·2(2시간)는 1인 20,000원, 생태전환교육3(성충 사육상자)과 들이좋아 치유힐링은 2시간 1인 40,000원입니다. 기관·단체 맞춤형 프로그램도 2시간 1인 40,000원 기준이며, 시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내).",
    ),
    (
        "프로그램 내용이 바뀔 수 있나요?",
        "네. 곤충과 식물은 계절에 따라 달라지고, 프로그램 내용과 일정은 농장 사정과 대상에 맞춰 조정될 수 있습니다. 방문 전 전화 010-4234-5145·010-3465-5145로 확인해 주세요.",
    ),
    (
        "발달장애인 등 기관 대상 프로그램도 운영하나요?",
        "네. 발달장애인 등 기관대상자를 위한 참여자 맞춤 다회기 치유농업 프로그램을 운영하고 있습니다. 운영기간과 프로그램 내용, 비용은 기관맞춤으로 기획 가능합니다. 기관명과 인원, 희망 시기를 알려 주시면 상담해 드립니다.",
    ),
]

FAQ_STORE = [
    (
        "배송비는 얼마인가요?",
        "상품마다 다릅니다. 건강을 담은 단백쌀국수는 배송비 3,000원이 붙고, 굼벵이 건조 상품 설명에는 무료배송이 안내되어 있습니다. 결제 전 스마트스토어 상품 페이지의 배송비를 확인해 주세요.",
    ),
    (
        "품절 상품은 언제 다시 살 수 있나요?",
        "2026년 12월 3일 기준 고소애환·돌자매천년초·단백쌀국수·조영손박사 굼벵이환은 품절 상태입니다. 재입고 일정은 스마트스토어 상품 페이지에서 확인해 주세요.",
    ),
    (
        "굼벵이환 선물세트와 1통 상품은 무엇이 다른가요?",
        "굼벵이환은 2g×30포가 한 통이며, 선물세트는 같은 환 3통을 선물 포장으로 구성한 상품입니다. 선물세트는 150,000원에서 20% 할인된 120,000원, 1통은 50,000원입니다.",
    ),
    (
        "체험 예약 상품은 어떻게 사용하나요?",
        "스마트스토어에서 체험 상품을 결제한 뒤, 원하는 날짜와 인원, 프로그램을 전화나 네이버 톡톡으로 알려 주시면 일정을 확정합니다. 상품 안내에도 날짜와 프로그램은 전화로 한 번 더 문의해 달라고 안내하고 있습니다.",
    ),
    (
        "홈페이지 가격과 스마트스토어 가격이 다른가요?",
        "홈페이지에 표시한 가격은 2026년 12월 3일 스마트스토어에서 확인한 판매가입니다. 가격과 재고는 판매자가 수시로 조정할 수 있으므로, 결제는 스마트스토어 상품 페이지의 금액을 기준으로 진행해 주세요.",
    ),
]

FAQ_CONTACT = FAQ_HOME + [
    (
        "농장 주소와 찾아오는 길을 알려 주세요.",
        "주소는 경상남도 사천시 용현면 통양1길 221-67입니다. 네이버지도·카카오맵에서 ‘토마스농장’을 검색하거나 주소를 입력하시면 길 안내를 받을 수 있습니다.",
    ),
    (
        "방문 전에 무엇을 알려 주면 되나요?",
        "방문 희망 날짜와 시간, 인원, 대상(유아·초등·가족·학교·기관 등), 원하는 프로그램을 알려 주시면 일정과 진행 방식을 안내해 드립니다.",
    ),
    (
        "운영 시간은 어떻게 되나요?",
        "매일 09:00부터 18:00까지 운영합니다. 체험과 치유 프로그램은 사전 예약제로 진행되니 방문 전에 예약해 주세요.",
    ),
]

CTA = f"""<section class="section section--tight">
  <div class="wrap">
    <div class="cta-band">
      <div class="cta-copy">
        <p class="eyebrow">VISIT &amp; RESERVE</p>
        <h2>체험과 치유, 함께 계획해 보세요</h2>
        <p>날짜와 인원, 대상만 알려 주시면 토마스농장이 맞춤으로 안내해 드립니다. 학교·기관 단체 상담도 환영합니다.</p>
      </div>
      <div class="cta-side">
        <div class="cta-actions">
          <a class="btn btn-gold" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어에서 예약</a>
          <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
          <a class="btn btn-ghost" href="{TEL2_LINK}">{ico('phone')}{TEL2}</a>
        </div>
        <p class="cta-note">{HOURS} · 사전 예약제 · 5명 이상 단체 예약</p>
        <p class="cta-note cta-note--group">{GROUP_NOTE}</p>
      </div>
    </div>
  </div>
</section>
"""


INSTITUTION_TEXT = "발달장애인 등 기관대상자를 위한 참여자 맞춤 다회기 치유농업 프로그램을 운영하고 있습니다."
INSTITUTION_NOTE = "운영기간과 프로그램 내용, 비용은 기관맞춤으로 기획 가능합니다."

INSTITUTION_BAND = f"""<section class="section" id="institution">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">FOR ORGANIZATIONS</p>
      <h2>기관대상 다회기 치유농업 프로그램</h2>
      <p>{INSTITUTION_TEXT}</p>
    </div>
    <div class="note">
      {ico('info')}
      <span>{INSTITUTION_NOTE}</span>
    </div>
    <div class="btn-row" style="margin-top:26px;">
      <a class="btn btn-primary" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}기관 맞춤 상담 톡톡</a>
      <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
      <a class="btn btn-ghost" href="{TEL2_LINK}">{ico('phone')}{TEL2}</a>
    </div>
  </div>
</section>"""


def quickbar(rows):
    cells = "".join(
        f"""      <div class="quick-cell">
        <span class="quick-label">{ico(icon)}{label}</span>
        <p class="quick-value">{value}</p>
      </div>"""
        for icon, label, value in rows
    )
    return f"""  <section class="quickbar" aria-label="토마스농장 한눈에 보기">
    <div class="wrap quick-grid">
{cells}
    </div>
  </section>"""


def product_card(p, prefix="", compact=False):
    url = PRODUCT_BASE + p["id"]
    badges = []
    if p.get("sold"):
        badges.append('<span class="product-badge product-badge--sold">품절</span>')
    elif p.get("badge"):
        badges.append(f'<span class="product-badge">{p["badge"]}</span>')
    badge_html = "".join(badges)

    if p.get("rating"):
        rating_html = (
            f'<p class="product-rating"><span class="star">&#9733; {p["rating"]}</span>'
            f'<span>리뷰 {p["reviews"]} · 네이버 스마트스토어 기준</span></p>'
        )
    else:
        rating_html = '<p class="product-rating product-rating--none" aria-hidden="true">&nbsp;</p>'

    if p.get("was"):
        price_html = (
            f'<p class="price"><strong>{won(p["price"])}</strong><span>원</span>'
            f'<span class="was">{won(p["was"])}원</span>'
            f'<span class="disc">{p["disc"]}% 할인</span></p>'
        )
    else:
        price_html = f'<p class="price"><strong>{won(p["price"])}</strong><span>원</span></p>'

    cta = p["cta"]
    if cta.startswith("스마트스토어에서 "):
        cta_prefix = "스마트스토어에서 "
        cta_main = cta[len(cta_prefix):]
        cta_label = f'<span class="cta-prefix">{cta_prefix}</span>{cta_main}'
    else:
        cta_label = cta

    slug = DETAILS.get(p["id"], {}).get("slug") if not p.get("sold") else None
    if slug:
        detail = detail_href(prefix, slug)
        media_link = f'href="{detail}" aria-label="{p["name"]} — 상세 페이지 보기"'
        title_link = f'href="{detail}"'
        foot_actions = (
            f'<div class="product-actions">'
            f'<a class="product-detail" href="{detail}">상세보기 <span aria-hidden="true">&#8594;</span></a>'
            f'<a class="product-buy" href="{url}" target="_blank" rel="noopener">{cta_label} <span aria-hidden="true">&#8599;</span></a>'
            f'</div>'
        )
    else:
        media_link = f'href="{url}" target="_blank" rel="noopener" aria-label="{p["name"]} — 스마트스토어에서 보기"'
        title_link = f'href="{url}" target="_blank" rel="noopener"'
        foot_actions = f'<a class="product-buy" href="{url}" target="_blank" rel="noopener">{cta_label} <span aria-hidden="true">&#8599;</span></a>'

    return f"""        <article class="product-card{' is-sold' if p.get('sold') else ''}{' has-detail' if slug else ''}">
          <a class="product-media" {media_link}>
            <img src="{prefix}assets/{p['img']}" width="640" height="640" alt="{p['name']} — {p['spec']}" loading="lazy" decoding="async">
          </a>
          <div class="product-body">
            <div class="product-tagrow">{badge_html}<p class="product-cat"><span class="cat-long">{p['spec']}</span><span class="cat-short">{p.get('mcat') or p['spec']}</span></p></div>
            <h3 class="product-title"><a {title_link}>{p['name']}</a></h3>
            <p class="product-desc">{p['desc']}</p>
            {rating_html}
            <div class="product-foot">
              {price_html}
              <p class="product-meta"><span class="meta-long">{p['meta']}</span><span class="meta-short">{p.get('mmeta') or p['meta']}</span></p>
              {foot_actions}
            </div>
          </div>
        </article>"""


def product_grid(items, prefix=""):
    return '<div class="product-grid">\n' + "\n".join(product_card(p, prefix) for p in items) + "\n      </div>"


def program_card(p, prefix=""):
    award = '<span class="pc-award">' + ico("award") + "농촌진흥청 최우수상</span>" if p.get("award") else ""
    if p.get("product"):
        link = PRODUCT_BASE + p["product"]
        cta = p["cta"] + " " + "↗"
        link_attr = ' target="_blank" rel="noopener"'
    else:
        link = TEL_LINK
        cta = p["cta"]
        link_attr = ""
    return f"""        <article class="pcard" id="{p['id']}">
          <a class="pcard-media" href="{prefix}programs/#{p['id']}" aria-label="{p['title']} 자세히 보기">
            <img src="{prefix}assets/{p['img']}" width="640" height="480" alt="{p['alt']}" loading="lazy" decoding="async">
          </a>
          <div class="pcard-body">
            <span class="pcard-cat">{p['cat']}</span>
            <h3><a href="{prefix}programs/#{p['id']}">{p['title']}</a></h3>
            <p>{p['answer']}</p>
            <p class="pcard-meta">{ico('clock')}{p['time']} · {p['target']}</p>
            <p class="pcard-price"><strong>{p['price']}</strong></p>
            {award}
            <div class="pcard-foot">
              <span class="pcard-num">{p['num']}</span>
              <a class="pcard-link" href="{link}"{link_attr}>{cta}</a>
            </div>
          </div>
        </article>"""


# ================================================================ HOME
def build_home():
    title = "사천 곤충·원예 체험농장 토마스농장 | 체험 예약·굼벵이 제품"
    desc = "경남 사천시 용현면 토마스농장. 복지원예사·곤충산업전문가인 석영미·송광희 대표부부가 운영하는 곤충·원예 교육·치유농장입니다. 곤충체험·사육상자·허브화분(반려화분)·생태텃밭·들이좋아 치유힐링을 2시간 프로그램으로 운영하며, 네이버 스마트스토어에서 예약과 굼벵이 제품 구매가 가능합니다."
    path = "/"

    programs = "\n".join(program_card(p) for p in PROGRAMS)
    featured = product_grid([next(x for x in PRODUCTS if x["id"] == i) for i in HOME_PRODUCT_IDS])

    price_rows = "".join(
        f"""            <tr>
              <th scope="row"><a href="programs/#{p['id']}">{p['title']}</a></th>
              <td>{p['time']}</td>
              <td>{p['price']}</td>
            </tr>"""
        for p in PROGRAMS
    )

    body = f"""<main id="main">
  <section class="hero">
    <div class="wrap hero-in">
      <div class="hero-copy">
        <p class="hero-kicker">경남 사천 · 곤충·원예 교육·치유농장</p>
        <h1>흙과 곤충, 사람을 잇는 농장</h1>
        <p class="hero-lead">남해바다가 시작되는 사천만과 우주항공청이 있는 사천 용현의 작은농장에서 곤충을 가르치고, 흙을 만지고, 마음을 쉬게 합니다. 곤충산업전문가인 석영미·송광희 대표부부가 직접 운영하는 교육·치유농장 토마스농장입니다.</p>
      </div>
      <div class="hero-stamp"><span>2023</span><strong>농촌진흥청</strong>최우수상</div>
    </div>
    <figure class="hero-band">
      <img src="assets/hero-thomas-farm-sign.jpg" width="1672" height="941" alt="나무 울타리에 걸린 '토마스농장 THOMAS FARM' 목제 현판 — 너머로 금빛 들판과 산이 펼쳐집니다" fetchpriority="high" decoding="async">
      <figcaption>경남 사천시 용현면 통양1길 — 들판을 마주한 토마스농장 현판</figcaption>
    </figure>
    <div class="wrap hero-in hero-in--tail">
      <div class="hero-actions">
        <a class="btn btn-primary" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어에서 체험 예약</a>
        <a class="btn btn-ghost" href="programs/">{ico('bug')}프로그램 5가지 보기</a>
      </div>
      <ul class="hero-facts">
        <li>{ico('pin')}경남 사천시 용현면 통양1길 221-67</li>
        <li>{ico('clock')}{HOURS} · 사전 예약제</li>
        <li>{ico('phone')}<a href="{TEL_LINK}">{TEL}</a> · <a href="{TEL2_LINK}">{TEL2}</a></li>
      </ul>
    </div>
  </section>

{channel_strip("top")}

{quickbar([
    ("pin", "위치", "경남 사천시 용현면 통양1길 221-67"),
    ("calendar", "예약", "네이버 스마트스토어 · 010-4234-5145 · 010-3465-5145"),
    ("clock", "운영", "매일 09:00~18:00 · 사전 예약제"),
    ("bug", "프로그램", "곤충·원예·생태전환교육·치유힐링 5가지"),
])}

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
        <span>2025년 12월 사천시 보도자료 기준 · 학교·기관·장애인 단체가 함께하는 농장</span>
      </div>
      <div class="trust-item">
        <strong>복지원예사 · 곤충산업전문가</strong>
        <span>석영미·송광희 대표부부가 직접 운영합니다</span>
      </div>
    </div>
    <div class="wrap">
      <p class="table-note">출처: 2023 농촌진흥청 최우수상 — {ext_link(SRC_FNNEWS, "파이낸셜뉴스 2023-11-20 보도")} · 2025 경상남도지사 표창·연간 1,100명 이상 방문 — {ext_link(SRC_NEWSRO, "뉴스로 2025-12-08 보도(사천시 보도자료)")} · 농장 소개 — {ext_link(SRC_SACHEON, "사천시 공식 농촌교육농장 안내")}</p>
    </div>
  </section>

  <section class="section" id="programs">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">PROGRAMS</p>
        <h2>사천에서 만나는 다섯 가지 체험</h2>
        <p>곤충 관찰부터 사육상자·허브화분(반려화분) 만들기, 생태텃밭 산책, 들이좋아 치유힐링까지. 모든 체험은 사전 예약제로 진행합니다.</p>
      </div>
      <div class="pcard-grid">
{programs}
      </div>
      <div class="btn-row">
        <a class="btn btn-ghost" href="programs/">체험 프로그램 자세히 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>

  <section class="section section--cream" id="price">
    <div class="wrap price-layout">
      <div>
        <div class="section-head">
          <p class="eyebrow">PRICE &amp; BOOKING</p>
          <h2>체험 가격과 예약 방법</h2>
          <p>스마트스토어에 등록된 체험 상품 기준입니다. 2시간 과정이며, 5명 이상 단체 예약을 받습니다. 개인·소규모(2~4명) 방문은 전화나 네이버 톡톡으로 문의해 주세요.</p>
        </div>
        <div class="table-wrap">
          <table class="spec">
            <caption class="sr-only">토마스농장 체험 프로그램별 소요 시간과 스마트스토어 판매가</caption>
            <thead>
              <tr><th scope="col">프로그램</th><th scope="col">소요</th><th scope="col">판매가</th></tr>
            </thead>
            <tbody>
{price_rows}
            </tbody>
          </table>
        </div>
        <p class="table-note">가격은 2026년 12월 3일 네이버 스마트스토어 확인값입니다. {HEALING_PRICE_NOTE}</p>
        <p class="table-note">{GROUP_NOTE}</p>
      </div>
      <aside class="reserve-card">
        <span class="reserve-icon" aria-hidden="true">{ico('store')}</span>
        <h3>스마트스토어에서<br>바로 예약하세요</h3>
        <p>날짜와 인원, 원하는 프로그램을 스마트스토어 결제 후 전화로 알려 주시면 일정을 확정해 드립니다.</p>
        <a class="btn btn-gold btn-block" href="{HEALING}" target="_blank" rel="noopener">치유힐링 2시간 예약</a>
        <a class="btn btn-ghost btn-block" href="{STORE}" target="_blank" rel="noopener">체험 상품 4종 보기</a>
        <p class="reserve-note">{ico('phone')}<a href="{TEL_LINK}">{TEL}</a> · 네이버 톡톡</p>
      </aside>
    </div>
  </section>

  <section class="section" id="store">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">SMARTSTORE</p>
        <h2>스마트스토어 인기 상품</h2>
        <p>체험 예약 상품과 굼벵이 제품을 네이버 스마트스토어에서 바로 구매할 수 있습니다. 가격·재고는 스마트스토어 기준입니다.</p>
      </div>
      {featured}
      <div class="btn-row">
        <a class="btn btn-primary" href="store/">상품 11종 전체 보기 {ico('arrow')}</a>
        <a class="btn btn-ghost" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어 바로가기</a>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap split">
      <div>
        <p class="eyebrow">WHY THOMAS FARM</p>
        <h2>굼벵이가 흙이 되고,<br>흙이 화분이 되는 농장</h2>
        <p>토마스농장은 식용곤충 굼벵이를 기르고, 그 분변토로 장미·허브 화분을 만듭니다. 곤충의 부산물이 식물의 흙으로 다시 살아나는 과정을 아이들이 직접 손으로 경험합니다.</p>
        <p>이 프로그램은 2023년 농촌진흥청 ‘농촌교육농장 교육프로그램 중앙경진대회’에서 최우수상을 받았습니다. 2025년에는 치유농업 활성화 유공으로 경상남도지사 표창을 받았습니다.</p>
        <p>복지원예사이자 곤충산업전문가인 석영미·송광희 대표부부가 농장을 가꾸고 프로그램을 기획하며, 학교·기관·장애인 단체와 함께해 왔습니다.</p>
        <div class="btn-row">
          <a class="btn btn-ghost" href="about/">농장과 대표 이야기 {ico('arrow')}</a>
        </div>
      </div>
      <figure class="split-figure">
        <img src="assets/greenhouse.jpg" width="1400" height="1050" alt="토마스농장 온실 안의 허브 화분과 곤충·교육치유농장 표지판" loading="lazy" decoding="async">
        <figcaption>허브 화분과 곤충을 만나는 온실 체험 공간</figcaption>
      </figure>
    </div>
  </section>

  <section class="section section--cream" id="team">
    <div class="wrap split">
      <div>
        <p class="eyebrow">OUR PEOPLE</p>
        <h2>토마스농장 대표부부,<br>석영미 · 송광희</h2>
        <p>복지원예사·곤충산업전문가인 두 사람이 농장을 가꾸고, 프로그램을 기획하고, 현장에서 직접 진행합니다. 학교·기관·장애인 단체와 함께해 온 경험을 바탕으로 대상에 맞춰 활동을 고릅니다.</p>
        <div class="btn-row">
          <a class="btn btn-ghost" href="about/">농장소개 자세히 보기 {ico('arrow')}</a>
        </div>
      </div>
      <div>
        <ul class="credential-list team-creds">
          <li>복지원예사, 평생교육사, 중등정교사</li>
          <li>곤충산업전문가, 굼벵이사육사</li>
          <li>한국산업곤충사업단 영농조합법인 운영이사</li>
          <li>경상국립대학교 산학협력단 친환경농산물 품질인증센터 공정성위원</li>
        </ul>
      </div>
    </div>
  </section>

{INSTITUTION_BAND}

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">PHOTO</p>
        <h2>사천 용현, 토마스농장의 풍경</h2>
        <p>논과 밭 사이 초록 지붕 아래에서 곤충을 만나고, 흙을 만지고, 마음을 쉬어 갑니다.</p>
      </div>
      <div class="photo-grid">
        <figure class="photo-card">
          <img src="assets/fields.jpg" width="1500" height="1125" alt="논과 밭 사이로 난 길을 따라 이어지는 토마스농장의 생태농장" loading="lazy" decoding="async">
          <figcaption><strong>생태농장</strong><span>계절마다 색이 바뀌는 들판 한가운데 자리합니다.</span></figcaption>
        </figure>
        <figure class="photo-card">
          <img src="assets/farmhouse.jpg" width="1400" height="1050" alt="토마스농장의 교육·상담 공간인 흰색 농장 건물" loading="lazy" decoding="async">
          <figcaption><strong>교육·상담 공간</strong><span>프로그램을 준비하고 이야기를 나누는 자리</span></figcaption>
        </figure>
        <figure class="photo-card">
          <img src="assets/aerial-wide.jpg" width="1800" height="1012" alt="드론으로 본 토마스농장 전경과 주변 논" loading="lazy" decoding="async">
          <figcaption><strong>농장 전경</strong><span>비닐하우스와 텃밭이 이어진 토마스농장</span></figcaption>
        </figure>
      </div>
      <figure class="photo-band" style="margin-top:32px;">
        <img src="assets/farm-aerial-wide.jpg" width="1800" height="1012" alt="드론으로 내려다본 토마스농장 — 초록 지붕 하우스와 검은 비닐하우스, 텃밭이 논 한가운데에 모여 있습니다" loading="lazy" decoding="async">
        <figcaption>논 한가운데 모인 하우스와 텃밭 — 사천 용현 토마스농장의 하루가 시작되는 자리</figcaption>
      </figure>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FAQ</p>
        <h2>자주 묻는 질문</h2>
        <p>예약과 프로그램에 대해 가장 많이 받는 질문입니다.</p>
      </div>
{faq_html(FAQ_HOME)}
      <div class="btn-row">
        <a class="btn btn-ghost" href="contact/">오시는 길·문의 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    ld = [ORG, WEBSITE, webpage("/", title, desc, "assets/hero-farm.jpg"), faq_ld(FAQ_HOME)]
    return title, desc, path, ld, head(title, desc, path, ld, "assets/og-image.jpg", 0), header("", "home"), body


# ================================================================ ABOUT
def build_about():
    title = "토마스농장 소개 | 석영미·송광희 대표부부 · 2023 농촌진흥청 최우수상"
    desc = "경남 사천 토마스농장은 복지원예사·곤충산업전문가인 석영미·송광희 대표부부가 운영하는 교육·치유농장입니다. 2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회 최우수상, 2025년 경상남도지사 표창. 곤충과 원예로 사람을 돌보는 농장의 이야기입니다."
    path = "/about/"

    creds = CREDS
    cred_html = "\n".join(f"          <li>{c}</li>" for c in creds)

    body = f"""<main id="main">
{page_hero("about-hero-couple.jpg", "나무 벽에 곤충 그림이 붙은 농장 마당, '곤충탐험대·토마스농장' 기차 앞에 선 석영미·송광희 대표부부", 1800, 1200, "농장소개", "ABOUT THOMAS FARM", "흙과 곤충, 사람을 잇는 농장", "사천 용현의 작은 농장에서 곤충을 가르치고, 흙을 만지고, 마음을 쉬게 합니다. 복지원예사이자 곤충산업전문가인 석영미·송광희 대표부부가 직접 운영하는 교육·치유농장 토마스농장입니다.", [("award", "2023 농촌진흥청 최우수상"), ("medal", "2025 경상남도지사 표창"), ("users", "연간 1,100명 이상 방문")], caption="곤충탐험대 기차 앞에서 — 석영미·송광희 대표부부가 손님을 맞이합니다")}
{quickbar([
    ("sprout", "대표", "석영미·송광희 대표부부 · 복지원예사·곤충산업전문가"),
    ("bug", "하는 일", "곤충·원예 교육, 생태전환교육, 치유농업"),
    ("award", "수상", "2023 농촌진흥청 최우수상 · 2025 경상남도지사 표창"),
    ("pin", "위치", "경남 사천시 용현면 통양1길 221-67"),
])}

  <section class="section">
    <div class="wrap profile-grid">
      <aside class="profile-card">
        <div class="profile-avatar" aria-hidden="true">석</div>
        <h2>석영미 · 송광희</h2>
        <p class="role">토마스농장 대표부부</p>
        <p class="role">복지원예사 · 곤충산업전문가</p>
        <ul class="credential-list">
{cred_html}
        </ul>
        <div class="divider"></div>
        <a class="btn btn-primary btn-block btn-sm" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}대표에게 톡톡 문의</a>
      </aside>

      <div class="prose">
        <p class="eyebrow">OUR STORY</p>
        <h2>곤충과 원예로 사람을 돌보는 일</h2>
        <p>토마스농장은 경상남도 사천시 용현면에서 곤충·원예 교육과 치유 프로그램을 운영하는 교육·치유농장입니다. 복지원예사이자 곤충산업전문가인 석영미·송광희 대표부부가 농장을 가꾸고, 프로그램을 기획하고, 현장에서 직접 사람들을 만납니다.</p>
        <p>곤충은 아이들에게 가장 가까운 자연입니다. 살아 있는 곤충을 눈으로 보고 손으로 만지고, 직접 사육상자와 화분을 만드는 과정에서 자연을 이해하는 힘과 생명을 돌보는 마음이 자랍니다. 어른들에게는 들과 논, 정원을 걸으며 잠시 멈추어 쉬어 가는 시간이 됩니다.</p>
        <p>지속가능한 지구 삶을 위한 기후생태·생물다양성·생태전환 교육을 체험 속에 담습니다. 놀이처럼 시작한 체험이 오래 남는 배움이 되도록 대상과 계절에 맞추어 프로그램을 운영합니다.</p>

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
            <p class="table-note">보도: {ext_link(SRC_FNNEWS, "파이낸셜뉴스 2023년 11월 20일")}</p>
          </li>
          <li>
            <span class="year">2025</span>
            <h3>경상남도 농촌자원사업 종합평가회 — 경상남도지사 표창</h3>
            <p>치유농업 활성화 유공으로 경상남도지사 표창을 수상했습니다. 곤충 테마 농장 운영과 다양한 체험 프로그램, 장애인 단체·학교와의 협업이 공로로 인정받았습니다.</p>
            <p class="table-note">보도: {ext_link(SRC_NEWSRO, "뉴스로 2025년 12월 8일 보도(사천시 보도자료)")}</p>
          </li>
          <li>
            <span class="year">TODAY</span>
            <h3>연간 1,100명 이상이 찾아오는 교육·치유농장</h3>
            <p>매일 09:00~18:00 사전 예약제로 운영하며, 곤충체험·원예체험·치유 프로그램을 이어 가고 있습니다.</p>
            <p class="table-note">연간 1,100명 이상 방문은 {ext_link(SRC_NEWSRO, "2025년 12월 사천시 보도자료")} 기준입니다.</p>
          </li>
        </ol>
        <div class="grid" style="gap:20px;">
          <div class="award-card">
            <span class="medal" aria-hidden="true">{ico('award')}</span>
            <div>
              <span class="award-year">2023 · 농촌진흥청</span>
              <h3>농촌교육농장 교육프로그램 중앙경진대회 최우수상</h3>
              <p>굼벵이 분변토를 활용한 장미·허브 화분 만들기</p>
              <p class="table-note">보도: {ext_link(SRC_FNNEWS, "파이낸셜뉴스")}</p>
            </div>
          </div>
          <div class="award-card">
            <span class="medal" aria-hidden="true">{ico('medal')}</span>
            <div>
              <span class="award-year">2025 · 경상남도</span>
              <h3>농촌자원사업 종합평가회 경상남도지사 표창</h3>
              <p>치유농업 활성화 유공 · 연간 1,100명 이상 방문 (2025년 12월 사천시 보도자료 기준)</p>
              <p class="table-note">보도: {ext_link(SRC_NEWSRO, "뉴스로")}</p>
            </div>
          </div>
          <div class="note">
            {ico('info')}
            <span>토마스농장은 <strong>교육부 진로체험 인증기관</strong>으로 지정되어 있으며, 2025년 『디지털농업』 4월호 표지(치유농업 속으로)와 OBS 〈나는 대표입니다〉에도 소개되었습니다. {ext_link(SRC_SACHEON, "사천시 공식 농촌교육농장 안내")} 및 {ext_link(BLOG, "공식 네이버 블로그")}에서도 활동 소식을 확인할 수 있습니다.</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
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
      <div class="btn-row">
        <a class="btn btn-primary" href="../programs/">체험·치유 프로그램 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>
</main>

{CTA}"""

    ld = [
        ORG,
        webpage(path, title, desc, "assets/og-image.jpg"),
        {
            "@context": "https://schema.org",
            "@type": "Person",
            "@id": SITE + "/about/#seokyeongmi",
            "name": "석영미",
            "jobTitle": "토마스농장 대표",
            "description": OWNER_DESC,
            "worksFor": {"@id": SITE + "/#organization"},
            "knowsAbout": ["복지원예", "평생교육", "곤충산업", "굼벵이 사육", "치유농업", "생태전환교육"],
        },
        {
            "@context": "https://schema.org",
            "@type": "Person",
            "@id": SITE + "/about/#songgwanghui",
            "name": "송광희",
            "jobTitle": "토마스농장 공동대표",
            "description": OWNER_DESC,
            "worksFor": {"@id": SITE + "/#organization"},
            "knowsAbout": ["복지원예", "평생교육", "곤충산업", "굼벵이 사육", "치유농업", "생태전환교육"],
        },
        breadcrumb_ld("농장소개", path),
    ]
    return title, desc, path, ld, head(title, desc, path, ld, "assets/og-image.jpg", 1), header("../", "about"), body


# ================================================================ PROGRAMS
def build_programs():
    title = "사천 곤충·원예 체험 5가지 | 토마스농장 — 2시간·가격·예약"
    desc = "토마스농장 체험 프로그램 5가지와 스마트스토어 판매가를 한눈에. 오감 곤충체험, 유충·성충 사육상자 만들기(20,000원·40,000원), 굼벵이 분변토 반려화분(20,000원), 생태틀밭·텃밭·정원, 들이좋아 치유힐링(40,000원). 5명 이상 단체 예약, 사전 예약제."
    path = "/programs/"

    rows = "".join(
        f"""            <tr>
              <th scope="row"><a href="#{p['id']}">{p['title'].replace('장수풍뎅이·넓적사슴벌레 ', '')}</a></th>
              <td>{p['time']}</td>
              <td>{p['target']}</td>
              <td>{p['price']}</td>
              <td>{('<a href="' + PRODUCT_BASE + p['product'] + '" target="_blank" rel="noopener">상품 보기</a>') if p['product'] else '<a href="' + TEL_LINK + '">전화 문의</a>'}</td>
            </tr>"""
        for p in PROGRAMS
    )

    blocks = []
    for i, p in enumerate(PROGRAMS):
        points = "".join(f"<li>{ico('check')}{x}</li>" for x in p["points"])
        award = (
            f'<p class="prog-award">{ico("award")}2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회 최우수상</p>'
            if p.get("award")
            else ""
        )
        if p.get("product"):
            cta = f'<a class="btn btn-primary btn-sm" href="{PRODUCT_BASE + p["product"]}" target="_blank" rel="noopener">{ico("store")}{p["cta"]}</a>'
        else:
            cta = f'<a class="btn btn-primary btn-sm" href="{TEL_LINK}">{ico("phone")}전화로 문의하기</a>'
        blocks.append(
            f"""      <article class="prog{' prog--alt' if i % 2 else ''}" id="{p['id']}">
        <figure class="prog-media">
          <img src="../assets/{p['img']}" width="640" height="480" alt="{p['alt']}" loading="lazy" decoding="async">
        </figure>
        <div class="prog-body">
          <p class="prog-kicker"><span>{p['num']}</span>{p['cat']}</p>
          <h2>{p['title']}</h2>
          <p class="prog-answer">{p['answer']}</p>
          <ul class="checklist">
{points}
          </ul>
{award}
          <dl class="prog-meta">
            <div><dt>소요 시간</dt><dd>{p['time']}</dd></div>
            <div><dt>대상</dt><dd>{p['target']}</dd></div>
            <div><dt>스마트스토어</dt><dd>{p['price']}</dd></div>
          </dl>
          <div class="btn-row">{cta}<a class="btn btn-ghost btn-sm" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}톡톡 문의</a></div>
        </div>
      </article>"""
        )
    prog_html = "\n".join(blocks)

    body = f"""<main id="main">
{page_hero("hero-programs.jpg", "하늘과 텃밭이 넓게 펼쳐진 토마스농장 전경 — 비닐하우스와 교육 건물, 채소밭", 1800, 1012, "체험·프로그램", "PROGRAMS", "사천 곤충·원예 체험 프로그램 5가지", "곤충을 만나고 흙을 만지고, 들과 논에서 마음을 쉬게 하는 다섯 가지 프로그램입니다. 유아부터 어르신까지, 학교·기관·장애인 단체까지 대상에 맞추어 2시간 과정으로 진행합니다.", [("calendar", "사전 예약제"), ("clock", "2시간 과정 · 5명 이상 단체"), ("store", "스마트스토어 20,000~40,000원")], caption="하늘과 텃밭이 넓게 펼쳐진 체험 공간 — 그 사이에서 프로그램이 열립니다")}

{quickbar([
    ("clock", "소요 시간", "2시간 과정 (생태틀밭은 협의)"),
    ("users", "예약 인원", "5명 이상 단체 · 개인·2~4명은 전화·톡톡 문의"),
    ("won", "판매가", "1인 20,000원 · 40,000원"),
    ("store", "예약", "네이버 스마트스토어 kthomas"),
])}


  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">AT A GLANCE</p>
        <h2>체험 프로그램 한눈에 보기</h2>
        <p>프로그램별 소요 시간과 대상, 스마트스토어 판매가를 표로 정리했습니다.</p>
      </div>
      <div class="table-wrap">
        <table class="spec">
          <caption class="sr-only">토마스농장 체험 프로그램 5가지의 소요 시간, 대상, 판매가, 예약 링크</caption>
          <thead>
            <tr><th scope="col">프로그램</th><th scope="col">소요</th><th scope="col">대상</th><th scope="col">판매가</th><th scope="col">예약</th></tr>
          </thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
      <p class="table-note">가격은 2026년 12월 3일 네이버 스마트스토어 확인값입니다. {HEALING_PRICE_NOTE}</p>
      <p class="table-note">{GROUP_NOTE}</p>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">5 PROGRAMS</p>
        <h2>프로그램 자세히 보기</h2>
        <p>원하시는 프로그램을 예약할 때 말씀해 주시면, 인원과 연령에 맞춰 진행 방식을 조정해 드립니다.</p>
      </div>
{prog_html}
      <div class="note" style="margin-top:32px;">
        {ico('info')}
        <span>프로그램의 세부 내용과 일정은 농장 사정과 계절에 따라 조정될 수 있습니다. 방문 전 전화 010-4234-5145·010-3465-5145로 확인하시거나 네이버 톡톡으로 문의해 주세요. 기관·단체의 다회기 프로그램은 <a href="#institution">기관대상 다회기 치유농업 안내</a>에서 대상·회차·활동·상담 절차를 확인하실 수 있습니다.</span>
      </div>
    </div>
  </section>

  <section class="section section--sage">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">HOW TO RESERVE</p>
        <h2>예약은 이렇게 진행됩니다</h2>
        <p>날짜와 인원, 대상만 알려 주시면 나머지는 농장이 맞춰 드립니다.</p>
      </div>
      <ol class="steps">
        <li>
          <h3>스마트스토어에서 결제</h3>
          <p>원하는 체험 상품을 네이버 스마트스토어에서 결제합니다. 결제가 어려우면 전화로 문의하셔도 됩니다.</p>
        </li>
        <li>
          <h3>날짜·인원 협의</h3>
          <p>전화나 네이버 톡톡으로 방문 날짜와 인원, 대상을 알려 주시면 프로그램과 일정을 함께 정합니다.</p>
        </li>
        <li>
          <h3>방문·체험</h3>
          <p>예약이 확정되면 정해진 시간에 방문해 체험을 진행합니다. 흙과 물을 만지니 편한 복장과 신발을 준비해 주세요.</p>
        </li>
      </ol>
      <div class="btn-row" style="margin-top:34px;">
        <a class="btn btn-gold" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어 체험 상품</a>
        <a class="btn btn-ghost" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}네이버 톡톡 문의</a>
        <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
        <a class="btn btn-ghost" href="{TEL2_LINK}">{ico('phone')}{TEL2}</a>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FOR EVERYONE</p>
        <h2>대상별로 맞춰 드립니다</h2>
        <p>같은 체험도 대상에 따라 이야기와 활동을 달리합니다.</p>
      </div>
      <div class="audience-grid">
        <div class="audience">
          <span class="ico">{ico('school')}</span>
          <h3>학교·유치원</h3>
          <p>현장학습·생태교육 연계, 학급 단위 생태전환교육</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('users')}</span>
          <h3>기관·복지 단체</h3>
          <p>단체 인원에 맞춘 체험과 치유 프로그램</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('family')}</span>
          <h3>가족·개인</h3>
          <p>아이와 함께하는 곤충·원예 체험</p>
        </div>
        <div class="audience">
          <span class="ico">{ico('heart')}</span>
          <h3>장애인·성인·어르신 단체</h3>
          <p>들이좋아 치유힐링 2시간·다회차</p>
        </div>
      </div>
      <div class="note" style="margin-top:26px;">
        {ico('info')}
        <span>{INSTITUTION_TEXT} {INSTITUTION_NOTE} 기관명과 인원, 희망 시기를 알려 주시면 상담해 드립니다.</span>
      </div>
      <div class="btn-row" style="margin-top:22px;">
        <a class="btn btn-primary" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}기관 맞춤 상담 톡톡</a>
        <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
        <a class="btn btn-ghost" href="{TEL2_LINK}">{ico('phone')}{TEL2}</a>
      </div>
    </div>
  </section>

  <section class="section" id="institution">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FOR ORGANIZATIONS</p>
        <h2>기관대상 다회기 치유농업 프로그램</h2>
        <p>발달장애인·복지·요양·어르신·학교 기관이 참여자를 대상으로 1회부터 연간 다회기까지 운영하는 맞춤형 치유농업 프로그램입니다. 기관 담당자가 대상·회차·활동·상담 절차를 한눈에 보고 판단하실 수 있도록 정리했습니다.</p>
      </div>
      <div class="table-wrap">
        <table class="spec">
          <caption class="sr-only">기관대상 다회기 치유농업 프로그램의 대상, 회차, 활동 예시, 비용, 상담 절차</caption>
          <thead>
            <tr><th scope="col">구분</th><th scope="col">내용</th></tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">대상</th>
              <td>발달장애인·복지·요양·어르신·학교 기관 단체 — 참여자의 상태와 목적에 맞춰 활동과 난이도를 조정합니다.</td>
            </tr>
            <tr>
              <th scope="row">회차</th>
              <td>1회 체험부터 연간 다회기까지 · 회차와 간격(주 1회·월 1회 등)은 기관 일정에 맞춰 협의합니다.</td>
            </tr>
            <tr>
              <th scope="row">활동 예시</th>
              <td>들멍·논멍·어싱(맨발 걷기) · 싱잉볼테라피 · 원예치유(허브 화분·꽃다발) · 곤충치유 — 계절과 대상에 맞춰 고릅니다.</td>
            </tr>
            <tr>
              <th scope="row">비용</th>
              <td>들이좋아 치유힐링·기관 맞춤형 모두 2시간 1인 40,000원 기준 · 시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내).</td>
            </tr>
            <tr>
              <th scope="row">상담 절차</th>
              <td>① 전화·네이버 톡톡 문의 → ② 대상·목적 상담 → ③ 회차·일정·비용 확정</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p class="table-note">{GROUP_NOTE}</p>
      <div class="btn-row" style="margin-top:22px;">
        <a class="btn btn-primary" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}기관 맞춤 상담 톡톡</a>
        <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
        <a class="btn btn-ghost" href="{TEL2_LINK}">{ico('phone')}{TEL2}</a>
      </div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FAQ</p>
        <h2>프로그램 자주 묻는 질문</h2>
        <p>예약 전에 자주 확인하시는 내용을 모았습니다.</p>
      </div>
{faq_html(FAQ_PROGRAMS)}
    </div>
  </section>
</main>

{CTA}"""

    services = []
    for p in PROGRAMS:
        s = {
            "@type": "Service",
            "name": p["title"],
            "description": p["answer"],
            "serviceType": "농촌체험·치유 프로그램",
            "provider": {"@id": SITE + "/#organization"},
            "areaServed": {"@type": "AdministrativeArea", "name": "경상남도 사천시"},
            "url": SITE + "/programs/#" + p["id"],
        }
        if p.get("product"):
            s["offers"] = {
                "@type": "Offer",
                "price": next(x["price"] for x in PRODUCTS if x["id"] == p["product"]),
                "priceCurrency": "KRW",
                "availability": "https://schema.org/InStock",
                "url": PRODUCT_BASE + p["product"],
            }
        services.append(s)

    ld = [
        ORG,
        webpage(path, title, desc, "assets/store-eco1.jpg"),
        *services,
        faq_ld(FAQ_PROGRAMS),
        breadcrumb_ld("체험·프로그램", path),
    ]
    return title, desc, path, ld, head(title, desc, path, ld, "assets/og-image.jpg", 1), header("../", "programs"), body


# ================================================================ STORE
def build_store():
    title = "토마스농장 스마트스토어 | 굼벵이환·굼벵이 건조·체험 예약"
    desc = "토마스농장 네이버 스마트스토어 상품 11종 안내. 들이좋아 치유힐링 2시간 40,000원, 생태전환교육 20,000~40,000원, 굼벵이환 선물세트 120,000원(20% 할인), 굼벵이 건조 50,000원, 고소애환·천년초·단백쌀국수. 가격·평점·품절 여부는 스마트스토어 기준입니다."
    path = "/store/"

    program_items = [p for p in PRODUCTS if p["group"] == "program"]
    food_items = [p for p in PRODUCTS if p["group"] == "food"]
    farm_items = [p for p in PRODUCTS if p["group"] == "farm"]

    channels = [
        ("store", "네이버 스마트스토어", "체험 예약과 굼벵이 제품을 판매합니다", STORE, "smartstore.naver.com/kthomas"),
        ("chat", "네이버 톡톡", "예약·프로그램 문의를 가장 빠르게 주고받습니다", TALK, "talk.naver.com/WC0I7A"),
        ("blog", "네이버 블로그", "농장의 계절과 프로그램 소식을 사진으로 기록합니다", BLOG, "blog.naver.com/sukmaria"),
        ("instagram", "인스타그램", "현장의 순간과 일상을 짧은 영상과 사진으로 전합니다", IG, "@kthomas_anne"),
        ("youtube", "유튜브", "농장 소개와 체험 현장을 영상으로 볼 수 있습니다", YT, "@kthomas4000"),
        ("facebook", "페이스북", "토마스농장의 소식과 활동을 공유합니다", FB, "kthomasfarm"),
        ("link", "리틀리", "토마스농장의 여러 채널을 한 번에 연결합니다", LITTLY, "litt.ly/thomasfarm"),
    ]
    ch_html = "\n".join(
        f"""        <a class="channel" href="{url}" target="_blank" rel="noopener">
          <span class="ch-icon" aria-hidden="true">{ico(icon)}</span>
          <span class="ch-body"><strong>{name}</strong><span>{d}<br>{handle}</span></span>
          <span class="arrow" aria-hidden="true">{ico('arrow-up-right')}</span>
        </a>"""
        for icon, name, d, url, handle in channels
    )

    all_rows = "".join(
        f"""            <tr{' class="is-sold"' if p['sold'] else ''}>
              <th scope="row"><a href="{PRODUCT_BASE + p['id']}" target="_blank" rel="noopener">{p['name']}</a></th>
              <td>{p['spec']}</td>
              <td>{won(p['price'])}원{' <span class="cell-was">(' + won(p['was']) + '원)</span>' if p.get('was') else ''}</td>
              <td>{('★ ' + p['rating'] + ' · ' + p['reviews']) if p.get('rating') else '–'}</td>
              <td>{'품절' if p['sold'] else '판매중'}</td>
            </tr>"""
        for p in PRODUCTS
    )

    body = f"""<main id="main">
{split_page_hero("store-hero-hwan-beach.jpg", "바닷가 모래사장에 차려 놓은 깐깐한농부 꽃벵이환 — 180g 선물 상자와 2g×30포 세 통, 스틱 포장과 환 알갱이", 1242, 848, "스토어·상품", "STORE", "스마트스토어 — 체험 예약과 굼벵이 제품", "체험 프로그램은 네이버 스마트스토어에서 예약하고, 굼벵이환·굼벵이 건조·고소애환·천년초 같은 농장 먹거리는 바로 구매할 수 있습니다. 모든 상품의 가격과 재고는 스마트스토어 상품 페이지가 기준입니다.", [("store", "스마트스토어 kthomas"), ("calendar", "체험 예약 4종"), ("truck", "배송비 상품별 상이")], "깐깐한농부 꽃벵이환 180g 선물세트(2g×30포 3통) — 사천시농산물종합가공센터에서 만듭니다")}

{quickbar([
    ("calendar", "체험 예약", "4종 · 20,000원~40,000원"),
    ("store", "제품", "굼벵이환·굼벵이 건조·고소애환·천년초·단백쌀국수"),
    ("truck", "배송", "상품별 상이 (단백쌀국수 3,000원)"),
    ("info", "품절", "고소애환·천년초·단백쌀국수·조영손박사환"),
])}

  <section class="section section--tight-bottom">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">EXPERIENCE</p>
        <h2>체험 예약 상품 4종</h2>
        <p>2시간 과정이며 5명 이상 단체 예약을 받습니다. 결제 후 날짜와 프로그램을 전화로 알려 주세요. {GROUP_NOTE}</p>
      </div>
      {product_grid(program_items, "../")}
    </div>
  </section>

  <section class="section section--cream section--tight-top">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FOOD</p>
        <h2>굼벵이·식용곤충 제품</h2>
        <p>국산 꽃벵이환과 굼벵이 건조, 고소애환, 조영손박사 굼벵이환입니다. 선물세트와 1통 상품의 구성이 다릅니다.</p>
      </div>
      {product_grid(food_items, "../")}
      <div class="section-head" style="margin-top:56px;">
        <h2>농장에서 보내는 먹거리</h2>
        <p>돌자매천년초 생 줄기와 귀농생태마을 단백쌀국수입니다.</p>
      </div>
      {product_grid(farm_items, "../")}
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">ALL PRODUCTS</p>
        <h2>상품 11종 한눈에 보기</h2>
        <p>2026년 12월 3일 네이버 스마트스토어에서 확인한 가격과 상태입니다. 평점과 리뷰는 네이버 스마트스토어에 등록된 값입니다.</p>
      </div>
      <div class="table-wrap">
        <table class="spec spec--wide">
          <caption class="sr-only">토마스농장 스마트스토어 상품 11종의 구성, 가격, 평점, 판매 상태</caption>
          <thead>
            <tr><th scope="col">상품</th><th scope="col">구성</th><th scope="col">가격</th><th scope="col">평점·리뷰 (네이버 스마트스토어)</th><th scope="col">상태</th></tr>
          </thead>
          <tbody>
{all_rows}
          </tbody>
        </table>
      </div>
      <div class="note" style="margin-top:24px;">
        {ico('info')}
        <span>가격·재고·배송비는 판매자가 조정할 수 있습니다. 결제 전 스마트스토어 상품 페이지의 최종 금액을 확인해 주세요. 평점과 리뷰는 네이버 스마트스토어 기준입니다. 체험 상품의 세부 내용은 전화 010-4234-5145·010-3465-5145로 문의해 주세요.</span>
      </div>
      <div class="btn-row">
        <a class="btn btn-primary" href="{STORE}" target="_blank" rel="noopener">{ico('store')}스마트스토어 전체 상품 보기</a>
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
      <div class="section-head">
        <p class="eyebrow">FAQ</p>
        <h2>구매 전 확인해 주세요</h2>
        <p>배송비와 품절, 상품 구성에 대해 자주 받는 질문입니다.</p>
      </div>
{faq_html(FAQ_STORE)}
    </div>
  </section>
</main>

{CTA}"""

    product_ld = []
    for p in PRODUCTS:
        d = {
            "@type": "Product",
            "@id": SITE + "/store/#product-" + p["id"],
            "name": p["official"],
            "description": p["desc"],
            "image": SITE + "/assets/" + p["img"],
            "brand": {"@type": "Brand", "name": "토마스농장"},
            "offers": {
                "@type": "Offer",
                "url": PRODUCT_BASE + p["id"],
                "price": p["price"],
                "priceCurrency": "KRW",
                "availability": "https://schema.org/OutOfStock" if p["sold"] else "https://schema.org/InStock",
                "seller": {"@id": SITE + "/#organization"},
            },
        }
        # Google 리뷰 스니펫 정책: 외부(스마트스토어) 평점을 페이지 자체 평가처럼 주장하는
        # AggregateRating 구조화 데이터는 넣지 않는다. 평점·리뷰는 본문과 표에 출처와 함께만 표기.
        product_ld.append(d)

    itemlist = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "토마스농장 스마트스토어 상품",
        "numberOfItems": len(PRODUCTS),
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "item": {"@id": SITE + "/store/#product-" + p["id"]}}
            for i, p in enumerate(PRODUCTS)
        ],
    }

    ld = [
        ORG,
        webpage(path, title, desc, "assets/og-image.jpg"),
        *product_ld,
        itemlist,
        faq_ld(FAQ_STORE),
        breadcrumb_ld("스토어·상품", path),
    ]
    return title, desc, path, ld, head(title, desc, path, ld, "assets/og-image.jpg", 1), header("../", "store"), body


# ================================================================ PRODUCT DETAIL
# 판매 중 7종의 상세 페이지 데이터 — 2026-12-04 스마트스토어 상품 페이지에서 확인한 값만 기재
DETAILS = {
    "12714622201": {
        "slug": "healing-program",
        "title": "들이좋아 치유힐링 2시간 예약 | 사천 토마스농장 치유농업 프로그램",
        "desc": "경남 사천 토마스농장 들이좋아 치유힐링 2시간. 싱잉볼테라피·아로마테라피·곤충치유·원예체험·생태농장 누리기로 구성한 단체 프로그램입니다. 장애인·성인·어르신 단체가 참여하며, 1인 40,000원, 5명 이상 예약, 네이버 스마트스토어에서 예약 후 전화로 일정 확정.",
        "answer": "들이좋아 치유힐링은 싱잉볼테라피·곤충치유·원예체험·생태농장 누리기를 한 자리에 담은 2시간 단체 프로그램입니다. 장애인·성인·어르신 단체를 대상으로 하며, 스마트스토어 정규 2시간 상품은 1인 40,000원이고 5명 이상부터 예약할 수 있습니다. 기관·단체 맞춤형 프로그램도 2시간 1인 40,000원 기준이며, 시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내). 1회부터 다회기 연간 프로그램까지 기획합니다.",
        "facts": [("clock", "2시간"), ("users", "5명 이상 단체"), ("won", "1인 40,000원"), ("pin", "경남 사천 용현")],
        "points": [
            "싱잉볼테라피와 아로마테라피로 굳은 몸과 마음을 풀어놓습니다.",
            "곤충치유와 원예체험으로 손을 쓰고 마음을 가라앉힙니다.",
            "들멍·논멍·어싱으로 생태농장을 천천히 걷습니다.",
        ],
        "spec": [
            ("프로그램", "들이좋아 치유힐링 2시간 (대상 맞춤형)"),
            ("소요 시간", "2시간"),
            ("인원·가격", "5명 이상 단체 · 1인 40,000원 (스마트스토어 정규 2시간 상품)"),
            ("대상", "장애인·성인·어르신 단체"),
            ("맞춤형 프로그램", "기관·단체 맞춤형도 2시간 1인 40,000원 기준 · 시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내)"),
            ("회차", "1회부터 연간 다회기까지 · 회차·간격은 기관 일정에 맞춰 협의"),
            ("장소", ADDR),
            ("운영 시간", HOURS + " · 사전 예약제"),
            ("예약 방법", "네이버 스마트스토어에서 결제한 뒤 전화로 날짜·프로그램 확정"),
            ("진행", "복지원예사·곤충산업전문가 석영미·송광희 대표부부"),
            ("문의", TEL + " · " + TEL2 + " · 네이버 톡톡"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 상품 안내 기준"),
        ],
        "intro": (
            "정해진 틀보다, 오신 분들의 속도에 맞춥니다",
            [
                "들이좋아 치유힐링은 무언가를 잘해내야 하는 시간이 아니라, 들과 논을 천천히 걸으며 몸과 마음의 속도를 되찾는 시간입니다. 프로그램은 참여하는 분들의 상태와 목적에 맞춰 구성하며, 1회 체험부터 다회기 연간 프로그램까지 기획할 수 있습니다.",
                "스마트스토어 상품 안내에는 아래와 같은 내용이 프로그램 메뉴로 적혀 있습니다. 실제 진행에서는 인원과 계절, 대상에 따라 이 가운데 골라 진행하며, 세부 내용은 전화 상담으로 정합니다.",
            ],
        ),
        "steps": (
            "프로그램 메뉴",
            "스마트스토어 상품 안내에 적힌 구성입니다. 진행할 내용은 상담으로 정합니다.",
            [
                ("싱잉볼테라피", "싱잉볼의 울림에 몸을 맡기고 긴장을 내려놓는 시간입니다."),
                ("아로마테라피", "향으로 마음을 가라앉힙니다."),
                ("곤충과 함께하는 곤충치유", "곤충을 손 위에 올려 보고 천천히 호흡하며 몸의 감각을 깨웁니다."),
                ("그린프로틴 맛보기 &amp; 요리체험", "곤충식품 단백쌀국수를 맛보고, 식용곤충 누룽지를 만들어 봅니다."),
                ("마음챙김 명상 · 어싱 · 들멍", "맨발로 흙을 밟고 들과 논을 바라보며 걷습니다."),
                ("원예체험", "허브 삽목, 허브 스머지스틱, 모기 퇴치제, 화분 만들기, 꽃다발 만들기 가운데 계절과 대상에 맞춰 진행합니다."),
                ("고소애 비누 · 곤충 디라오마", "고소애 비누를 만들고 곤충 디라오마 작품을 만듭니다."),
                ("텃밭체험 · 생태농장 누리기", "텃밭을 돌보고 생태농장을 자유롭게 누립니다."),
            ],
            "위 구성은 상품 안내에 적힌 메뉴입니다. 시간 안에 모두 진행하는 것이 아니라 대상과 목적에 맞춰 고르며, 원하시는 내용은 전화로 상담해 주세요.",
        ),
        "cols": [
            ("heart", "이런 분께 좋습니다", [
                "몸과 마음이 지쳐 쉼이 필요한 성인",
                "어르신과 함께하는 복지·요양 단체",
                "기관·학교 단체의 힐링 프로그램",
                "한 번으로 끝내지 않고 다회기로 이어가려는 단체",
            ]),
            ("info", "예약·이용 안내", [
                "온라인(스마트스토어) 예약은 5명 이상 단체 기준입니다.",
                "개인·소규모(2~4명) 방문은 전화(010-4234-5145·010-3465-5145)나 네이버 톡톡으로 문의해 주세요.",
                "날짜와 프로그램은 전화로 한 번 더 문의해 주세요.",
                "스마트스토어에서 결제한 뒤 전화·톡톡으로 일정을 확정합니다.",
                "운영 시간은 매일 09:00~18:00, 사전 예약제입니다.",
            ]),
        ],
        "faq": [
            ("몇 명부터 예약할 수 있나요?", "온라인(스마트스토어) 예약은 5명 이상 단체 기준이며, 스마트스토어 정규 2시간 상품은 1인 40,000원입니다. 개인·소규모(2~4명) 방문은 전화(010-4234-5145·010-3465-5145) 또는 네이버 톡톡으로 문의해 주세요."),
            ("기관·단체 맞춤 프로그램 비용은 얼마인가요?", "들이좋아 치유힐링과 기관·단체 맞춤형 프로그램 모두 2시간 1인 40,000원 기준이며, 시간과 인원에 따라 금액은 할인이 가능합니다(상담 후 안내)."),
            ("누가 참여하는 프로그램인가요?", "장애인·성인·어르신 단체가 참여합니다. 복지관·요양·장애인 단체의 다회기 프로그램으로도 운영하며, 참여하는 분들의 상태와 목적에 맞춰 활동과 난이도를 조정합니다."),
            ("프로그램 내용을 우리 단체에 맞출 수 있나요?", "네. 상품 안내에도 대상자에 맞춰 1회부터 다회기 연간 프로그램까지 맞춤으로 기획한다고 적혀 있습니다. 원하는 주제와 시간을 알려 주시면 그에 맞춰 구성합니다."),
            ("예약은 어떻게 하나요?", "네이버 스마트스토어에서 상품을 결제한 뒤, 원하는 날짜와 인원, 프로그램을 전화나 네이버 톡톡으로 알려 주시면 일정을 확정합니다."),
            ("한 번만 참여할 수 있나요?", "1회 참여부터 다회기 연간 프로그램까지 기획할 수 있습니다. 회차와 간격은 대상과 목적에 맞춰 상담으로 정합니다."),
        ],
    },
    "12712232730": {
        "slug": "eco-education-1",
        "title": "생태전환교육 1 · 곤충 유충 사육상자 만들기 2시간 | 사천 토마스농장",
        "desc": "경남 사천 토마스농장 생태전환교육 1(2시간). 곤충 유충 사육상자 만들기 + 곤충체험 + 생태농장 탐방. 장수풍뎅이·넓적사슴벌레 유충 사육상자를 직접 만들어 가져갑니다. 1인 20,000원, 5명 이상 단체 예약.",
        "answer": "생태전환교육 1은 곤충 유충 사육상자를 직접 만들고, 곤충을 오감으로 만지고, 생태농장을 둘러보는 2시간 체험입니다. 1인 20,000원이며 5명 이상 단체부터 예약할 수 있습니다.",
        "facts": [("clock", "2시간"), ("users", "5명 이상 단체"), ("won", "1인 20,000원"), ("medal", "평점 5.0 · 리뷰 1 · 네이버 스마트스토어")],
        "points": [
            "장수풍뎅이·넓적사슴벌레 유충 사육상자를 직접 만듭니다.",
            "살아 있는 곤충을 보고 만지는 오감 체험입니다.",
            "곤충생태사육장·생태퇴비장을 둘러보고 곤충을 채집합니다.",
        ],
        "spec": [
            ("프로그램", "생태전환교육 1 (2시간)"),
            ("구성", "곤충 유충 사육상자 만들기 + 곤충체험 + 생태농장 탐방"),
            ("소요 시간", "2시간"),
            ("인원·가격", "5명 이상 단체 · 1인 20,000원"),
            ("대상", "유아·초등·가족·학교·기관 단체"),
            ("만드는 것", "장수풍뎅이·넓적사슴벌레 유충 사육상자 (계절에 따라 달라짐)"),
            ("장소", ADDR),
            ("운영 시간", HOURS + " · 사전 예약제"),
            ("예약 방법", "네이버 스마트스토어에서 결제한 뒤 전화로 날짜·프로그램 확정"),
            ("진행", "토마스와 앤 (복지원예사·곤충산업전문가)"),
            ("평점", "5.0 · 리뷰 1건 (네이버 스마트스토어 기준)"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 상품 안내 기준"),
        ],
        "intro": (
            "곤충 한 마리를 키우며 생명을 돌보는 법을 배웁니다",
            [
                "참나무발효톱밥과 먹이를 채운 사육상자를 직접 만들고, 그 안에 유충을 들여 집으로 가져갑니다. 아이들은 곤충을 키우는 동안 먹이와 온도, 습도를 살피며 작은 생명을 돌보는 법을 익힙니다.",
                "선생님은 복지원예사·곤충산업전문가인 토마스와 앤이 직접 맡습니다. 상품 안내에는 '토마스와 함께 떠나는 곤충여행'과 '오감으로 만나는 곤충체험'이 함께 적혀 있습니다.",
            ],
        ),
        "steps": (
            "이렇게 진행합니다",
            "스마트스토어 상품 안내에 적힌 순서입니다.",
            [
                ("곤충유충 사육상자 만들기", "장수풍뎅이·넓적사슴벌레 유충 가운데 계절에 따라 골라, 참나무발효톱밥과 먹이를 채운 사육상자를 만듭니다."),
                ("토마스와 함께 떠나는 곤충여행", "곤충의 한살이와 사는 곳을 이야기로 풀어 봅니다."),
                ("오감으로 만나는 곤충체험", "살아 있는 곤충을 눈으로 보고 손으로 만지며 몸 구조와 움직임을 관찰합니다."),
                ("생태농장 즐기기", "곤충생태사육장과 생태퇴비장을 둘러보고, 곤충채집과 단에 물주기, 농막 즐기기, 모래놀이, 토마스 기차타기로 잠시 쉬어 갑니다."),
            ],
            "만든 사육상자는 집으로 가져가 곤충을 키우는 데 씁니다. 계절에 따라 만드는 곤충이 달라집니다.",
        ),
        "cols": [
            ("users", "이런 분께 좋습니다", [
                "유치원·초등 단체 체험학습",
                "가족 나들이로 곤충을 처음 만나는 아이",
                "기관·복지 단체의 생태 프로그램",
                "집에서 곤충 키우기를 시작하려는 가정",
            ]),
            ("info", "예약·이용 안내", [
                "5명 이상 단체부터 예약할 수 있습니다.",
                "날짜와 프로그램은 전화로 한 번 더 문의해 주세요.",
                "결제 후 전화·톡톡으로 일정을 확정합니다.",
                "운영 시간은 매일 09:00~18:00, 사전 예약제입니다.",
            ]),
        ],
        "faq": [
            ("어떤 곤충을 키우나요?", "장수풍뎅이와 넓적사슴벌레 유충 가운데 계절에 따라 골라 사육상자를 만듭니다. 그날 만드는 곤충은 상품 안내에도 계절에 따라 달라진다고 적혀 있습니다."),
            ("만든 사육상자는 가져갈 수 있나요?", "네. 사육상자를 직접 만들고 집으로 가져가 곤충을 키우는 체험입니다. 먹이와 흙을 채운 상태로 드립니다."),
            ("몇 명부터 예약할 수 있나요?", "5명 이상 단체부터 예약할 수 있습니다. 1인 20,000원이며, 인원과 일정에 따라 상담으로 조정합니다."),
            ("유치원·초등 단체도 참여할 수 있나요?", "네. 유아·초등을 포함한 단체 체험으로 운영하고 있습니다. 인원과 아이들 나이를 알려 주시면 진행 방식을 함께 정합니다."),
        ],
    },
    "12712381293": {
        "slug": "eco-education-2",
        "title": "생태전환교육 2 · 굼벵이 분변토 반려화분 만들기 2시간 | 사천 토마스농장",
        "desc": "경남 사천 토마스농장 생태전환교육 2(2시간). 굼벵이 분변토로 나만의 반려화분 만들기 + 곤충체험 + 생태농장 탐방. 2023년 농촌진흥청 교육프로그램 경진대회 최우수상 프로그램. 1인 20,000원, 5명 이상 단체 예약.",
        "answer": "생태전환교육 2는 굼벵이 분변토로 나만의 반려화분을 만들고, 곤충체험과 생태농장 탐방을 함께 하는 2시간 체험입니다. 1인 20,000원이며 5명 이상 단체부터 예약할 수 있습니다.",
        "facts": [("clock", "2시간"), ("users", "5명 이상 단체"), ("won", "1인 20,000원"), ("award", "농촌진흥청 최우수상")],
        "points": [
            "굼벵이 분변토로 나만의 반려화분을 만듭니다.",
            "식물은 계절에 따라 달라집니다.",
            "곤충체험과 생태농장 탐방이 함께 이어집니다.",
        ],
        "spec": [
            ("프로그램", "생태전환교육 2 (2시간)"),
            ("구성", "원예체험(반려화분 만들기) + 곤충체험 + 생태농장 탐방"),
            ("소요 시간", "2시간"),
            ("인원·가격", "5명 이상 단체 · 1인 20,000원"),
            ("대상", "유아·초등·가족·어르신·기관 단체"),
            ("만드는 것", "굼벵이 분변토를 활용한 반려화분 (식물은 계절에 따라 달라짐)"),
            ("장소", ADDR),
            ("운영 시간", HOURS + " · 사전 예약제"),
            ("예약 방법", "네이버 스마트스토어에서 결제한 뒤 전화로 날짜·프로그램 확정"),
            ("진행", "토마스와 앤 (복지원예사·곤충산업전문가)"),
            ("수상", "2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회 최우수상"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 상품 안내 기준"),
        ],
        "intro": (
            "곤충의 흙이 식물의 흙으로 다시 살아나는 것을 손으로 확인합니다",
            [
                "굼벵이 분변토는 식용곤충을 키우며 나온 흙을 다시 식물의 거름으로 쓰는 토마스농장의 대표 소재입니다. 참가자는 이 흙에 식물을 심어 나만의 반려화분을 만듭니다.",
                "굼벵이 분변토를 활용한 장미·허브 화분 만들기 프로그램으로 2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회에서 최우수상을 받았습니다. 상품 안내에는 '분변토 활용 화분만들기'와 '토마스와 함께 떠나는 곤충여행', '오감으로 만나는 곤충체험', '생태농장 즐기기'가 함께 적혀 있습니다.",
            ],
        ),
        "steps": (
            "이렇게 진행합니다",
            "스마트스토어 상품 안내에 적힌 순서입니다.",
            [
                ("굼벵이 분변토 반려화분 만들기", "굼벵이 분변토를 활용해 나만의 반려화분을 만듭니다. 심는 식물은 계절에 따라 달라집니다."),
                ("토마스와 함께 떠나는 곤충여행", "곤충과 흙이 밭에서 다시 쓰이는 과정을 이야기로 풀어 봅니다."),
                ("오감으로 만나는 곤충체험", "살아 있는 곤충을 보고 만지며 몸 구조와 움직임을 관찰합니다."),
                ("생태농장 즐기기", "곤충생태사육장과 생태퇴비장을 둘러보고, 곤충채집과 단에 물주기, 농막 즐기기, 모래놀이, 토마스 기차타기로 잠시 쉬어 갑니다."),
            ],
            "만든 반려화분은 집으로 가져갑니다. 화분 관리 방법은 체험할 때 안내해 드립니다.",
        ),
        "cols": [
            ("users", "이런 분께 좋습니다", [
                "유치원·초등 단체 체험학습",
                "어르신과 함께하는 원예 프로그램",
                "기관·복지 단체의 생태전환교육",
                "식물과 흙을 좋아하는 가족",
            ]),
            ("info", "예약·이용 안내", [
                "5명 이상 단체부터 예약할 수 있습니다.",
                "날짜와 프로그램은 전화로 한 번 더 문의해 주세요.",
                "결제 후 전화·톡톡으로 일정을 확정합니다.",
                "운영 시간은 매일 09:00~18:00, 사전 예약제입니다.",
            ]),
        ],
        "faq": [
            ("어떤 화분을 만드나요?", "굼벵이 분변토를 활용해 나만의 반려화분을 만듭니다. 심는 식물은 계절에 따라 달라지며, 상품 안내에도 같은 내용이 적혀 있습니다."),
            ("화분은 가져갈 수 있나요?", "네. 직접 만든 반려화분을 집으로 가져갑니다. 관리 방법은 체험할 때 함께 안내해 드립니다."),
            ("몇 명부터 예약할 수 있나요?", "5명 이상 단체부터 예약할 수 있습니다. 1인 20,000원이며, 인원과 일정에 따라 상담으로 조정합니다."),
            ("생태전환교육 1·3과 무엇이 다른가요?", "만들기 내용이 다릅니다. 1은 곤충 유충 사육상자, 3은 곤충 성충 사육상자를 만들고, 2는 굼벵이 분변토로 반려화분을 만듭니다. 곤충체험과 생태농장 탐방은 세 과정에 함께 들어 있습니다."),
        ],
    },
    "12714239439": {
        "slug": "eco-education-3",
        "title": "생태전환교육 3 · 곤충 성충 사육상자 만들기 2시간 | 사천 토마스농장",
        "desc": "경남 사천 토마스농장 생태전환교육 3(2시간). 곤충 성충 사육상자 만들기 + 곤충체험 + 생태농장 탐방. 1인 40,000원(스마트스토어 판매가), 5명 이상 단체 예약.",
        "answer": "생태전환교육 3은 곤충 성충 사육상자를 직접 만들고, 곤충체험과 생태농장 탐방을 함께 하는 2시간 체험입니다. 스마트스토어 판매가는 1인 40,000원이며 5명 이상 단체부터 예약할 수 있습니다.",
        "facts": [("clock", "2시간"), ("users", "5명 이상 단체"), ("won", "1인 40,000원"), ("bug", "성충 사육상자")],
        "points": [
            "곤충 성충 사육상자를 직접 만듭니다.",
            "장수풍뎅이·넓적사슴벌레 가운데 계절에 따라 달라집니다.",
            "곤충체험과 생태농장 탐방이 함께 이어집니다.",
        ],
        "spec": [
            ("프로그램", "생태전환교육 3 (2시간)"),
            ("구성", "곤충 성충 사육상자 만들기 + 곤충체험 + 생태농장 탐방"),
            ("소요 시간", "2시간"),
            ("인원·가격", "5명 이상 단체 · 1인 40,000원 (스마트스토어 판매가)"),
            ("대상", "유아·초등·가족·학교·기관 단체"),
            ("만드는 것", "장수풍뎅이·넓적사슴벌레 성충 사육상자 (계절에 따라 달라짐)"),
            ("장소", ADDR),
            ("운영 시간", HOURS + " · 사전 예약제"),
            ("예약 방법", "네이버 스마트스토어에서 결제한 뒤 전화로 날짜·인원·프로그램 확정"),
            ("진행", "토마스와 앤 (복지원예사·곤충산업전문가)"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 판매가 기준"),
        ],
        "intro": (
            "유충에서 성충으로, 한살이의 끝을 직접 만납니다",
            [
                "생태전환교육 3은 곤충의 성충 사육상자를 만드는 과정입니다. 장수풍뎅이와 넓적사슴벌레 가운데 계절에 따라 곤충을 골라, 성충이 살 상자를 직접 꾸밉니다.",
                "상품 구성은 '곤충성충 사육상자만들기 + 곤충체험 + 생태농장 탐방'이고, 2시간 체험에 1인 40,000원입니다. 네이버 스마트스토어에서 결제하신 뒤 전화로 날짜와 인원을 확정해 주세요.",
            ],
        ),
        "steps": (
            "이렇게 진행합니다",
            "스마트스토어 상품 안내에 적힌 순서입니다.",
            [
                ("곤충성충 사육상자 만들기", "장수풍뎅이·넓적사슴벌레 가운데 계절에 따라 곤충을 골라 성충 사육상자를 만듭니다."),
                ("토마스와 함께 떠나는 곤충여행", "알에서 유충, 번데기, 성충으로 이어지는 한살이를 이야기로 풀어 봅니다."),
                ("오감으로 만나는 곤충체험", "살아 있는 곤충을 보고 만지며 몸 구조와 움직임을 관찰합니다."),
                ("생태농장 즐기기", "곤충생태사육장과 생태퇴비장을 둘러보고, 곤충채집과 단에 물주기, 농막 즐기기, 모래놀이, 토마스 기차타기로 잠시 쉬어 갑니다."),
            ],
            "만든 사육상자는 집으로 가져갑니다. 계절에 따라 만드는 곤충이 달라집니다.",
        ),
        "cols": [
            ("users", "이런 분께 좋습니다", [
                "곤충 키우기를 이어가려는 초등 가정",
                "유치원·초등 단체 체험학습",
                "기관·복지 단체의 생태 프로그램",
                "한살이를 직접 보고 배우고 싶은 아이",
            ]),
            ("info", "예약·이용 안내", [
                "5명 이상 단체부터 예약할 수 있습니다.",
                "체험비는 1인 40,000원입니다.",
                "날짜와 프로그램은 전화로 한 번 더 문의해 주세요.",
                "운영 시간은 매일 09:00~18:00, 사전 예약제입니다.",
            ]),
        ],
        "faq": [
            ("체험비는 얼마인가요?", "2시간 1인 40,000원입니다. 5명 이상 단체부터 예약할 수 있으며, 날짜와 인원은 전화 010-4234-5145·010-3465-5145로 문의해 주세요."),
            ("어떤 곤충을 키우나요?", "장수풍뎅이와 넓적사슴벌레 가운데 계절에 따라 골라 성충 사육상자를 만듭니다."),
            ("만든 사육상자는 가져갈 수 있나요?", "네. 사육상자를 직접 만들고 집으로 가져가 곤충을 키우는 체험입니다."),
            ("생태전환교육 1과 무엇이 다른가요?", "1은 곤충 유충 사육상자를, 3은 성충 사육상자를 만듭니다. 곤충체험과 생태농장 탐방은 두 과정에 함께 들어 있습니다."),
        ],
    },
    "7055104290": {
        "slug": "hwan-gift-set",
        "title": "굼벵이환 선물세트 2g×30포×3통 | 국산 꽃벵이환 120,000원 | 토마스농장",
        "desc": "토마스농장 굼벵이환 선물세트(2g×30포×3통). 국내산 흰점박이꽃무지유충 95%와 국내산 찹쌀풀 5%로 만든 고단백 건강환입니다. 150,000원에서 20% 할인한 120,000원, 무료배송, 평점 4.93·리뷰 14. 네이버 스마트스토어에서 구매.",
        "answer": "굼벵이환 선물세트는 국내산 흰점박이꽃무지유충 95%와 국내산 찹쌀풀 5%로 만든 2g 스틱환 30포를 3통으로 묶은 상품입니다. 150,000원에서 20% 할인한 120,000원이며 무료배송입니다.",
        "facts": [("store", "2g×30포×3통"), ("won", "120,000원 (20% 할인)"), ("truck", "무료배송"), ("award", "평점 4.93 · 리뷰 14 · 네이버 스마트스토어")],
        "points": [
            "국내산 흰점박이꽃무지유충 95%·국내산 찹쌀풀 5%로 만든 환입니다.",
            "1일 1~2회, 1회 1포(2g)를 물과 함께 먹습니다.",
            "스틱 30포 3통을 선물 포장으로 묶은 세트입니다.",
        ],
        "spec": [
            ("구성", "2g × 30포 × 3통 (총 90포)"),
            ("원재료·함량", "국내산 흰점박이꽃무지유충 95%, 찹쌀풀(국내산) 5%"),
            ("식품 유형", "식용곤충 가공품(환 형태)"),
            ("원산지", "국산(경상남도 사천시)"),
            ("제조사", "사천시농산물종합가공센터"),
            ("브랜드", "깐깐한농부"),
            ("섭취 방법", "1일 1~2회, 1회 1포(2g)를 물과 함께"),
            ("소비기한", "제조일로부터 24개월"),
            ("보관 방법", "직사광선을 피해 서늘한 곳, 개봉 후 밀폐 보관"),
            ("가격", "150,000원 → 120,000원 (20% 할인)"),
            ("배송", "무료배송 (제주·도서지역 4,000원 추가) · 무료 교환·반품(최초 1회)"),
            ("평점", "4.93 · 리뷰 14건 (네이버 스마트스토어 기준)"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 상품 정보 기준"),
        ],
        "intro": (
            "사천에서 키우고, 사천에서 가공한 꽃벵이환",
            [
                "깐깐한농부는 사천시농업기술센터와 지역 농가가 함께 만든 지역 농산물 공동 브랜드입니다. 토마스농장은 이 브랜드의 꽃벵이(흰점박이꽃무지 유충)를 직접 사육해 원료로 보냅니다.",
                "원료는 국내산 참나무 발효톱밥과 제철 과일을 먹여 키우고, 가공 전 4~5일 동안 절식 과정을 거칩니다. 사천시농산물종합가공센터에서 저온 건조 공정으로 환을 만듭니다. 상품 안내에는 무첨가 청정건조 공법으로 활력과 면역을 채우는 자연단백질환(100g당 단백질 55g · 1일 영양성분 기준치 100%)이라고 적혀 있으며, 네이버 스마트스토어와 사천시 공식 쇼핑몰 ‘사천몰’에서도 만나볼 수 있습니다.",
            ],
        ),
        "steps": (
            "섭취 방법",
            "스마트스토어 상품 안내에 적힌 방법입니다.",
            [
                ("하루 1~2회, 1회 1포", "(2g)를 물과 함께 먹습니다. 상품 정보 고시에는 1일 1포로 적혀 있으니 처음에는 안내된 양부터 시작하세요."),
                ("어르신·학생·체력 관리가 필요한 분", "모두 섭취할 수 있다고 안내되어 있습니다."),
                ("가루로 부숴서", "요거트나 주스에 타서 먹을 수도 있습니다."),
            ],
            "섭취량과 섭취 방법은 상품 안내를 기준으로 안내드립니다. 개인 건강 상태에 따른 문의는 판매자(010-4234-5145)에게 확인해 주세요.",
        ),
        "cols": [
            ("heart", "이런 분께 좋습니다", [
                "부모님·어르신 선물을 찾는 분",
                "단백질 보충이 필요한 성인",
                "명절·감사의 마음을 전할 선물",
                "환 형태라 간편하게 챙겨 먹고 싶은 분",
            ]),
            ("info", "보관·배송 안내", [
                "직사광선을 피해 서늘한 곳에 두고, 습기 많은 곳은 피합니다.",
                "장기 보관할 때는 밀폐용기에 담아 냉장 또는 냉동 보관을 권합니다.",
                "개봉 후에는 공기 접촉을 최소화합니다.",
                "전용 지퍼백에 개별 밀봉해 에어캡으로 완충 포장해 보냅니다.",
            ]),
        ],
        "faq": [
            ("선물세트와 1통 상품은 무엇이 다른가요?", "같은 꽃벵이환 2g×30포를 1통으로 담은 상품이 50,000원, 같은 환 3통을 선물세트로 묶은 상품이 150,000원에서 20% 할인된 120,000원입니다."),
            ("하루에 얼마나 먹나요?", "상품 정보 고시에는 1일 1포, 상세 안내에는 하루 1~2회 1회 1포(2g)를 물과 함께 먹는다고 적혀 있습니다. 처음에는 1포부터 시작해 보세요."),
            ("배송비는 얼마인가요?", "무료배송입니다. 제주·도서지역은 4,000원이 추가됩니다. 무료 교환·반품은 최초 1회 가능합니다."),
            ("유통기한은 얼마나 되나요?", "제조일로부터 24개월입니다. 개봉 후에는 밀폐 보관하고 가능한 빨리 드세요."),
        ],
    },
    "7056069726": {
        "slug": "hwan-1box",
        "title": "굼벵이환 1통 2g×30포 | 국산 꽃벵이환 50,000원 | 토마스농장",
        "desc": "토마스농장 굼벵이환 1통(2g×30포). 국내산 흰점박이꽃무지유충 95%와 국내산 찹쌀풀 5%로 만든 고단백 자연단백질환입니다. 50,000원, 무료배송. 1일 1~2회 1포를 물과 함께. 네이버 스마트스토어에서 구매.",
        "answer": "굼벵이환 1통은 국내산 흰점박이꽃무지유충 95%와 국내산 찹쌀풀 5%로 만든 2g 스틱환 30포 한 통입니다. 50,000원이며 무료배송이고, 1일 1~2회 1포를 물과 함께 먹습니다.",
        "facts": [("store", "2g×30포 1통"), ("won", "50,000원"), ("truck", "무료배송"), ("leaf", "국내산 꽃벵이")],
        "points": [
            "국내산 흰점박이꽃무지유충 95%·국내산 찹쌀풀 5%로 만든 환입니다.",
            "2g 스틱 30포 한 통으로 간편하게 챙겨 먹습니다.",
            "1일 1~2회, 1회 1포를 물과 함께 먹습니다.",
        ],
        "spec": [
            ("구성", "2g × 30포 1통"),
            ("원재료·함량", "국내산 흰점박이꽃무지유충 95%, 찹쌀풀(국내산) 5%"),
            ("식품 유형", "식용곤충 가공품(환 형태)"),
            ("원산지", "국산(경상남도 사천시)"),
            ("제조사", "사천시농산물종합가공센터"),
            ("브랜드", "깐깐한농부"),
            ("섭취 방법", "1일 1~2회, 1회 1포(2g)를 물과 함께"),
            ("소비기한", "제조일로부터 24개월"),
            ("보관 방법", "직사광선을 피해 서늘한 곳, 개봉 후 밀폐 보관"),
            ("가격", "50,000원"),
            ("배송", "무료배송 (제주·도서지역 4,000원 추가) · 무료 교환·반품(최초 1회)"),
            ("평점", "아직 등록된 리뷰가 없습니다 (네이버 스마트스토어 기준)"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 상품 정보 기준"),
        ],
        "intro": (
            "먼저 한 통으로 시작해 보는 꽃벵이환",
            [
                "선물세트가 3통 구성이라면, 1통 상품은 같은 꽃벵이환 2g×30포를 한 통만 담은 구성입니다. 처음 맛을 보고 결정하고 싶을 때 부담이 적습니다.",
                "원료와 만드는 과정은 선물세트와 같습니다. 국내산 흰점박이꽃무지유충 95%에 국내산 찹쌀풀 5%를 더해 사천시농산물종합가공센터에서 저온 건조 공정으로 만들며, 100g당 단백질 55g(1일 영양성분 기준치 100%)이 담긴 고단백 환으로 네이버 스마트스토어와 사천시 공식 쇼핑몰 ‘사천몰’에서 구매할 수 있습니다.",
            ],
        ),
        "steps": (
            "섭취 방법",
            "스마트스토어 상품 안내에 적힌 방법입니다.",
            [
                ("하루 1~2회, 1회 1포", "(2g)를 물과 함께 먹습니다. 상품 정보 고시에는 1일 1포로 적혀 있습니다."),
                ("어르신·학생·체력 관리가 필요한 분", "모두 섭취할 수 있다고 안내되어 있습니다."),
                ("가루로 부숴서", "요거트나 주스에 타서 먹을 수도 있습니다."),
            ],
            "섭취량과 섭취 방법은 상품 안내를 기준으로 안내드립니다. 개인 건강 상태에 따른 문의는 판매자(010-4234-5145)에게 확인해 주세요.",
        ),
        "cols": [
            ("heart", "이런 분께 좋습니다", [
                "꽃벵이환을 처음 먹어 보려는 분",
                "매일 챙겨 먹을 건강환을 찾는 분",
                "부모님께 한 통만 먼저 드려 보고 싶은 분",
                "환 형태라 간편하게 챙겨 먹고 싶은 분",
            ]),
            ("info", "보관·배송 안내", [
                "직사광선을 피해 서늘한 곳에 두고, 습기 많은 곳은 피합니다.",
                "장기 보관할 때는 밀폐용기에 담아 냉장 또는 냉동 보관을 권합니다.",
                "개봉 후에는 공기 접촉을 최소화합니다.",
                "전용 지퍼백에 개별 밀봉해 에어캡으로 완충 포장해 보냅니다.",
            ]),
        ],
        "faq": [
            ("선물세트와 무엇이 다른가요?", "1통 상품은 2g×30포 한 통(50,000원)이고, 선물세트는 같은 환 3통을 선물 포장으로 묶은 상품(120,000원)입니다."),
            ("하루에 얼마나 먹나요?", "상품 정보 고시에는 1일 1포, 상세 안내에는 하루 1~2회 1회 1포(2g)를 물과 함께 먹는다고 적혀 있습니다."),
            ("배송비는 얼마인가요?", "무료배송입니다. 제주·도서지역은 4,000원이 추가됩니다."),
            ("리뷰가 없는 상품인가요?", "2026년 12월 4일 확인 기준으로 아직 등록된 리뷰가 없습니다. 같은 환을 담은 선물세트에는 평점 4.93의 리뷰 14건이 있습니다."),
        ],
    },
    "5008943132": {
        "slug": "dried-gunjaengi-100g",
        "title": "굼벵이 건조 100g (33g×3통) | 국산 굼벵이 100% 저온 건조 | 토마스농장",
        "desc": "토마스농장 굼벵이 건조 100g(33g×3통). 국내산 굼벵이 100%를 저온 순환 건조한 자연단백질 간식입니다. 50,000원, 무료배송, 평점 5.0·리뷰 11. 갈아서 물·요거트·주스에 타거나 요리에 넣어 드세요.",
        "answer": "굼벵이 건조 100g은 국내산 굼벵이 100%를 저온 순환 건조한 33g 3통 구성입니다. 50,000원, 무료배송이며 갈아서 물·요거트·주스에 타거나 볶음밥·죽 같은 요리에 넣어 먹습니다.",
        "facts": [("store", "33g×3통 (100g)"), ("won", "50,000원"), ("truck", "무료배송"), ("award", "평점 5.0 · 리뷰 11 · 네이버 스마트스토어")],
        "points": [
            "국내산 굼벵이 100%만 사용했습니다.",
            "저온 순환 건조로 고소하고 바삭한 식감을 살렸습니다.",
            "환·파우더·요리 어디에나 활용할 수 있습니다.",
        ],
        "spec": [
            ("구성", "33g × 3통 (총 100g)"),
            ("원재료", "굼벵이 100%(국내산)"),
            ("식품 유형", "식용곤충 가공품(건조형)"),
            ("원산지", "국산(경상남도 사천시)"),
            ("생산자", "토마스농장 (송광희·석영미)"),
            ("무게·포장", "0.3kg · 용기형"),
            ("섭취 방법", "1일 1회 2~3g(티스푼 1)을 기준으로, 갈거나 요리에 넣어 섭취"),
            ("소비기한", "제조일로부터 24개월"),
            ("보관 방법", "실온 보관 · 개봉 후 밀폐용기에 담아 냉장 또는 냉동"),
            ("가격", "50,000원"),
            ("배송", "무료배송 (제주·도서지역 4,000원 추가) · 무료 교환·반품(최초 1회)"),
            ("평점", "5.0 · 리뷰 11건 (네이버 스마트스토어 기준)"),
            ("기준", "2026년 12월 4일 네이버 스마트스토어 상품 정보 기준"),
        ],
        "intro": (
            "첨가물 없이, 굼벵이 원물 그대로",
            [
                "토마스농장은 첨가물 없이 굼벵이 100% 원물만 사용해 고소하고 담백한 풍미를 살렸습니다. 국내산 참나무 발효톱밥과 제철 과일을 먹여 키운 굼벵이를 가공 전 4일 동안 절식한 뒤 저온 순환 건조합니다.",
                "고온으로 말리면 단백질과 미네랄이 손실될 수 있어, 낮은 온도로 천천히 말리는 저온 순환 건조 방식을 씁니다. 상품 안내에는 3통을 각각 지퍼백으로 밀봉해 개별 포장하고, 에어캡과 안전 박스로 보낸다고 적혀 있습니다.",
            ],
        ),
        "steps": (
            "이렇게 먹습니다",
            "스마트스토어 상품 안내에 적힌 방법입니다.",
            [
                ("갈아서", "믹서기로 곱게 갈아 물·요거트·주스에 타 먹습니다."),
                ("환으로", "꿀·과즙과 섞어 동그랗게 빚어 환처럼 먹습니다."),
                ("요리에", "볶음밥·죽·샐러드 등 평소 요리에 넣어 함께 먹습니다."),
            ],
            "1일 권장량은 1회 2~3g(티스푼 1)이며, 피로할 때는 2스푼, 처음에는 소량부터 시작하도록 안내하고 있습니다.",
        ),
        "cols": [
            ("heart", "이런 분께 좋습니다", [
                "부모님 건강 선물을 찾는 분",
                "단백질 간식을 찾는 성인",
                "갈아서 요거트·주스에 타 먹고 싶은 분",
                "요리에 자연단백질을 더하고 싶은 분",
            ]),
            ("info", "보관·배송 안내", [
                "직사광선을 피해 서늘한 곳에 보관합니다.",
                "개봉 후에는 밀폐용기에 담아 냉장 또는 냉동 보관합니다.",
                "3통을 각각 지퍼백으로 밀봉해 개별 포장합니다.",
                "출고 전 중량과 상태를 확인해 에어캡으로 완충 포장합니다.",
            ]),
        ],
        "faq": [
            ("어떻게 먹나요?", "믹서기로 갈아 물·요거트·주스에 타거나, 꿀·과즙과 섞어 환처럼 빚어 먹거나, 볶음밥·죽·샐러드에 넣어 먹습니다. 1일 권장량은 1회 2~3g(티스푼 1)입니다."),
            ("원재료가 무엇인가요?", "굼벵이 100%(국내산)입니다. 첨가물 없이 원물만 사용했습니다."),
            ("배송비는 얼마인가요?", "무료배송입니다. 제주·도서지역은 4,000원이 추가됩니다."),
            ("보관은 어떻게 하나요?", "실온에 두되 직사광선을 피하고, 개봉 후에는 밀폐용기에 담아 냉장 또는 냉동 보관합니다. 소비기한은 제조일로부터 24개월입니다."),
        ],
    },
}


# 상세 페이지 사진 — 2026-12-04 네이버 스마트스토어 상세설명에서 확인해 선별한 실사
# ---------------------------------------------------------------- 스토리·표 보강 (에디토리얼 본문)
STORY = {
    "healing-program": (
        "A DAY AT THE FARM",
        "정해진 순서보다, 그날의 컨디션에 맞춰",
        [
            "들이좋아 치유힐링은 같은 순서를 그대로 반복하지 않습니다. 앉아 있는 시간과 서 있는 시간, 걷는 시간을 번갈아 두면서 몸이 긴장을 풀도록 흐름을 짭니다. 시작은 가볍게 인사하고 몸을 푸는 시간, 가운데는 싱잉볼과 향, 곤충과 흙을 만지는 감각 활동, 마지막은 들과 논을 바라보며 조용히 걷는 시간으로 이어집니다.",
            "진행은 복지원예사이자 곤충산업전문가인 석영미·송광희 대표부부가 맡습니다. 어르신 단체에서는 앉아서 할 수 있는 활동을 늘리고, 학교나 기관에서는 손으로 만드는 비중을 높이는 식으로 대상을 먼저 살핍니다. 같은 2시간이라도 단체마다 활동의 무게가 달라지는 이유입니다.",
            "한 번으로 끝내지 않고 이어 가려는 단체를 위해 1회부터 다회기 연간 프로그램까지 기획합니다. 회차마다 계절이 바뀌고 그때 자라는 허브와 꽃, 만날 수 있는 곤충이 달라지므로 같은 농장에서도 매번 다른 장면을 만납니다.",
        ],
    ),
    "eco-education-1": (
        "WHAT CHILDREN TAKE HOME",
        "상자를 채우고, 유충을 들이고, 집으로 가져갑니다",
        [
            "체험의 중심에는 직접 만든 사육상자가 있습니다. 참나무 발효톱밥을 손으로 채우고 먹이를 넣은 뒤, 그날 준비된 유충을 상자에 들입니다. 만든 상자는 그대로 집으로 가져가 곤충을 키우는 데 씁니다. 아이들은 먹이와 온도, 습도를 살피며 작은 생명을 돌보는 법을 몸으로 익힙니다.",
            "상자 만들기만 하고 끝나지 않습니다. '토마스와 함께 떠나는 곤충여행'에서 곤충의 한살이와 사는 곳을 이야기로 풀고, '오감으로 만나는 곤충체험'에서 살아 있는 곤충을 눈으로 보고 손으로 만집니다. 유충에서 성충으로 자라는 시간을 미리 상상해 보는 셈입니다.",
            "마지막은 생태농장을 걷는 시간입니다. 곤충생태사육장과 생태퇴비장을 둘러보고, 곤충을 찾아보고, 단에 물을 주고, 모래놀이와 토마스 기차로 잠시 쉬어 갑니다. 2시간 안에 만들기와 관찰, 바깥 활동이 자연스럽게 이어집니다.",
        ],
    ),
    "eco-education-2": (
        "SOIL FROM THE FARM",
        "굼벵이가 남긴 흙에 나만의 식물을 심습니다",
        [
            "프로그램에서 쓰는 흙은 농장에서 기른 굼벵이의 분변토입니다. 참나무 발효톱밥을 먹고 자란 굼벵이가 남긴 흙이라, 아이들이 곤충과 흙이 어떻게 이어지는지 직접 보게 됩니다. 화분에 그 흙을 담고, 그날 준비된 식물을 심고, 이름표를 꽂아 '나만의 반려화분'으로 완성합니다.",
            "심는 식물은 계절에 따라 달라집니다. 봄과 여름에는 자라는 잎과 꽃이 다르고, 그때 농장에 있는 식물 가운데 골라 심습니다. 만든 화분은 집으로 가져가 물을 주며 키웁니다. 식물을 돌보는 일은 곤충을 키우는 일과 닮아 있습니다.",
            "이 프로그램은 2023년 농촌진흥청 농촌교육농장 교육프로그램 중앙경진대회에서 최우수상을 받은 '굼벵이 분변토를 활용한 장미·허브 화분 만들기'를 바탕으로 합니다. 화분 만들기 뒤에는 곤충체험과 생태농장 탐방이 이어집니다.",
        ],
    ),
    "eco-education-3": (
        "A HOME FOR THE ADULT BEETLE",
        "성충이 살 집을 직접 짓습니다",
        [
            "생태전환교육 3은 유충이 아니라 성충 사육상자를 만드는 프로그램입니다. 사육통에 발효톱밥과 흙을 채우고, 통나무와 먹이를 놓아 성충이 기어오르고 숨을 수 있는 공간을 만듭니다. 완성된 상자에 장수풍뎅이 또는 넓적사슴벌레 성충이 들어갑니다.",
            "키트에는 사육통, 참나무 발효톱밥, 먹이, 곤충이 함께 준비됩니다. 만드는 곤충은 계절에 따라 정해지며, 그날 어떤 성충이 준비되는지는 방문 시점에 따라 달라집니다. 만든 상자는 집으로 가져가 성충을 키우는 데 씁니다.",
            "유충 사육상자를 만드는 생태전환교육 1보다 재료와 구성이 많아 판매가가 40,000원입니다. 스마트스토어 판매가도 1인 40,000원으로 안내되어 있습니다.",
        ],
    ),
    "hwan-gift-set": (
        "FROM FARM TO PACKAGE",
        "농장에서 기르고, 가공센터에서 환으로",
        [
            "꽃벵이환의 원료는 토마스농장이 직접 기릅니다. 흰점박이꽃무지 유충을 국내산 참나무 발효톱밥과 제철 과일을 먹여 키우고, 가공 전 4~5일 동안 절식 과정을 거칩니다. 먹이를 비우고 몸을 정돈한 뒤 원료로 넘깁니다.",
            "가공은 사천시농산물종합가공센터에서 이뤄집니다. 상품 안내에는 무첨가 청정건조 공법으로 활력과 면역을 채우는 자연단백질환이라고 적혀 있습니다. 저온 건조 공정을 거쳐 2g 스틱 30포로 담고, 이 환 3통을 선물 포장으로 묶은 것이 이 상품입니다.",
            "'깐깐한농부'는 사천시농업기술센터와 지역 농가가 함께 만든 지역 농산물 공동 브랜드입니다. 한 지역에서 기르고, 가공하고, 포장까지 마치는 셈이라 원료의 출처가 분명합니다. 집에서 드시기보다 부모님이나 지인께 전할 때 세 통 구성을 찾는 분이 많습니다.",
        ],
    ),
    "hwan-1box": (
        "START WITH ONE",
        "선물세트와 같은 환, 한 통으로 시작합니다",
        [
            "굼벵이환 1통은 선물세트에 들어가는 것과 같은 꽃벵이환 2g 스틱 30포를 한 통만 담은 상품입니다. 처음 맛을 보고 결정하고 싶거나, 매일 챙겨 먹을 양만 필요한 분께 맞습니다. 원료와 만드는 과정, 포장 방식은 선물세트와 같습니다.",
            "국내산 흰점박이꽃무지유충 95%에 국산 찹쌀풀 5%를 더해 만듭니다. 토마스농장이 참나무 발효톱밥과 제철 과일로 기른 원료를 사천시농산물종합가공센터에서 저온 건조 공정으로 가공합니다. 스틱형이라 한 포씩 뜯어 간편하게 챙길 수 있습니다.",
            "섭취는 하루 1~2회, 1회 1포를 물과 함께 하는 것으로 안내되어 있습니다. 가루로 부숴 요거트나 주스에 타서 먹을 수도 있습니다. 처음 시작하는 분이라면 상품 정보 고시에 적힌 1일 1포부터 시작해 보세요.",
        ],
    ),
    "dried-gunjaengi-100g": (
        "ONE INGREDIENT",
        "굼벵이 100%, 저온 순환 건조",
        [
            "굼벵이 건조 100g의 원재료는 국내산 굼벵이 100%입니다. 토마스농장이 참나무 발효톱밥과 제철 과일을 먹여 기르고, 가공 전 4일 동안 절식합니다. 먹이를 비운 뒤 씻어서 저온 순환 방식으로 건조합니다.",
            "고온에서 오래 말리면 단백질과 미네랄이 손실되기 쉽습니다. 상품 안내에는 저온 순환 건조로 그 손실을 최소화한다고 적혀 있습니다. 그 결과 갓 잡은 새우보다 고소한 풍미와 바삭한 식감이 살아나고, 번데기와 비슷한 고소함을 찾는 분들이 다시 찾습니다.",
            "33g씩 세 통으로 나누어 담아 보냅니다. 한 통을 열어 먹는 동안 나머지 두 통은 밀봉 상태로 두면 되어, 개봉 후 보관 부담이 적습니다. 리뷰에는 수술 후 회복을 위해 선물했다는 이야기와, 세 통으로 나뉘어 있어 위생적이라는 평이 있습니다.",
        ],
    ),
}

EXTRA_INTRO = {
    "healing-program": "2시간 동안 싱잉볼과 향, 곤충과 흙, 들과 논을 오가며 몸의 긴장을 풀어 놓습니다. 하루의 일정과 인원만 알려 주시면 그에 맞춰 순서를 다시 짭니다. 네이버 스마트스토어에서 결제한 뒤 전화나 톡톡으로 날짜를 확정합니다.",
    "eco-education-1": "체험은 매일 09:00~18:00 사전 예약제로 운영하며, 5명 이상 단체부터 예약할 수 있습니다. 만드는 곤충과 상자 구성은 계절에 따라 달라지므로, 방문 시기에 무엇을 만드는지 전화로 확인하시면 좋습니다.",
    "eco-education-2": "유아부터 초등, 가족 단체까지 참여할 수 있고, 어르신 단체에서는 앉아서 하는 활동 위주로 조정합니다. 만든 화분은 그날 바로 가져가실 수 있으며, 흙이 묻을 수 있으니 편한 복장이 좋습니다.",
    "eco-education-3": "성충 사육상자는 유충 상자보다 재료가 많아 만들 시간이 조금 더 걸립니다. 5명 이상 단체 예약을 받고 있으며, 아이들 나이와 인원을 알려 주시면 진행 방식을 함께 정합니다.",
    "hwan-gift-set": "2g 스틱 30포를 세 통으로 묶어 선물 포장한 구성입니다. 무료배송이며 제주·도서지역은 4,000원이 추가됩니다. 가격과 재고는 스마트스토어 상품 페이지가 기준입니다.",
    "hwan-1box": "2g 스틱 30포 한 통으로, 하루 1포씩 계산하면 한 달 분량입니다. 무료배송이며 제주·도서지역은 4,000원이 추가됩니다.",
    "dried-gunjaengi-100g": "33g씩 세 통, 모두 100g입니다. 믹서로 갈아 물이나 요거트, 죽에 넣거나 볶음밥·샐러드 같은 요리에 얹어 먹습니다. 1일 권장량은 1회 2~3g(티스푼 1)으로 안내되어 있습니다.",
}

TABLES = {
    "hwan-gift-set": (
        "꽃벵이환이 만들어지는 과정",
        [
            ("사육", "국내산 참나무 발효톱밥과 제철 과일을 먹여 토마스농장에서 기릅니다."),
            ("절식", "가공 전 4~5일 동안 먹이를 주지 않고 절식합니다."),
            ("건조·가공", "사천시농산물종합가공센터에서 저온 건조 공정으로 환을 만듭니다."),
            ("담기", "2g 스틱 30포로 담아 한 통을 만듭니다."),
            ("포장", "3통을 선물 포장으로 묶고, 전용 지퍼백과 에어캡으로 완충해 보냅니다."),
        ],
    ),
    "hwan-1box": (
        "꽃벵이환이 만들어지는 과정",
        [
            ("사육", "국내산 참나무 발효톱밥과 제철 과일을 먹여 토마스농장에서 기릅니다."),
            ("절식", "가공 전 4~5일 동안 먹이를 주지 않고 절식합니다."),
            ("건조·가공", "사천시농산물종합가공센터에서 저온 건조 공정으로 환을 만듭니다."),
            ("담기", "2g 스틱 30포를 한 통에 담습니다."),
            ("포장", "전용 지퍼백에 밀봉하고 에어캡으로 완충해 보냅니다."),
        ],
    ),
    "dried-gunjaengi-100g": (
        "건조 굼벵이가 만들어지는 과정",
        [
            ("사육", "국내산 참나무 발효톱밥과 제철 과일을 먹여 토마스농장에서 기릅니다."),
            ("절식", "가공 전 4일 동안 먹이를 주지 않고 절식합니다."),
            ("세척", "절식을 마친 굼벵이를 씻어 물기를 정리합니다."),
            ("건조", "저온 순환 방식으로 천천히 말려 단백질과 미네랄 손실을 줄입니다."),
            ("포장", "33g씩 세 통에 나누어 담고, 통마다 지퍼백으로 밀봉해 보냅니다."),
        ],
    ),
}

for _d in DETAILS.values():
    _slug = _d["slug"]
    if _slug in STORY:
        _d["story"] = STORY[_slug]
    if _slug in EXTRA_INTRO:
        _d["intro"] = (_d["intro"][0], list(_d["intro"][1]) + [EXTRA_INTRO[_slug]])
    if _slug in TABLES:
        _d["table"] = TABLES[_slug]


PHOTOS = {
    "healing-program": {
        "spec_line": "2시간 · 5명 이상 단체 · 1인 40,000원",
        "gallery": [
            ("detail-healing-program-1.jpg", 860, 860, "식탁 위에 가지런히 놓인 싱잉볼 — 들이좋아 치유힐링 프로그램의 싱잉볼테라피", "싱잉볼의 울림에 몸을 맡기는 싱잉볼테라피"),
            ("detail-healing-program-2.jpg", 860, 860, "손등 위에 굼벵이를 올려 놓고 호흡하는 곤충치유 체험", "곤충을 손 위에 올려 보고 감각을 깨우는 곤충치유"),
            ("detail-healing-program-7.jpg", 860, 587, "아이들이 탁자에 둘러앉아 싱잉볼을 울려 보는 원예·음악 치유 수업", "대상에 맞춰 싱잉볼을 직접 울려 보는 시간"),
            ("detail-healing-program-6.jpg", 860, 860, "노란 벼가 익은 논을 바라보며 풍경에 매달린 풍경을 올려다보는 아이들", "논과 들을 바라보며 잠시 멈추는 들멍·어싱"),
            ("detail-healing-program-9.jpg", 860, 567, "허브밭에서 허브를 직접 따 보는 원예체험 참가자", "허브를 따고 만지는 원예체험 — 계절에 따라 달라집니다"),
        ],
        "body": [
            ("detail-healing-program-3.jpg", 860, 645, "강의실에서 들이좋아 치유힐링 프로그램 이야기를 듣는 어르신들", "프로그램은 인사와 안내로 시작해 몸과 마음을 천천히 풉니다"),
            ("detail-healing-program-8.jpg", 860, 644, "나무토막 위에서 장수풍뎅이를 손으로 만져 보는 아이들", "곤충을 직접 만지며 감각을 깨우는 곤충치유"),
        ],
        "extras": [
            ("detail-healing-program-4.jpg", 860, 387, "싱잉볼을 앞에 두고 촬영한 들이좋아 치유힐링 프로그램 참가자들", "복지·요양 단체와 함께하는 치유힐링"),
            ("detail-healing-program-5.jpg", 860, 387, "논과 들을 따라 놓인 산책로를 걷는 들멍·어싱 시간", "들멍·논멍으로 천천히 걷는 생태농장 누리기"),
        ],
    },
    "eco-education-1": {
        "spec_line": "2시간 · 5명 이상 단체 · 1인 20,000원",
        "gallery": [
            ("detail-eco-education-1-1.jpg", 860, 774, "아이들이 참나무 발효톱밥을 채워 곤충 유충 사육상자를 만드는 생태전환교육 1", "발효톱밥과 먹이를 채우는 유충 사육상자 만들기"),
            ("detail-eco-education-1-10.jpg", 860, 571, "참나무 발효톱밥 속에서 살아 움직이는 흰점박이꽃무지 유충(꽃벵이) 실물 클로즈업", "상자에 들이는 유충은 참나무 발효톱밥 속에서 이렇게 살아 있습니다"),
            ("detail-eco-education-1-6.jpg", 860, 644, "나무토막 위의 장수풍뎅이를 손끝으로 살며시 만져 보는 오감 곤충체험", "살아 있는 곤충을 손으로 만지는 오감 곤충체험"),
            ("detail-eco-education-1-9.jpg", 860, 483, "손바닥 위에 장수풍뎅이 유충을 올려 보고 관찰하는 모습", "유충의 몸 구조와 움직임을 눈으로 확인합니다"),
            ("detail-eco-education-1-7.jpg", 860, 483, "모래놀이터에서 삽과 모래틀을 가지고 노는 아이들", "체험 뒤 모래놀이로 한 번 더 놀아 봅니다"),
            ("detail-eco-education-1-5.jpg", 860, 644, "토마스 기차를 타고 농장을 도는 아이들", "토마스 기차를 타고 농장을 한 바퀴"),
        ],
        "body": [
            ("detail-eco-education-1-2.jpg", 860, 645, "유충 사육상자 안에서 장수풍뎅이 유충을 확인하는 모습", "채운 사육상자에 유충을 들이고 집으로 가져갑니다"),
            ("detail-eco-education-1-4.jpg", 860, 860, "텃밭에 물을 주는 아이들의 단에 물주기 체험", "단에 물주기 — 작은 손으로 직접 돌봅니다"),
        ],
        "extras": [
            ("detail-eco-education-1-3.jpg", 860, 645, "생태퇴비장 앞에서 곤충과 흙을 살펴보는 생태농장 탐방", "곤충생태사육장과 생태퇴비장을 둘러보는 탐방"),
            ("detail-eco-education-1-8.jpg", 860, 492, "꽃밭 사이 길을 걸으며 식물을 살펴보는 아이들", "꽃과 풀이 자라는 길을 따라 걷는 생태농장"),
        ],
    },
    "eco-education-2": {
        "spec_line": "2시간 · 5명 이상 단체 · 1인 20,000원",
        "gallery": [
            ("detail-eco-education-2-1.jpg", 860, 860, "굼벵이 분변토로 만든 반려화분에 이름표를 꽂은 허브 화분", "굼벵이 분변토에 심은 나만의 반려화분"),
            ("detail-eco-education-2-2.jpg", 860, 645, "강의실에서 굼벵이 분변토 반려화분을 만드는 원예체험 수업", "2023년 농촌진흥청 경진대회 최우수상 프로그램"),
            ("detail-eco-education-2-6.jpg", 860, 483, "손바닥에 굼벵이 유충을 올려 보는 아이", "분변토를 만드는 굼벵이를 손으로 먼저 만나 봅니다"),
            ("detail-eco-education-2-9.jpg", 860, 483, "덩굴 그늘 아래 나무 의자에 앉아 쉬는 아이들", "그늘에서 잠시 쉬어 가는 농막 시간"),
            ("detail-eco-education-2-8.jpg", 860, 644, "토마스농장 기차 앞에서 손을 흔드는 아이들과 선생님", "토마스 기차를 타고 농장을 도는 시간"),
        ],
        "body": [
            ("detail-eco-education-2-3.jpg", 860, 483, "야외 생태곤충사육장을 탐방하는 아이들과 학부모", "야외 생태곤충사육장 탐방"),
            ("detail-eco-education-2-5.jpg", 860, 483, "체험 농장 사이 길을 걷는 아이들", "심는 식물은 계절에 따라 달라집니다"),
        ],
        "extras": [
            ("detail-eco-education-2-4.jpg", 860, 483, "모래놀이로 흙과 친해지는 생태농장 즐기기", "모래놀이와 농막 즐기기로 이어지는 시간"),
            ("detail-eco-education-2-7.jpg", 860, 484, "하우스와 텃밭이 이어진 토마스농장의 야외 공간", "하우스와 텃밭, 꽃밭이 이어진 생태농장"),
        ],
    },
    "eco-education-3": {
        "spec_line": "2시간 · 5명 이상 단체 · 1인 40,000원",
        "gallery": [
            ("detail-eco-education-3-1.jpg", 860, 860, "장수풍뎅이 성충 사육상자 완성품 — 통나무와 흙, 곤충이 들어 있다", "성충이 살 사육상자를 직접 꾸며 완성합니다"),
            ("detail-eco-education-3-2.jpg", 860, 860, "성충 사육상자 만들기 키트 구성 — 사육통, 발효톱밥, 먹이, 장수풍뎅이", "사육통과 발효톱밥, 먹이가 함께 준비됩니다"),
            ("detail-eco-education-3-3.jpg", 699, 699, "장갑을 끼고 사육상자에 발효톱밥을 채우는 성충 사육상자 만들기", "계절에 따라 장수풍뎅이·넓적사슴벌레로 만듭니다"),
            ("detail-eco-education-3-6.jpg", 860, 483, "노란 티셔츠를 입은 아이들이 손에 곤충을 올려 보이며 웃고 있다", "만든 상자에 들어갈 곤충을 손으로 만져 봅니다"),
            ("detail-eco-education-3-7.jpg", 860, 644, "토마스농장 기차 앞에서 아이들과 함께 사진을 찍는 시간", "체험을 마치고 기차 앞에서 한 장"),
        ],
        "body": [
            ("detail-eco-education-3-4.jpg", 860, 483, "생태농장 길을 따라 걸으며 곤충을 관찰하는 아이들", "생태농장 탐방에서 곤충을 찾아봅니다"),
            ("detail-eco-education-3-5.jpg", 860, 645, "강의실에서 곤충 한살이를 배우는 생태전환교육 3 수업", "알에서 성충까지 한살이를 이야기로 풀어 봅니다"),
        ],
        "extras": [
            ("detail-eco-education-3-8.jpg", 860, 645, "생태퇴비장 앞에서 설명을 듣는 아이들과 학부모", "생태퇴비장에서 흙이 되는 과정을 봅니다"),
            ("detail-eco-education-3-9.jpg", 860, 644, "나무토막 위에서 장수풍뎅이를 관찰하는 손길", "성충의 집게와 다리를 가까이에서 관찰합니다"),
        ],
    },
    "hwan-gift-set": {
        "spec_line": "2g × 30포 × 3통 · 무료배송",
        "gallery": [
            ("detail-hwan-gift-set-1.jpg", 860, 587, "굼벵이환 선물세트 2g×30포 3통 구성 — 노란 박스 세 통과 스틱환, 토마스농장", "2g×30포 3통을 선물 포장으로 묶은 세트"),
            ("detail-hwan-gift-set-2.jpg", 860, 860, "국산 꽃벵이환 알갱이를 담은 사발", "국내산 꽃벵이 95%로 만든 환 알갱이"),
            ("detail-hwan-gift-set-3.jpg", 860, 687, "사천시농산물종합가공센터 앞에서 굼벵이환 제품을 든 토마스농장 대표 부부", "사천시농산물종합가공센터에서 만드는 '깐깐한농부'"),
            ("detail-hwan-gift-set-6.jpg", 860, 860, "노란 꽃벵이환 스틱 두 포와 물잔을 나무 상 위에 놓은 모습", "한 포씩 뜯어 먹는 2g 스틱 포장"),
            ("detail-hwan-gift-set-7.jpg", 860, 456, "선물세트 상자와 물병, 유리잔, 환 사발을 차려 놓은 식탁", "물과 함께 하루 1~2회, 1회 1포"),
        ],
        "body": [
            ("detail-hwan-gift-set-4.jpg", 860, 484, "참나무 발효톱밥 사육장에서 굼벵이를 기르는 토마스농장 농장주", "참나무 발효톱밥과 제철 과일로 기르는 국내산 꽃벵이"),
            ("detail-hwan-gift-set-8.jpg", 860, 484, "나무 국자로 꽃벵이환을 떠 올린 사발과 스틱 두 포", "국내산 흰점박이꽃무지유충 95%에 국산 찹쌀풀 5%"),
        ],
        "extras": [
            ("detail-hwan-gift-set-5.jpg", 860, 706, "위생복을 입고 굼벵이환 제품을 확인하는 가공센터 작업자", "저온 건조 후 3통을 지퍼백에 개별 밀봉해 보냅니다"),
            ("detail-hwan-gift-set-9.jpg", 860, 483, "택배 상자를 열어 본 굼벵이환 선물세트 — 에어캡 완충 포장", "에어캡으로 완충해 안전하게 보냅니다"),
        ],
    },
    "hwan-1box": {
        "spec_line": "2g × 30포 1통 · 무료배송",
        "gallery": [
            ("detail-hwan-1box-1.jpg", 860, 494, "굼벵이환 1통 2g×30포 구성 — 노란 박스와 스틱환, 토마스농장", "2g×30포 한 통, 처음 시작하기 좋은 구성"),
            ("detail-hwan-1box-2.jpg", 860, 860, "굼벵이환 스틱 2g 포장 두 개", "한 포씩 뜯어 먹는 2g 스틱 포장"),
            ("detail-hwan-1box-6.jpg", 860, 860, "나무 국자로 꽃벵이환 알갱이를 떠 올린 사발", "국내산 꽃벵이 95%로 만든 환 알갱이"),
            ("detail-hwan-1box-3.jpg", 860, 573, "굼벵이환 1통과 찻잔을 함께 놓은 제품 사진", "물과 함께 하루 1~2회, 1회 1포"),
            ("detail-hwan-1box-7.jpg", 860, 687, "사천시농산물종합가공센터 앞에서 제품을 든 토마스농장 대표 부부", "사천시농산물종합가공센터에서 만드는 '깐깐한농부'"),
        ],
        "body": [
            ("detail-hwan-1box-4.jpg", 860, 484, "사발에 담긴 꽃벵이환 알갱이와 제품 스틱", "국내산 흰점박이꽃무지유충 95%에 찹쌀풀 5%"),
            ("detail-hwan-1box-8.jpg", 860, 860, "토마스농장 표지판 앞에서 손에 곤충을 올려 보인 대표 부부", "원료가 되는 꽃벵이는 토마스농장이 직접 기릅니다"),
        ],
        "extras": [
            ("detail-hwan-1box-5.jpg", 860, 484, "참나무 발효톱밥 사육장에서 굼벵이를 기르는 토마스농장", "참나무 발효톱밥으로 기르는 국산 꽃벵이"),
            ("detail-hwan-1box-9.jpg", 860, 483, "테이프로 밀봉한 택배 상자", "개별 밀봉 후 완충 포장해 출고합니다"),
        ],
    },
    "dried-gunjaengi-100g": {
        "spec_line": "33g × 3통 (100g) · 무료배송",
        "gallery": [
            ("detail-dried-gunjaengi-100g-1.jpg", 860, 776, "건조 굼벵이를 담은 그릇과 '토마스 굼벵이' 병을 나무 도마에 놓은 모습", "굼벵이 100%를 저온 순환 건조한 '토마스 굼벵이'"),
            ("detail-dried-gunjaengi-100g-2.jpg", 860, 860, "갈아 놓은 굼벵이 가루와 건조 굼벵이, 제품 병", "믹서로 갈아 물·요거트·죽에 넣어 먹을 수 있습니다"),
            ("detail-dried-gunjaengi-100g-3.jpg", 649, 404, "바삭하게 건조된 국산 굼벵이 알맹이", "새우보다 고소한 풍미와 바삭한 식감"),
            ("detail-dried-gunjaengi-100g-6.jpg", 860, 449, "들판을 배경으로 손바닥에 올린 '토마스 굼벵이' 병", "들에서 자란 먹이로 기른 국산 굼벵이"),
            ("detail-dried-gunjaengi-100g-7.jpg", 766, 359, "같은 라벨의 '토마스 굼벵이' 병 세 통", "33g씩 세 통으로 나누어 담았습니다"),
        ],
        "body": [
            ("detail-dried-gunjaengi-100g-4.jpg", 773, 516, "위생복을 입고 건조 굼벵이를 살피는 토마스농장 대표 부부", "출고 전 중량과 상태를 한 번 더 검수합니다"),
            ("detail-dried-gunjaengi-100g-8.jpg", 860, 449, "쟁반에 담긴 건조 굼벵이와 제품 병", "가공 전 4일 절식하고 씻어서 건조합니다"),
        ],
        "extras": [
            ("detail-dried-gunjaengi-100g-5.jpg", 860, 483, "사육 선반에서 굼벵이 사육통을 살피는 모습", "참나무 발효톱밥과 제철 과일로 기릅니다"),
            ("detail-dried-gunjaengi-100g-9.jpg", 773, 366, "건조기 앞에서 건조 중인 굼벵이를 살피는 대표", "저온 순환 건조로 단백질과 미네랄 손실을 줄입니다"),
        ],
    },
}


def detail_href(prefix, slug):
    """스토어 목록(prefix '../')과 홈(prefix '')에서 상세 페이지 상대 경로."""
    return ("./" + slug + "/") if prefix == "../" else ("store/" + slug + "/")


def price_block(p, big=False):
    cls = "pd-price" if big else "price"
    html = f'<p class="{cls}"><strong>{won(p["price"])}</strong><span class="unit">원</span>'
    if p.get("was"):
        html += f'<span class="was">{won(p["was"])}원</span><span class="disc">{p["disc"]}% 할인</span>'
    html += "</p>"
    return html


def product_breadcrumb(name):
    return f"""      <ol class="breadcrumb">
        <li><a href="../../">홈</a></li>
        <li><a href="../">스토어·상품</a></li>
        <li aria-current="page">{name}</li>
      </ol>"""


def product_breadcrumb_ld(name, path):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": SITE + path + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "스토어·상품", "item": SITE + "/store/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": SITE + path},
        ],
    }


def build_product_page(p):
    d = DETAILS[p["id"]]
    slug = d["slug"]
    path = "/store/" + slug + "/"
    is_prog = p["group"] == "program"
    buy_label = "예약하기" if is_prog else "구매하기"
    url = PRODUCT_BASE + p["id"]

    facts = "".join(f'<span class="pill">{ico(i)}{t}</span>' for i, t in d["facts"])
    points = "\n".join(f'            <li>{ico("check")}<span>{t}</span></li>' for t in d["points"])

    spec_rows = "\n".join(
        f'              <tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in d["spec"]
    )

    intro_h2, intro_paras = d["intro"]
    intro_html = "\n".join(f'        <p>{t}</p>' for t in intro_paras)

    steps_h2, steps_sub, steps_items, steps_note = d["steps"]
    steps_html = "\n".join(
        f"""        <div class="pd-step">
          <span class="pd-step-num" aria-hidden="true">{i + 1:02d}</span>
          <div><h3>{t}</h3><p>{body}</p></div>
        </div>"""
        for i, (t, body) in enumerate(steps_items)
    )

    cols_html = "\n".join(
        f"""        <div class="pd-card">
          <h3>{ico(icon_name)}{title}</h3>
          <ul>
{chr(10).join('            <li>' + it + '</li>' for it in items)}
          </ul>
        </div>"""
        for icon_name, title, items in d["cols"]
    )

    related = [x for x in PRODUCTS if not x["sold"] and x["id"] != p["id"]]
    related_html = "\n".join(
        f'        <a href="../{DETAILS[x["id"]]["slug"]}/">{x["name"]} {ico("arrow")}</a>' for x in related
    )

    rating_html = ""
    if p.get("rating"):
        rating_html = (
            f'          <p class="pd-rating"><span class="star">&#9733; {p["rating"]}</span>'
            f'<span>리뷰 {p["reviews"]}건 · 네이버 스마트스토어 기준</span></p>'
        )

    badge = ""
    if p.get("badge"):
        badge = f'<span class="product-badge">{p["badge"]}</span>'

    cta_lead = "체험을 예약하시려면" if is_prog else "구매하시려면"
    cta_unit = "결제 후 전화로 날짜와 프로그램을 확정합니다." if is_prog else "가격·재고·배송비는 스마트스토어 상품 페이지가 기준입니다."
    cta_group_note = f'\n          <p class="cta-note">{GROUP_NOTE}</p>' if is_prog else ""

    photos = PHOTOS[slug]
    slides = "\n".join(
        f"""          <figure class="pd-slide" data-caption="{cap}">
            <img src="../../assets/{img}" width="{w}" height="{h}" alt="{alt}" loading="{'eager' if i == 0 else 'lazy'}"{' fetchpriority="high"' if i == 0 else ''} decoding="async">
          </figure>"""
        for i, (img, w, h, alt, cap) in enumerate(photos["gallery"])
    )
    dots = "\n".join(
        '            <button class="pd-dot{cls}" type="button" aria-label="{n}번 사진"{cur}></button>'.format(
            cls=" is-active" if i == 0 else "",
            n=i + 1,
            cur=' aria-current="true"' if i == 0 else "",
        )
        for i in range(len(photos["gallery"]))
    )
    first_caption = photos["gallery"][0][4]

    body_figs = []
    for img, w, h, alt, cap in photos["body"]:
        body_figs.append(
            f"""      <figure class="pd-figure">
        <img src="../../assets/{img}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">
        <figcaption>{cap}</figcaption>
      </figure>"""
        )
    body_fig_intro = body_figs[0] if body_figs else ""
    body_fig_steps = body_figs[1] if len(body_figs) > 1 else ""

    extras_items = "\n".join(
        f'          <figure><img src="../../assets/{img}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
        for img, w, h, alt, cap in photos.get("extras", [])
    )
    extras_html = f'      <div class="pd-photos">\n{extras_items}\n      </div>' if extras_items else ""

    story_kicker, story_h2, story_paras = d["story"]
    story_para_html = "\n".join(f'          <p>{t}</p>' for t in story_paras)
    story_html = f"""  <section class="section section--cream">
    <div class="wrap split">
      <div>
        <p class="eyebrow">{story_kicker}</p>
        <h2>{story_h2}</h2>
        <div class="prose" style="margin-top:20px;">
{story_para_html}
        </div>
      </div>
{body_fig_steps}
    </div>
  </section>"""

    steps_kicker = d.get("steps_kicker") or ("HOW IT GOES" if is_prog else "HOW TO TAKE")
    table_html = ""
    if d.get("table"):
        t_cap, t_rows = d["table"]
        t_body = "\n".join(
            f'              <tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in t_rows
        )
        table_html = f"""      <div class="section-head" style="margin-top:48px;">
        <h2>{t_cap}</h2>
      </div>
      <div class="table-wrap">
        <table class="spec">
          <tbody>
{t_body}
          </tbody>
        </table>
      </div>"""

    body = f"""<main id="main">
  <section class="pd-hero">
    <div class="wrap">
{product_breadcrumb(p["name"])}
      <div class="pd-grid">
        <div class="pd-media-col">
          <div class="pd-media pd-gallery" data-carousel aria-roledescription="캐러셀" aria-label="{p["name"]} 사진">
            <div class="pd-track" tabindex="0" role="group" aria-label="사진 {len(photos["gallery"])}장 — 좌우로 넘겨 보세요">
{slides}
            </div>
            <button class="pd-arrow pd-arrow--prev" type="button" aria-label="이전 사진">{ico('chevron')}</button>
            <button class="pd-arrow pd-arrow--next" type="button" aria-label="다음 사진">{ico('chevron')}</button>
            <div class="pd-dots">
{dots}
            </div>
          </div>
          <p class="pd-caption" data-caption>{first_caption}</p>
        </div>
        <div class="pd-info">
          <p class="eyebrow">{"EXPERIENCE" if is_prog else "THOMAS FARM STORE"}</p>
          {badge}
          <h1>{p["name"]}</h1>
          <p class="pd-answer">{d["answer"]}</p>
          <p class="pd-spec-line">{photos["spec_line"]}</p>
{price_block(p, big=True)}
          <div class="pd-cta">
            <a class="btn btn-primary btn-buy" href="{url}" target="_blank" rel="noopener">{ico('store')}네이버 스마트스토어에서 {buy_label} <span aria-hidden="true">&#8599;</span></a>
            <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
          </div>
{rating_html}
          <ul class="pd-points">
{points}
          </ul>
          <p class="pd-note">{cta_lead} 위 버튼을 눌러 스마트스토어 상품 페이지에서 진행해 주세요. {cta_unit}</p>
          <div class="pd-facts">
            {facts}
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--white" id="detail">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">{"ABOUT THE PROGRAM" if is_prog else "ABOUT THE PRODUCT"}</p>
        <h2>{intro_h2}</h2>
      </div>
      <div class="prose" style="margin-top:20px;">
{intro_html}
      </div>
{body_fig_intro}
    </div>
  </section>

{story_html}

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">{steps_kicker}</p>
        <h2>{steps_h2}</h2>
        <p>{steps_sub}</p>
      </div>
      <div class="pd-steps">
{steps_html}
      </div>
      <div class="note" style="margin-top:22px;">
        {ico('info')}
        <span>{steps_note}</span>
      </div>
{table_html}
{extras_html}
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">SPEC</p>
        <h2>한눈에 보는 상품 정보</h2>
        <p>2026년 12월 4일 네이버 스마트스토어 상품 페이지에서 확인한 내용입니다.</p>
      </div>
      <div class="table-wrap">
        <table class="spec">
          <caption class="sr-only">{p["name"]}의 구성, 원재료·함량, 규격, 이용 방법, 보관 방법, 가격</caption>
          <tbody>
{spec_rows}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="pd-cols">
{cols_html}
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FAQ</p>
        <h2>{p["name"]} 자주 묻는 질문</h2>
      </div>
{faq_html(d["faq"])}
    </div>
  </section>

  <section class="section section--tight">
    <div class="wrap">
      <div class="cta-band">
        <div class="cta-copy">
          <p class="eyebrow">{"RESERVE NOW" if is_prog else "ORDER NOW"}</p>
          <h2>{p["name"]}</h2>
          <p>{d["answer"]}</p>
        </div>
        <div class="cta-side">
          <div class="cta-actions">
            <a class="btn btn-gold" href="{url}" target="_blank" rel="noopener">{ico('store')}스마트스토어에서 {buy_label} <span aria-hidden="true">&#8599;</span></a>
            <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
            <a class="btn btn-ghost" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}톡톡 문의</a>
          </div>
          <p class="cta-note">{HOURS} · 사전 예약제</p>{cta_group_note}
        </div>
      </div>
      <div class="section-head" style="margin-top:44px;">
        <h2>다른 상품도 함께 보세요</h2>
        <p>토마스농장이 판매 중인 체험과 제품입니다.</p>
      </div>
      <div class="pd-related">
{related_html}
        <a href="../">{ico('store')}스토어·상품 전체 보기</a>
      </div>
    </div>
  </section>
</main>"""

    body += "\n" + CAROUSEL_JS

    offer_ld = {
        "@type": "Offer",
        "@id": SITE + path + "#offer",
        "url": url,
        "price": p["price"],
        "priceCurrency": "KRW",
        "availability": "https://schema.org/InStock",
        "itemCondition": "https://schema.org/NewCondition",
        "seller": {"@id": SITE + "/#organization"},
    }
    if not is_prog:
        offer_ld["shippingDetails"] = {
            "@type": "OfferShippingDetails",
            "shippingRate": {
                "@type": "MonetaryAmount",
                "value": 0,
                "currency": "KRW",
            },
            "shippingDestination": {
                "@type": "DefinedRegion",
                "addressCountry": "KR",
            },
        }
        offer_ld["hasMerchantReturnPolicy"] = {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "KR",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 7,
            "returnMethod": "https://schema.org/ReturnByMail",
            "returnFees": "https://schema.org/FreeReturn",
        }

    product_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "@id": SITE + path + "#product",
        "name": p["official"],
        "alternateName": p["name"],
        "description": d["answer"],
        "image": [SITE + "/assets/" + ph[0] for ph in photos["gallery"]],
        "url": SITE + path,
        "brand": {"@type": "Brand", "name": "토마스농장"},
        "category": "체험 프로그램" if is_prog else "식품 > 건강식품",
        "offers": offer_ld,
    }
    if is_prog:
        product_ld["additionalProperty"] = [
            {"@type": "PropertyValue", "name": "소요 시간", "value": "2시간"},
            {"@type": "PropertyValue", "name": "최소 인원", "value": "5명 이상 단체"},
            {"@type": "PropertyValue", "name": "장소", "value": ADDR},
        ]
    # Google 리뷰 스니펫 정책: 스마트스토어 평점을 페이지 자체 평가로 주장하는
    # AggregateRating은 구조화 데이터에 넣지 않는다(본문에 출처와 함께만 표기).

    webp = webpage(path, d["title"], d["desc"], "assets/" + p["img"])
    webp["breadcrumb"] = {"@id": SITE + path + "#breadcrumb"}

    ld = [
        ORG,
        webp,
        product_ld,
        faq_ld(d["faq"]),
        product_breadcrumb_ld(p["name"], path),
    ]
    return (
        d["title"],
        d["desc"],
        path,
        ld,
        head(d["title"], d["desc"], path, ld, "assets/" + p["img"], 2),
        header("../../", "store"),
        body,
    )


# ================================================================ CONTACT
def build_contact():
    title = "토마스농장 오시는 길·예약 문의 | 사천 용현 통양1길 221-67"
    desc = "토마스농장 오시는 길과 예약 문의. 주소 경상남도 사천시 용현면 통양1길 221-67, 운영시간 매일 09:00~18:00(사전 예약제), 전화 010-4234-5145·010-3465-5145, 이메일 sukmaria@hanmail.net·songtoma88@gmail.com. 네이버지도·카카오맵 길찾기와 자주 묻는 질문."
    path = "/contact/"

    body = f"""<main id="main">
{page_hero("farm-strip.jpg", "논과 밭 사이 길을 따라 하우스와 교육 건물이 이어진 토마스농장 항공 사진", 1800, 1012, "오시는 길", "CONTACT &amp; DIRECTIONS", "사천 용현, 토마스농장으로 오시는 길", "경상남도 사천시 용현면 통양1길 221-67. 체험과 치유 프로그램은 사전 예약제로 운영되니, 방문 전에 날짜와 인원을 알려 주세요.", [("clock", HOURS), ("phone", TEL + " · " + TEL2), ("pin", "경남 사천시 용현면")], caption="논과 밭 사이 길을 따라 농장으로 들어옵니다")}

{quickbar([
    ("pin", "주소", "경남 사천시 용현면 통양1길 221-67"),
    ("clock", "운영", "매일 09:00~18:00 · 사전 예약제"),
    ("phone", "전화", "010-4234-5145 · 010-3465-5145"),
    ("calendar", "예약", "스마트스토어 결제 후 날짜·인원 협의"),
])}

  <section class="section">
    <div class="wrap contact-grid">
      <div class="info-card">
        <h2>연락처와 운영 안내</h2>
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
              <span class="dd"><a href="{TEL_LINK}">{TEL}</a> · <a href="{TEL2_LINK}">{TEL2}</a><span class="sub">예약·프로그램 문의</span></span>
            </div>
          </li>
          <li>
            <span class="ico" aria-hidden="true">{ico('mail')}</span>
            <div>
              <span class="dt">이메일</span>
              <span class="dd"><a href="mailto:{EMAIL}">{EMAIL}</a> <span class="who">{EMAIL_NAME}</span><span class="sub">보조: <a href="mailto:{EMAIL2}">{EMAIL2}</a> <span class="who">{EMAIL2_NAME}</span></span></span>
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
          <div class="map-head">
            <strong>토마스농장</strong>
            <span>경남 사천시 용현면 통양1길 221-67</span>
          </div>
          <iframe class="map-embed" src="{OSM_EMBED}" title="토마스농장 위치 지도 (OpenStreetMap)" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
          <div class="map-actions">
            <a class="btn btn-primary" href="{NAVER_MAP}" target="_blank" rel="noopener">{ico('pin')}네이버지도 길찾기</a>
            <a class="btn btn-ghost" href="{KAKAO_MAP}" target="_blank" rel="noopener">{ico('pin')}카카오맵</a>
          </div>
        </div>
        <div class="note" style="margin-top:18px;">
          {ico('info')}
          <span>지도는 OpenStreetMap 기준입니다. 실제 길 안내는 네이버지도·카카오맵에서 ‘토마스농장’ 또는 ‘{ADDR}’로 검색해 주세요.</span>
        </div>
        <div class="btn-row">
          <a class="btn btn-ghost" href="{GOOGLE_MAP}" target="_blank" rel="noopener">{ico('globe')}구글지도에서 보기</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">GROUP BOOKING</p>
        <h2>단체·학교 예약은 이렇게 문의하세요</h2>
        <p>아래 내용을 알려 주시면 일정과 프로그램을 맞춰 안내해 드립니다.</p>
      </div>
      <div class="info-grid">
        <div class="mini-card">
          <span class="mini-num">1</span>
          <h3>방문 날짜와 시간</h3>
          <p>희망하시는 날짜와 도착 시간을 알려 주세요. 운영 시간은 매일 09:00~18:00입니다.</p>
        </div>
        <div class="mini-card">
          <span class="mini-num">2</span>
          <h3>인원과 대상</h3>
          <p>인원과 연령(유아·초등·성인·어르신), 단체 성격(학교·기관·복지·장애인 단체)을 알려 주세요.</p>
        </div>
        <div class="mini-card">
          <span class="mini-num">3</span>
          <h3>원하는 프로그램</h3>
          <p>곤충체험, 사육상자·반려화분 만들기, 생태텃밭, 들이좋아 치유힐링 중에서 고르시면 됩니다.</p>
        </div>
      </div>
      <div class="note" style="margin-top:26px;">
        {ico('info')}
        <span>{INSTITUTION_TEXT} {INSTITUTION_NOTE}</span>
      </div>
      <div class="btn-row">
        <a class="btn btn-primary" href="{TALK}" target="_blank" rel="noopener">{ico('chat')}톡톡으로 단체 문의</a>
        <a class="btn btn-ghost" href="{TEL_LINK}">{ico('phone')}{TEL}</a>
        <a class="btn btn-ghost" href="{TEL2_LINK}">{ico('phone')}{TEL2}</a>
        <a class="btn btn-ghost" href="../programs/">프로그램·가격 보기 {ico('arrow')}</a>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">FAQ</p>
        <h2>자주 묻는 질문</h2>
        <p>방문 전에 자주 확인하시는 내용을 모았습니다.</p>
      </div>
{faq_html(FAQ_CONTACT)}
    </div>
  </section>
</main>

{CTA}"""

    ld = [
        ORG,
        webpage(path, title, desc, "assets/og-image.jpg"),
        faq_ld(FAQ_CONTACT),
        breadcrumb_ld("오시는 길", path),
    ]
    return title, desc, path, ld, head(title, desc, path, ld, "assets/og-image.jpg", 1), header("../", "contact"), body


# ================================================================ write
FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="16" fill="#1E4535"/>
  <g fill="none" stroke="#F0E3CB" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M32 52V30"/>
    <path d="M32 34c0-9-7-13-15-13 0 9 7 13 15 13z"/>
    <path d="M32 40c0-9 7-13 15-13 0 9-7 13-15 13z"/>
  </g>
</svg>
"""

PRODUCT_URLS = "".join(
    f"""  <url>
    <loc>{SITE}/store/{DETAILS[p["id"]]["slug"]}/</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
"""
    for p in PRODUCTS
    if not p.get("sold") and p["id"] in DETAILS
)

SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{site}/</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>{site}/programs/</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>{site}/store/</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>{site}/about/</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>{site}/contact/</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
{product_urls}</urlset>
""".format(site=SITE, product_urls=PRODUCT_URLS)

ROBOTS = """User-agent: *
Allow: /
Disallow: /docs/

Sitemap: {site}/sitemap.xml
""".format(site=SITE)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", os.path.relpath(full, ROOT), len(content))


def main():
    pages = {
        "index.html": build_home(),
        "about/index.html": build_about(),
        "programs/index.html": build_programs(),
        "store/index.html": build_store(),
        "contact/index.html": build_contact(),
    }
    for p in PRODUCTS:
        if p.get("sold") or p["id"] not in DETAILS:
            continue
        slug = DETAILS[p["id"]]["slug"]
        pages["store/" + slug + "/index.html"] = build_product_page(p)
    for path, (title, desc, urlpath, ld, head_html, header_html, body_html) in pages.items():
        depth = path.count("/")
        prefix = "../" * depth
        html = head_html + header_html + body_html + footer(prefix)
        write(path, html)
    write("assets/favicon.svg", FAVICON)
    write("sitemap.xml", SITEMAP)
    write("robots.txt", ROBOTS)


if __name__ == "__main__":
    main()
