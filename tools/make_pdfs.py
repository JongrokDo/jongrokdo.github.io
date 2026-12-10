"""CV·연구실적목록 PDF 만들기 — cv.html·publications.html 의 내용을 그대로 옮겨 A4 PDF 두 개로.
쓰는 법(저장소 폴더에서):  python3 tools/make_pdfs.py
결과: ~/Downloads/CV_도종록.pdf, ~/Downloads/연구실적목록_도종록.pdf  (맥의 Google Chrome 으로 인쇄)
PDF 맨 위에는 이름·소속·메일만 둔다(종록 2026-12-10: 홈페이지·ORCID·Scholar 는 빼기). 전화번호·주소는 넣지 않는다."""
import os, re, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.expanduser('~/Downloads')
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
           + '<h2>Publications</h2>' + LEGEND + plist
           + sec('Invited Talks', 'Invited Talks') + sec('Talks', 'Talks') + sec('Posters', 'Posters'))
pub_body = ('<h2>Journal Articles &amp; Preprints</h2>' + LEGEND + plist
            + sec('Invited Talks', 'Invited Talks') + sec('Conference Presentations: Talks', 'Talks')
            + sec('Conference Presentations: Posters', 'Posters'))

tmp = tempfile.mkdtemp()
for name, html in [('CV_도종록', page('CV - Jongrok Do', 'Jongrok Do', cv_body)),
                   ('연구실적목록_도종록', page('Publications - Jongrok Do', 'Jongrok Do <small>· List of Publications</small>', pub_body))]:
    src = os.path.join(tmp, 'p.html'); open(src, 'w', encoding='utf-8').write(html)
    out = os.path.join(OUT, name + '.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=6000',
                    '--print-to-pdf=' + out, 'file://' + src], check=True, capture_output=True)
    print(out)
