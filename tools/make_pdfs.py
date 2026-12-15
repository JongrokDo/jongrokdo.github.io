"""CV·연구실적목록 PDF 만들기 — cv.html·publications.html 의 내용을 그대로 옮겨 A4 PDF 두 개로.
쓰는 법(저장소 폴더에서):  python3 tools/make_pdfs.py [저장할 폴더] [이름 뒤 붙일 말, 예: _v2]   (폴더를 안 주면 ~/Downloads)
결과: CV_도종록.pdf(영어), 연구실적목록_도종록.pdf(한국어 — 종록 2026-12-10 「연구실적목록은 한글로」, 논문 제목·저자는 원문 그대로)
맥의 Google Chrome 으로 인쇄한다. 새 학회·장소가 생기면 아래 KO 표에 한국어 이름을 더한다(없으면 영어 그대로 나온다).
PDF 맨 위에는 이름·소속·메일만 둔다(종록 2026-12-10: 홈페이지·ORCID·Scholar 는 빼기). 전화번호·주소는 넣지 않는다."""
import os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/Downloads')
SUFFIX = sys.argv[2] if len(sys.argv) > 2 else ''  # 예: _v2 → CV_도종록_v2.pdf (예전 파일을 덮어쓰지 않게)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
AFFIL = 'Postdoctoral Researcher · IBS Center for Memory and Glioscience, Institute for Basic Science, Daejeon, South Korea'
EMAIL = 'jongrokdo@ibs.re.kr'

cv = open(os.path.join(ROOT, 'cv.html'), encoding='utf-8').read()
pub = open(os.path.join(ROOT, 'publications.html'), encoding='utf-8').read()
plist = re.search(r'\n\s*<ol class="plist">\n.*?</ol>', pub, re.S).group(0)

def block(title):
    m = re.search(r'<div class="cv-block">\s*<h3>' + re.escape(title) + r'</h3>(.*?)\n    </div>', cv, re.S)
    return m.group(1) if m else ''

CSS = '''
@page { size: A4; margin: 18mm 18mm 16mm; }
* { box-sizing: border-box; }
body { margin: 0; font: 10pt/1.5 Inter, -apple-system, "Helvetica Neue", sans-serif; color: #1a1a1a; }
a { color: inherit; text-decoration: none; }
header { border-bottom: 1.2pt solid #1a1a1a; padding-bottom: 8pt; margin-bottom: 4pt; }
h1 { font-family: "Source Serif 4", Georgia, serif; font-weight: 600; font-size: 22pt; margin: 0 0 2pt; }
h1 small { font-weight: 400; color: #666; font-size: 14pt; }
.sub { color: #444; } .contact { color: #555; font-size: 9pt; margin-top: 3pt; }
h2 { font-family: "Source Serif 4", Georgia, serif; font-weight: 600; font-size: 12.5pt; margin: 14pt 0 5pt; padding-bottom: 3pt; border-bottom: .6pt solid #cfcfcf; break-after: avoid; }
ul, ol { list-style: none; margin: 0; padding: 0; }
.timeline li, .cv-list li { display: grid; grid-template-columns: 22mm 1fr; gap: 4mm; padding: 2.5pt 0; break-inside: avoid; }
.timeline .dot { display: none; }
.when, .yr { color: #666; }
.timeline b { font-weight: 600; }
.timeline span:not(.when) { display: block; color: #555; font-size: 9pt; }
.cv-list li { color: #555; font-size: 9.3pt; } .cv-list b { color: #1a1a1a; font-weight: 500; }
.cv-note { color: #666; font-size: 8.5pt; margin: 3pt 0 0; }
.plist li { display: grid; grid-template-columns: 9mm 1fr; gap: 1mm; padding: 3pt 0; font-size: 9.5pt; color: #444; break-inside: avoid; }
.plist .n { color: #777; } .plist b, .plist a, .plist i { color: #1a1a1a; } .plist b, .plist i { font-weight: 600; }
.plist .pk { font-size: 7.5pt; color: #666; border: .5pt solid #bbb; padding: 0 3pt; border-radius: 2pt; margin-left: 2pt; }
.legend { color: #666; font-size: 8.5pt; margin: 0 0 3pt; }
.updated { margin-top: 14pt; color: #888; font-size: 8pt; text-align: right; }
'''
LEGEND = '<p class="legend">* First author (equal contribution) · # Corresponding author</p>'

def page(title, h1, body):
    import datetime
    upd = datetime.date.today().strftime('Updated %B %Y')
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>' + title + '</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
            '<style>' + CSS + '</style></head><body><header><h1>' + h1 + '</h1>'
            '<div class="sub">' + AFFIL + '</div><div class="contact">' + EMAIL + '</div></header>'
            + body + '<div class="updated">' + upd + '</div></body></html>')

def sec(h, title):
    b = block(title)
    return ('<h2>' + h + '</h2>' + b) if b else ''

cv_body = (sec('Positions', 'Positions') + sec('Education', 'Education') + sec('Military Service', 'Service')
           + sec('Awards &amp; Honors', 'Awards &amp; Honors') + sec('Teaching', 'Teaching')
           + '<h2>Publications</h2>' + LEGEND + plist
           + sec('Invited Talks', 'Invited Talks') + sec('Talks', 'Talks') + sec('Posters', 'Posters'))
pub_body = ('<h2>Journal Articles &amp; Preprints</h2>' + LEGEND + plist
            + sec('Invited Talks', 'Invited Talks') + sec('Conference Presentations: Talks', 'Talks')
            + sec('Conference Presentations: Posters', 'Posters'))


# ---- 한국어 연구실적목록 ----
KO = [  # (영어, 한국어) — 긴 것부터 바꾼다
    ('Annual Meeting of the Korean Society for Brain and Neural Sciences (Educational Session)', '한국뇌신경과학회 정기학술대회 교육 세션'),
    ('Annual Meeting of the Korean Society for Brain and Neural Sciences (K-Brain 2025)', '한국뇌신경과학회 정기학술대회(K-Brain 2025)'),
    ('Annual Meeting of the Korean Society for Brain and Neural Sciences', '한국뇌신경과학회 정기학술대회'),
    ('Korean Society for Brain and Neural Sciences, Division of Higher Cognition', '한국뇌신경과학회 고등인지 분과 학술대회'),
    ('Korean Society for Brain and Neural Sciences, Synapse Division', '한국뇌신경과학회 시냅스 분과 학술대회'),
    ('Korean Society for Brain and Neural Sciences', '한국뇌신경과학회 학술대회'),
    ('Icarus Seminar, Department of Physiology, Seoul National University', '서울대학교 생리학교실 이카루스(Icarus) 세미나'),
    ('31st FAOBMB Conference &amp; KSBMB International Conference', '제31차 FAOBMB 학술대회 및 한국생화학분자생물학회 국제학술대회'),
    ('IBS Center for Memory and Glioscience Workshop, IBS Headquarters', 'IBS 기억 및 교세포 연구단 워크숍, IBS 본원'),
    ('IBS Center for Cognition and Sociality Workshop, IBS Headquarters', 'IBS 인지 및 사회성 연구단 워크숍, IBS 본원'),
    ('IBS Life Science Institute Symposium, IBS Headquarters', 'IBS Life Science Institute 심포지엄, IBS 본원'),
    ('Society for Neuroscience Annual Meeting (Neuroscience 2026)', '북미신경과학회(Society for Neuroscience) 연례학술대회 Neuroscience 2026'),
    ('Society for Neuroscience Annual Meeting (Neuroscience 2025)', '북미신경과학회(Society for Neuroscience) 연례학술대회 Neuroscience 2025'),
    ('Department of Psychology, Yonsei University', '연세대학교 심리학과'),
    ('Korean Society for Cognitive and Biological Psychology', '한국인지및생물심리학회 학술대회'),
    ('Annual Conference of the Korean Psychological Association', '한국심리학회 연차학술대회'),
    ('Annual Meeting of the Korean Society for Cognitive Science', '한국인지과학회 학술대회'),
    ('Vision Sciences Society', 'Vision Sciences Society 연례학술대회'),
    ('Research in Encoding And Decoding of Neural Ensembles (AREADNE)', 'AREADNE(Research in Encoding And Decoding of Neural Ensembles) 학술대회'),
    ('International Conference for Cognitive Neuroscience', '국제인지신경과학학술대회(ICON)'),
    ('European Conference on Visual Perception', '유럽시지각학회(ECVP)'),
    ('Cognitive Neuroscience Society Annual Meeting', '인지신경과학회(Cognitive Neuroscience Society) 연례학술대회'),
    ('Washington, DC, USA', '미국 워싱턴 DC'), ('San Diego, USA', '미국 샌디에이고'), ('New York, USA', '미국 뉴욕'),
    ('Florida, USA', '미국 플로리다'), ('Santorini, Greece', '그리스 산토리니'), ('Amsterdam, Netherlands', '네덜란드 암스테르담'),
    ('Berlin, Germany', '독일 베를린'),
    (', Daejeon', ', 대전'), (', Incheon', ', 인천'), (', Busan', ', 부산'), (', Gyeongju', ', 경주'), (', Jecheon', ', 제천'),
    (', Seoul', ', 서울'), (', Suwon', ', 수원'), (', Jeju', ', 제주'), (', Pyeongchang', ', 평창'),
]
def ko_list(html):
    def one(m):
        body = m.group(2)
        for a, b in KO: body = body.replace(a, b)
        body = re.sub(r' · with ([^·<]+) · ', r' · 공동발표자: \1 · ', body)
        return m.group(1) + body + '</span></li>'
    return re.sub(r'(<li><span class="yr">\d+</span><span><b>.*?</b>)(.*?)</span></li>', one, html, flags=re.S)
def ko_sec(h, title):
    b = block(title)
    return ('<h2>' + h + '</h2>' + ko_list(b)) if b else ''
KO_CSS = 'body { word-break: keep-all; font-family: Inter, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif; } .meta { font-size: 9.5pt; color: #333; margin-top: 4pt; } .meta td { padding: 1pt 10pt 1pt 0; } .meta td:first-child { color: #666; }'
def page_ko(body):
    import datetime
    d = datetime.date.today()
    return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>연구실적목록 - 도종록</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
            '<style>' + CSS + KO_CSS + ' h1, h2 { font-family: "Apple SD Gothic Neo", "Noto Sans KR", sans-serif; font-weight: 700; }</style></head><body>'
            '<header><h1>연구실적목록</h1><table class="meta">'
            '<tr><td>성명</td><td>도종록 (Jongrok Do)</td></tr>'
            '<tr><td>소속</td><td>기초과학연구원(IBS) 기억 및 교세포 연구단, 박사후연구원</td></tr>'
            '<tr><td>이메일</td><td>' + EMAIL + '</td></tr></table></header>'
            + body + '<div class="updated">' + f'{d.year}년 {d.month}월 기준' + '</div></body></html>')
KO_LEGEND = '<p class="legend">* 제1저자(공동 제1저자 포함) · # 교신저자</p>'
ko_body = ('<h2>1. 학술지 논문 및 프리프린트</h2>' + KO_LEGEND + plist
           + ko_sec('2. 초청 강연', 'Invited Talks') + ko_sec('3. 학술대회 구두 발표', 'Talks')
           + ko_sec('4. 학술대회 포스터 발표', 'Posters'))

tmp = tempfile.mkdtemp()
for name, html in [('CV_도종록', page('CV - Jongrok Do', 'Jongrok Do', cv_body)),
                   ('연구실적목록_도종록', page_ko(ko_body))]:
    src = os.path.join(tmp, 'p.html'); open(src, 'w', encoding='utf-8').write(html)
    out = os.path.join(OUT, name + SUFFIX + '.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=6000',
                    '--print-to-pdf=' + out, 'file://' + src], check=True, capture_output=True)
    print(out)
