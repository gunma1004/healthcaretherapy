import os
import json
from urllib.parse import quote
from datetime import datetime

SITE_NAME = "건사테라피"
DOMAIN = "https://healthcaretherapy.pages.dev"
OUTPUT_DIR = "dist"
THEME_COLOR = "#1E4D3B"
ACCENT_COLOR = "#B8860B"

SHOPS = [
    {"id": 1, "name": "퀸즈홈테라피", "phone": "0507-1280-3296", "tag": "프리미엄 홈케어 · 24시"},
    {"id": 2, "name": "한국미인테라피", "phone": "0507-1280-3140", "tag": "한국인 관리사 · 신속 방문"},
    {"id": 3, "name": "오늘밤테라피", "phone": "0507-1280-3199", "tag": "야간·새벽 예약 · 전지역"},
    {"id": 4, "name": "주주테라피", "phone": "0507-1280-3197", "tag": "스웨디시·아로마 맞춤"},
    {"id": 5, "name": "기쁨테라피", "phone": "0507-1280-3183", "tag": "친절 상담 · 추가요금 없음"},
    {"id": 6, "name": "미인클럽테라피", "phone": "0507-1280-3180", "tag": "1:1 전담 케어 · 자택/숙소"},
]

REGIONS = {
    "서울": [
        "강남구", "서초구", "송파구", "강동구", "영등포구", "마포구",
        "용산구", "종로구", "중구", "동대문구", "광진구", "성동구",
        "동작구", "관악구", "강서구", "양천구", "구로구", "은평구", "노원구"
    ],
    "경기": [
        "수원시 영통구", "수원시 팔달구", "성남시 분당구", "용인시 수지구",
        "화성시", "안양시 동안구", "부천시", "안산시 단원구", "안산시 상록구",
        "김포시", "광명시", "구리시", "남양주시", "광주시", "동두천시", "안성시", "고양시 일산동구"
    ],
    "인천": [
        "남동구", "부평구", "미추홀구", "연수구", "서구", "계양구", "중구", "옹진군"
    ]
}

COURSES = [
    {"name": "아로마 힐링 60분", "price": "120000", "desc": "전신 아로마 오일 릴렉싱 및 피로 회복"},
    {"name": "스웨디시 감성 90분", "price": "150000", "desc": "부드러운 림프 순환 및 집중 근육 이완"},
    {"name": "스웨디시+딥티슈 120분", "price": "180000", "desc": "심부 근육 케어와 전신 풀코스 관리"},
]

FAQS = [
    ("건사테라피는 누가 이용할 수 있나요?", "서울·경기·인천 전지역 실내 공간이 확보된 곳이라면 남녀 누구나 이용 가능합니다."),
    ("방문 전 확인 절차가 있나요?", "예약 확정 시 담당 매니저 안내와 도착 예정 시각을 문자로 먼저 발송해 드립니다."),
    ("표기된 요금 외에 추가 비용이 발생하나요?", "60분 120,000원, 90분 150,000원, 120분 180,000원 정찰제이며 심야·거리·주차비를 별도로 청구하지 않습니다."),
    ("제휴 업체 전화 연결은 어떻게 되나요?", "원하시는 제휴 업체의 0507 안심번호를 선택하시면 해당 지역 상담실로 연결됩니다.")
]

CSS_CONTENT = f"""
:root {{
  --primary: {THEME_COLOR};
  --primary-dark: #143629;
  --accent: {ACCENT_COLOR};
  --bg: #F6F8F7;
  --card: #FFFFFF;
  --text: #1B2420;
  --muted: #5A6862;
  --border: #E1E7E4;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
  word-break: keep-all;
}}
a {{ color: inherit; text-decoration: none; }}
.container {{ max-width: 1120px; margin: 0 auto; padding: 0 20px; }}
header {{ background: #fff; border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 100; }}
.nav-wrap {{ display: flex; align-items: center; justify-content: space-between; height: 66px; gap: 16px; }}
.logo {{ display: flex; align-items: center; gap: 10px; font-size: 1.25rem; font-weight: 800; color: var(--primary); }}
.nav-links {{ display: flex; gap: 18px; font-weight: 600; font-size: 0.95rem; overflow-x: auto; }}
.nav-links a:hover {{ color: var(--primary); }}
.cta-top {{ background: var(--primary); color: #fff; padding: 9px 16px; border-radius: 8px; font-weight: 700; font-size: 0.9rem; white-space: nowrap; }}
.hero {{ background: linear-gradient(135deg, var(--primary-dark) 0%, var(--primary) 65%, #2D6A4F 100%); color: #fff; padding: 64px 0 56px; }}
.hero-badge {{ display: inline-block; background: rgba(255,255,255,0.16); padding: 5px 12px; border-radius: 99px; font-size: 0.85rem; font-weight: 600; margin-bottom: 14px; }}
.hero h1 {{ font-size: clamp(1.75rem, 4vw, 2.5rem); font-weight: 800; line-height: 1.3; margin-bottom: 14px; }}
.hero p {{ font-size: 1.05rem; opacity: 0.92; max-width: 640px; }}
section {{ padding: 48px 0; }}
.sec-head {{ margin-bottom: 24px; }}
.sec-head h2 {{ font-size: 1.5rem; font-weight: 800; color: var(--text); margin-bottom: 6px; }}
.sec-head p {{ color: var(--muted); font-size: 0.95rem; }}
.shop-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 18px; }}
.shop-card {{ background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 22px; box-shadow: 0 2px 8px rgba(0,0,0,0.03); display: flex; flex-direction: column; justify-content: space-between; gap: 14px; }}
.shop-top {{ display: flex; justify-content: space-between; align-items: center; }}
.shop-num {{ background: #E8F1ED; color: var(--primary); font-weight: 800; font-size: 0.8rem; padding: 4px 10px; border-radius: 6px; }}
.shop-tag {{ font-size: 0.82rem; color: var(--muted); font-weight: 600; }}
.shop-name {{ font-size: 1.3rem; font-weight: 800; margin-top: 6px; }}
.shop-desc {{ font-size: 0.92rem; color: var(--muted); }}
.call-btn {{ display: flex; align-items: center; justify-content: center; gap: 8px; background: var(--primary); color: #fff; font-weight: 700; padding: 13px; border-radius: 10px; font-size: 1.02rem; }}
.call-btn:hover {{ background: var(--primary-dark); }}
.region-box {{ background: #fff; border: 1px solid var(--border); border-radius: 14px; padding: 24px; }}
.region-group {{ margin-bottom: 20px; }}
.region-group:last-child {{ margin-bottom: 0; }}
.region-group h3 {{ font-size: 1.1rem; font-weight: 700; margin-bottom: 10px; color: var(--primary); }}
.chip-wrap {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.chip {{ background: var(--bg); border: 1px solid var(--border); padding: 7px 14px; border-radius: 8px; font-size: 0.9rem; font-weight: 600; }}
.chip:hover {{ border-color: var(--primary); color: var(--primary); background: #EDF5F1; }}
.course-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }}
.course-card {{ background: #fff; border: 1px solid var(--border); border-radius: 12px; padding: 22px; }}
.course-price {{ font-size: 1.4rem; font-weight: 800; color: var(--primary); margin: 8px 0; }}
.faq-list {{ display: flex; flex-direction: column; gap: 12px; }}
.faq-item {{ background: #fff; border: 1px solid var(--border); border-radius: 12px; padding: 18px 22px; }}
.faq-item h3 {{ font-size: 1.05rem; font-weight: 700; margin-bottom: 6px; }}
.faq-item p {{ color: var(--muted); font-size: 0.95rem; }}
.breadcrumb {{ font-size: 0.88rem; color: var(--muted); padding: 16px 0 0; }}
.breadcrumb a {{ text-decoration: underline; }}
footer {{ background: #14221C; color: #B8C4BE; padding: 40px 0; font-size: 0.88rem; margin-top: 40px; }}
footer strong {{ color: #fff; }}
"""


def encode_path(segs):
    if not segs:
        return "/"
    return "/" + "/".join(quote(s) for s in segs) + "/"


def build_json_ld(page_url, page_title, page_desc, area_name="서울·경기·인천", breadcrumbs=None):
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page_title,
            "description": page_desc,
            "url": page_url,
            "inLanguage": "ko",
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": DOMAIN}
        },
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "name": SITE_NAME,
                    "url": DOMAIN,
                    "inLanguage": "ko",
                    "description": page_desc
                },
                {
                    "@type": "Organization",
                    "name": SITE_NAME,
                    "url": DOMAIN,
                    "logo": f"{DOMAIN}/img/og.png",
                    "telephone": SHOPS[0]["phone"],
                    "areaServed": area_name
                }
            ]
        },
        {
            "@context": "https://schema.org",
            "@type": "HealthAndBeautyBusiness",
            "name": f"{SITE_NAME} ({area_name})",
            "url": page_url,
            "telephone": SHOPS[0]["phone"],
            "priceRange": "120000-180000",
            "image": f"{DOMAIN}/img/og.png",
            "address": {
                "@type": "PostalAddress",
                "addressCountry": "KR",
                "addressRegion": area_name
            },
            "areaServed": area_name,
            "openingHours": "Mo-Su 00:00-24:00",
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "테라피 코스 안내",
                "itemListElement": [
                    {
                        "@type": "Offer",
                        "name": c["name"],
                        "price": c["price"],
                        "priceCurrency": "KRW"
                    } for c in COURSES
                ]
            }
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{area_name} 제휴 테라피 업체 목록",
            "numberOfItems": len(SHOPS),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "item": {
                        "@type": "HealthAndBeautyBusiness",
                        "name": s["name"],
                        "telephone": s["phone"],
                        "areaServed": area_name,
                        "priceRange": "120000-180000",
                        "url": page_url
                    }
                } for i, s in enumerate(SHOPS)
            ]
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}
                } for q, a in FAQS
            ]
        }
    ]

    if breadcrumbs:
        schemas.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": name,
                    "item": url
                } for idx, (name, url) in enumerate(breadcrumbs)
            ]
        })

    return "\n".join(
        f'<script type="application/ld+json">{json.dumps(sc, ensure_ascii=False)}</script>'
        for sc in schemas
    )


def render_shops_html(area_label):
    cards = []
    for s in SHOPS:
        tel_clean = s["phone"].replace("-", "")
        cards.append(f"""
        <article class="shop-card">
          <div>
            <div class="shop-top">
              <span class="shop-num">제휴 {s['id']}호점</span>
              <span class="shop-tag">{s['tag']}</span>
            </div>
            <h3 class="shop-name">{s['name']}</h3>
            <p class="shop-desc">{area_label} 전지역 신속 방문 · 스웨디시/아로마/타이 맞춤 케어</p>
          </div>
          <a class="call-btn" href="tel:{tel_clean}">📞 {s['phone']} 바로연결</a>
        </article>
        """)
    return "\n".join(cards)


def render_regions_html():
    blocks = []
    for sido, gus in REGIONS.items():
        chips = "".join(f'<a class="chip" href="{encode_path([sido, gu])}">{gu}</a>' for gu in gus)
        blocks.append(f"""
        <div class="region-group">
          <h3><a href="{encode_path([sido])}">{sido} 전체보기 →</a></h3>
          <div class="chip-wrap">{chips}</div>
        </div>
        """)
    return "\n".join(blocks)


def render_page(segs, title, desc, keywords, h1_text, hero_sub, area_name="서울·경기·인천", breadcrumbs=None):
    url_path = encode_path(segs)
    canonical = f"{DOMAIN}{url_path}"
    ld_json = build_json_ld(canonical, title, desc, area_name, breadcrumbs)

    breadcrumb_html = ""
    if breadcrumbs:
        items = [
            f'<a href="{u}">{n}</a>' if i < len(breadcrumbs) - 1 else f'<span>{n}</span>'
            for i, (n, u) in enumerate(breadcrumbs)
        ]
        breadcrumb_html = f'<div class="container"><nav class="breadcrumb" aria-label="현재 위치">{" &gt; ".join(items)}</nav></div>'

    courses_html = "\n".join(
        f'<div class="course-card"><h3>{c["name"]}</h3><div class="course-price">{int(c["price"]):,}원</div><p>{c["desc"]}</p></div>'
        for c in COURSES
    )
    faq_html = "\n".join(
        f'<div class="faq-item"><h3>Q. {q}</h3><p>{a}</p></div>'
        for q, a in FAQS
    )

    html = f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="{THEME_COLOR}">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="keywords" content="{keywords}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{DOMAIN}/img/og.png">
  <meta property="og:locale" content="ko_KR">
  <meta name="naver-site-verification" content="NAVER_VERIFICATION_CODE_HERE">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.min.css">
  <link rel="stylesheet" href="/style.css">
  {ld_json}
</head>
<body>
  <header>
    <div class="container nav-wrap">
      <a class="logo" href="/">{SITE_NAME}</a>
      <nav class="nav-links" aria-label="주요 메뉴">
        <a href="/">홈</a>
        <a href="{encode_path(['전체지역'])}">전체지역</a>
        <a href="{encode_path(['가격안내'])}">요금안내</a>
        <a href="{encode_path(['예약-안내'])}">예약안내</a>
        <a href="{encode_path(['문답'])}">문답</a>
        <a href="{encode_path(['소개'])}">소개</a>
      </nav>
      <a class="cta-top" href="#shops">제휴업체 보기</a>
    </div>
  </header>
  <main>
    <section class="hero">
      <div class="container">
        <span class="hero-badge">{area_name} · 24시간 정찰제 예약 상담</span>
        <h1>{h1_text}</h1>
        <p>{hero_sub}</p>
      </div>
    </section>
    {breadcrumb_html}
    <section id="shops">
      <div class="container">
        <div class="sec-head">
          <h2>{area_name} 공식 제휴 테라피 안내</h2>
          <p>검증된 제휴 업체 안심번호(0507)로 대기 없이 바로 상담받으실 수 있습니다.</p>
        </div>
        <div class="shop-grid">{render_shops_html(area_name)}</div>
      </div>
    </section>
    <section>
      <div class="container">
        <div class="sec-head">
          <h2>투명한 정찰제 코스 및 요금</h2>
          <p>심야 할증·거리 추가비 없이 안내된 금액 그대로 진행됩니다.</p>
        </div>
        <div class="course-grid">{courses_html}</div>
      </div>
    </section>
    <section id="regions">
      <div class="container">
        <div class="sec-head">
          <h2>서비스 가능 지역 바로가기</h2>
          <p>계신 지역을 선택하시면 해당 구·시·군 맞춤 안내 페이지로 이동합니다.</p>
        </div>
        <div class="region-box">{render_regions_html()}</div>
      </div>
    </section>
    <section>
      <div class="container">
        <div class="sec-head">
          <h2>이용 전 자주 묻는 질문</h2>
          <p>안전하고 편안한 방문 관리를 위한 안내사항입니다.</p>
        </div>
        <div class="faq-list">{faq_html}</div>
      </div>
    </section>
  </main>
  <footer>
    <div class="container">
      <p><strong>{SITE_NAME}</strong> | {DOMAIN}</p>
      <p style="margin-top:6px;">서울·경기·인천 전지역 홈케어·스웨디시·아로마 제휴 안내 플랫폼</p>
    </div>
  </footer>
</body>
</html>
"""
    out_dir = os.path.join(OUTPUT_DIR, *segs)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    return canonical


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS_CONTENT.strip())

    urls = [
        render_page([], f"프리미엄 홈케어 예약 상담 · {SITE_NAME}", f"{SITE_NAME} 공식 제휴 안내. 스웨디시·아로마·타이 맞춤 관리 및 0507 안심번호 상담.", f"{SITE_NAME}, 스웨디시, 아로마, 홈케어", f"{SITE_NAME} 예약 상담", "엄선된 6개 공식 제휴처와 투명한 정찰제 요금으로 편안한 휴식을 연결해 드립니다."),
        render_page(["전체지역"], f"전체 서비스 지역 안내 · {SITE_NAME}", "서울·경기·인천 세부 지역별 제휴 테라피 안내 목록입니다.", f"{SITE_NAME}, 전체지역", "전체 서비스 지역 안내", "서울, 경기, 인천 주요 구·시·군별 제휴 페이지를 확인하세요.", breadcrumbs=[("홈", f"{DOMAIN}/"), ("전체지역", f"{DOMAIN}{encode_path(['전체지역'])}")]),
        render_page(["가격안내"], f"정찰제 코스 및 요금 안내 · {SITE_NAME}", "60분 12만원, 90분 15만원, 120분 18만원 정찰제 요금 안내입니다.", f"{SITE_NAME}, 요금안내", "정찰제 코스 및 요금 안내", "추가 비용 없는 투명한 정찰제 코스를 안내합니다.", breadcrumbs=[("홈", f"{DOMAIN}/"), ("가격안내", f"{DOMAIN}{encode_path(['가격안내'])}")]),
        render_page(["예약-안내"], f"빠른 전화 예약 안내 · {SITE_NAME}", "0507 안심번호 상담 및 도착 안내 문자 확인 절차입니다.", f"{SITE_NAME}, 예약안내", "빠른 전화 예약 안내", "원하시는 제휴처의 0507 번호로 간편하게 예약 상담을 진행하세요.", breadcrumbs=[("홈", f"{DOMAIN}/"), ("예약-안내", f"{DOMAIN}{encode_path(['예약-안내'])}")]),
        render_page(["문답"], f"자주 묻는 질문 · {SITE_NAME}", "이용 대상, 추가 요금 여부, 방문 절차 안내입니다.", f"{SITE_NAME}, 문답", "자주 묻는 질문", "이용 전 궁금하신 사항을 정리했습니다.", breadcrumbs=[("홈", f"{DOMAIN}/"), ("문답", f"{DOMAIN}{encode_path(['문답'])}")]),
        render_page(["소개"], f"브랜드 소개 · {SITE_NAME}", f"{SITE_NAME} 공식 제휴 플랫폼 소개 안내입니다.", f"{SITE_NAME}, 소개", f"{SITE_NAME} 소개", "검증된 제휴 매장과 정찰제 운영을 원칙으로 합니다.", breadcrumbs=[("홈", f"{DOMAIN}/"), ("소개", f"{DOMAIN}{encode_path(['소개'])}")]),
    ]

    for sido, gus in REGIONS.items():
        sido_url = f"{DOMAIN}{encode_path([sido])}"
        urls.append(render_page(
            [sido],
            f"{sido} 출장마사지·홈타이 제휴 안내 · {SITE_NAME}",
            f"{sido} 전지역 출장마사지·홈타이 제휴 업체 6곳 상담 안내.",
            f"{sido} 출장마사지, {sido} 홈타이, {SITE_NAME}",
            f"{sido} 전지역 출장마사지·홈타이",
            f"{sido} 어디서나 전화 한 통으로 제휴 매장과 연결됩니다.",
            sido,
            breadcrumbs=[("홈", f"{DOMAIN}/"), (sido, sido_url)]
        ))
        for gu in gus:
            gu_url = f"{DOMAIN}{encode_path([sido, gu])}"
            urls.append(render_page(
                [sido, gu],
                f"{sido} {gu} 출장마사지·홈타이 추천 · {SITE_NAME}",
                f"{sido} {gu} 신속 방문 출장마사지·홈타이 및 0507 상담 안내.",
                f"{gu} 출장마사지, {gu} 홈타이, {SITE_NAME}",
                f"{sido} {gu} 출장마사지·홈타이",
                f"{gu} 자택, 오피스텔, 호텔 어디든 방문 안내를 제공합니다.",
                f"{sido} {gu}",
                breadcrumbs=[("홈", f"{DOMAIN}/"), (sido, sido_url), (gu, gu_url)]
            ))

    today = datetime.now().strftime("%Y-%m-%d")
    sitemap_entries = "\n".join(
        f'  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{"1.0" if u == f"{DOMAIN}/" else "0.8"}</priority></url>'
        for u in urls
    )
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap_entries}\n</urlset>'

    with open(os.path.join(OUTPUT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    with open(os.path.join(OUTPUT_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nUser-agent: Yeti\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")

    print(f"DONE: {len(urls)} pages")


if __name__ == "__main__":
    main()