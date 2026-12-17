# CLAUDE.md — 도종록 개인 웹사이트

도종록(Jongrok Do, 뇌과학 연구자)의 개인 연구 홈페이지다. 주소는 https://jongrokdo.github.io 이다.

## 누가 고치나

두 사람이 같은 저장소를 고친다. 지금 대화하는 사람이 누구인지 보고 맞춰 답한다.

| 사람 | 깃허브 | 어디서 | 몫 |
|---|---|---|---|
| 도종록(주인) | `JongrokDo` | VS Code + Claude Code | 글 내용·논문·사진, 직접 고치고 올린다 |
| 도길록(형) | `gilrokdo`(협업자) | 맥, 도대니랩 폴더의 `customers/jongrokdo/` | 디자인·구조·도메인 연결, 종록이 막힌 것 |

- **누가 하든 시작 전에 `git pull --rebase`.** 다른 사람이 먼저 올린 것이 있을 수 있다.
- 커밋은 각자 자기 이름으로 찍힌다(아래 「처음 한 번」).
- 큰 모양 변경(구조·색·글꼴)을 하면 커밋 메시지에 한 줄로 까닭을 남긴다. 다른 사람이 나중에 읽는다.

## 클로드가 지킬 것

- 사람에게는 **한국어**로 답한다. 사이트 글은 **영어**다.
- 종록은 개발자가 아니다. 종록과 일할 때는 명령을 시키지 말고 클로드가 직접 돌린다. 설명은 무슨 일이 일어났는지 한두 줄로 한다.
- 고친 뒤에는 **눈으로 본 다음** 올린다(아래 「확인」). 올린 뒤에는 실제 주소에서 바뀐 것을 본다.
- **빌드 도구·템플릿 엔진·프레임워크를 들이지 않는다.** 그냥 HTML 과 CSS 다. 그래서 누구든 파일 하나 열어 바로 고칠 수 있다.
- **공개 저장소다.** 비밀번호·토큰·전화번호·집 주소·미발표 데이터/그림은 올리지 않는다. 메일 주소는 종록이 넣자고 할 때만 넣는다.
- 사실만 쓴다. 논문·소속·날짜는 종록이 말해 준 것이나 DOI 로 확인한 것만 넣는다. 모르면 종록에게 묻는다.

## 파일

| 파일 | 무엇 |
|---|---|
| `index.html` | Home — 소개·사진, 요약 숫자, 소식(News). 인용 합계는 `#total-cites` 의 `data-dois`(논문 DOI 를 빈칸으로 이은 것)로 받는다 — 논문을 더하면 여기에도 DOI 를 더한다 |
| `publications.html` | Publications — 그림 없이 한 줄씩 간단한 번호 목록(종록 2026-12-10). 최신이 위, 번호는 오래된 것이 [1]. `[n] 저자(성 + 이름 음절마다 첫 글자 — 논문에 이름이 붙어 있어도 한국 이름은 두 글자로: Doyun Lee → Lee DY, Hoonwon Lee → Lee HW, 종록 2026-12-17. 본인 <b>Do JR</b> — 화면에서는 굵게가 아니라 연노랑 형광펜으로 보인다, 종록 2026-12-13). "제목"(DOI 링크) 저널 이름 전체(약자 말고, 굵게) 권 (호), 쪽 (연도)`. 학회 초록은 두지 않는다(종록 2026-12-10, 발표는 CV 에만). 논문마다 `<li id="<이름>">` |
| `cv.html` | CV — Positions·Education·Service(카투사 2010–2012, 14th Military Police Detachment · 2009–2010 학과 학생회 부대표, 종록 2026-12-10·12-15. PDF 에서도 제목은 「Military Service」 가 아니라 「Service」)·Awards & Honors·Teaching(종록 2026-12-15, 예전 CV `Dropbox 5_Application/0_Jongrok/2_CV/CV_JonglokDo.pdf` 에서)·Invited Talks(외부 초청 강연)·Talks(구두)·Posters(종록 CV 2025-01 판을 웹 양식으로 옮긴 것) |
| `style.css` | 모양 — 색·글꼴·간격. 색은 맨 위 `:root` 변수에서 바꾼다(밝은 화면·어두운 화면 둘 다) |
| `main.js` | 작은 기능 — 바깥 링크 새 탭, 스크롤하면 떠오르기, 숫자 올라가기, 논문 인용 수(OpenAlex 에서 열 때마다 받음), 위 메뉴 아래 선. 대상은 CSS 선택자로 자동으로 잡으니 글을 더해도 손댈 필요 없다 |
| `favicon.svg` | 브라우저 탭 아이콘 |
| `images/profile.jpg` | 프로필 사진. 지금은 종록이 준 증명사진(IMG_7226.JPG 827×1063, 2026-12-10). 종록 「더 잘라내지 않아도 돼」 — 자르지 않고 원래 비율 그대로, style.css 의 `.photo-btn img` aspect-ratio 를 `827 / 1063` 으로 맞춤(PC 가로 300px). 바꿀 때도 긴 쪽 900~1100px 안팎, 300KB 이하로 맞추고 aspect-ratio 를 사진 비율에 맞춘다. 없으면 「JD」 동그라미가 대신 나온다 |
| `images/photos/` | 첫 페이지 News 아래 Photos 구역의 학회 발표 사진(종록 2026-12-10). 보이는 사진은 가로 1200×800(3:2) JPG, 한 장 300KB 이하, 최신이 앞. 사진을 누르면 같은 페이지 안 크게 보기 창에 원본(자르지 않은 전체, 긴 쪽 2400px 이하)이 뜬다: `images/photos/full/` 에 같은 이름으로 둔다(종록 2026-12-10). `ksbns2026.jpg` = K-Brain 2026(KSBNS) 대전, 종록 IMG_4686 에서 3:2 로 자름 · `ksbns2024.jpg` = KSBNS 2024 경주, 종록 IMG_7867(4000×2667)에서 종록이 가운데 크게 보이게 x1168·y700 부터 1950×1300 으로 자름(종록 「작게 나온다, 나를 중심으로」 → 「조금 더 왼쪽에」 → 「너무 확대해서 청중이 안 보인다」 → 「가운데와 왼쪽 1/3 의 딱 중간」 — 종록은 가로 42% 쯤, 아래에 청중). 더할 때는 `index.html` 의 `<div class="photos">` 에 `<figure><a href="images/photos/full/…" data-full="images/photos/full/…" data-caption="설명 · 날짜"><img …></a><figcaption>…` 하나(날짜 + 한 줄 설명). `data-full` 이 있어야 창이 뜬다 |
| `robots.txt`·`sitemap.xml` | 구글 등 검색엔진 안내(2026-12-10, 종록 「구글에 이름을 쳐도 안 나온다」). 페이지를 더하거나 빼면 `sitemap.xml` 의 `<url>` 도 같이 고친다. 세 페이지 `<head>` 에 `rel="canonical"`, `index.html` 에 사람 정보(JSON-LD `Person`: 이름·소속·Scholar·ORCID)가 있다 — 소속이 바뀌면 여기도 고친다. 구글 서치 콘솔 등록은 종록 구글 계정으로 한다(2026-12-10 등록, 소유권 확인용 `google-site-verification` 메타 태그가 `index.html` 에 있다 — 지우면 확인이 풀린다) |
| `.nojekyll` | GitHub Pages 가 Jekyll 변환 없이 파일을 그대로 내보내게 한다. 지우지 않는다 |
| `README.md` | 저장소 첫 화면 설명(영어 한 줄) |
| `tools/make_pdfs.py` | CV·연구실적목록 PDF 를 만드는 작은 스크립트(사이트에는 쓰이지 않는다) |

세 페이지 모두 `<head>`·위 메뉴·맨 아래·그림 창이 같은 내용으로 들어 있다(빌드 도구가 없어서). 메뉴나 맨 아래를 고치면 **세 파일을 다 같이** 고친다. 지금 페이지 메뉴에는 `class="active" aria-current="page"` 를 붙인다. `style.css?v=N`·`main.js?v=N` 숫자는 CSS·JS 를 고칠 때마다 세 파일에서 같이 올린다(예전 파일이 브라우저에 남지 않게).

## 처음 한 번 — 종록 컴퓨터 준비

1. VS Code 에 Claude Code 확장을 설치하고 로그인한다.
2. git 이 없으면 설치한다(윈도우는 https://git-scm.com , 맥은 `xcode-select --install`).
3. 저장소를 받는다: `git clone https://github.com/JongrokDo/jongrokdo.github.io.git`
4. VS Code 에서 그 폴더를 연다(파일 → 폴더 열기). 이 CLAUDE.md 가 자동으로 읽힌다.
5. 커밋에 찍힐 이름을 정한다(그 폴더에서 한 번): `git config user.name "Jongrok Do"` · `git config user.email "<깃허브 계정 메일>"`
6. 처음 `git push` 때 깃허브 로그인 창이 뜨면 `JongrokDo` 계정으로 로그인한다.

길록 맥은 이미 준비돼 있다(원격이 `github.com/` 아래라 개인 계정 `gilrokdo` 로 올라간다).

## 고치고 올리는 순서

1. **먼저 최신을 받는다:** `git pull --rebase`
2. 고친다(`*.html`·`style.css`).
3. **확인:** `python3 -m http.server 8000` 을 띄우고 http://localhost:8000 을 연다(윈도우는 `python` 일 수 있다). 브라우저 창을 좁혀 폰 폭(약 360px)에서도 본다.
4. **올린다:** `git add <바꾼 파일들>` → `git commit -m "무엇을 바꿨는지 한 줄"` → `git push`
5. **배포 확인:** 1~2분 뒤 https://jongrokdo.github.io 를 새로고침한다. 안 바뀌어 보이면 강력 새로고침(Ctrl+Shift+R, 맥 Cmd+Shift+R).
   진행 상황은 https://github.com/JongrokDo/jongrokdo.github.io/actions 에서 본다(초록 체크 = 배포 끝).

GitHub Pages 설정: 저장소 Settings → Pages → 「Deploy from a branch」, 브랜치 `main`, 폴더 `/ (root)`. 이름이 `<계정>.github.io` 라 따로 켤 것은 없다.

## 자주 하는 일

- **논문 추가:** `publications.html` 의 첫 `<ol class="plist">` 맨 위에 기존 `<li id="…">` 한 줄을 복사해 넣고 바꾼다(`id` 는 `저널약자+연도`, 번호는 하나 올린다). 프리프린트는 끝에 `<span class="pk">Preprint</span>`. 제1저자(공동 포함)는 이름 뒤 `*`, 교신저자는 `#` — 논문 원문의 저자 표시(Europe PMC 전문 XML 등)로 확인하거나 종록에게 묻는다. 그리고 `index.html` 의 요약 숫자·`data-dois`·소식 한 줄도 같이 고친다.
  - (아래 그림·요약·초록 규칙은 예전 그림 목록 모양을 되살릴 때만 쓴다. 예전 모양과 그림 파일 `images/pubs/` 는 git 기록 `2fe7964` 에 있다)
  - 그림: 논문에서 가장 중요한 그림(보통 Figure 1 이나 그래픽 초록). 미리보기는 대표 부분을 3:2 안팎으로 잘라 가로 720~900px, 전체는 가로 1600px 이하 JPG. `data-caption` 에 그림 제목 한 줄과 `© 저자, 저널 연도, 라이선스` 를 쓴다. 라이선스가 재사용을 막으면(bioRxiv 「no reuse」 등) 그림 대신 글자 타일(`thumb tile`)을 둔다
  - 제목·저자(본인은 `<b>Jongrok Do</b>`)·저널·연도·DOI, `.tldr` 에 쉬운 영어 한두 문장 요약, Paper·PDF·Scholar 링크(Scholar 는 검색 결과가 아니라 종록 스칼라 프로필의 그 논문 상세 페이지 `citations?view_op=view_citation&…&citation_for_view=87flz6gAAAAJ:<논문 id>` — 프로필 논문 목록에서 그 논문을 눌러 주소를 복사한다. 프로필에 아직 없으면 버튼을 뺀다), `.cites` 의 `data-doi`(인용 수 자동), 오픈 라이선스 논문이면 `<details class="abs">` 에 초록 원문
  - 제1저자면 `<span class="first">First author</span>`, 프리프린트면 `<span class="kind">Preprint</span>`
  - 위 요약 숫자(`data-count`)와 소식(News) 한 줄도 같이 고친다 본인 이름은 `<b>Jongrok Do</b>`. 제1저자·공동 제1저자 표시는 종록이 원할 때 저자 이름 뒤 `*` 와 목록 아래 설명 한 줄로 한다. 프리프린트는 `bioRxiv` 링크로 같은 모양에 넣는다.
- **사진 넣기:** 사진 파일을 `images/profile.jpg` 로 저장하고 `index.html` 의 `<img src="images/profile.jpg?v=N">` 숫자와, 세 페이지 `og:image`(카톡·슬랙 링크 미리보기 사진) 주소의 `?v=N` 숫자를 같이 올린다. 카톡은 미리보기를 오래 기억하므로 바꾼 뒤 카카오 공유 디버거(https://developers.kakao.com/tool/debugger/sharing)에서 주소를 넣고 「캐시 초기화」를 누른다(카카오 계정 로그인 필요, 종록이 한다). 사진은 종록이나 길록이 고른 것만 넣는다.
- **학회 발표 추가:** `cv.html` 의 Invited Talks(다른 기관 초청 강연)·Talks(구두)·Posters 목록에서 날짜 순서 자리(보통 맨 위)에 `<li>` 한 줄. 같은 내용을 CV·연구실적목록 PDF 에도 반영한다(아래 「PDF」). 박사후연구원 시절 발표 자료 원본은 종록 Dropbox `1_IBS_박사후연구원/4_학회/` 폴더(행사마다 하위 폴더)에 있다. IBS 본원 행사(센터 워크숍·Life Science Institute 심포지엄)는 장소를 「IBS Headquarters, Daejeon」 으로 쓴다. 발표 자료(슬라이드·포스터 PDF)가 생기면 `files/` 에 두고 제목을 그 파일로 링크한다(공개해도 되는 것만).
- **CV:** `cv.html` 에 웹 양식으로 옮겨 두었다. 논문은 CV 에 다시 쓰지 않는다(Publications 와 겹침). 종록의 CV PDF 에는 전화번호·주소가 있어 그대로 올리지 않는다 — PDF 를 올리려면 그것들을 뺀 판을 종록에게 받는다.
- **PDF(CV·연구실적목록):** `python3 tools/make_pdfs.py [폴더]` 를 돌리면 `cv.html`·`publications.html` 내용으로 `CV_도종록.pdf`(영어)·`연구실적목록_도종록.pdf`(**한국어** — 항목·학회명·장소는 한국어, 논문 제목·저자 이름은 원문 그대로, 종록 2026-12-10) 가 그 폴더(안 주면 `~/Downloads`)에 새로 만들어진다. 지금 종록이 쓰는 사본은 Dropbox `1_IBS_박사후연구원/2_행정/선임연구원/입사/` 에 있다. 새 학회가 생기면 스크립트의 `KO` 표에 한국어 이름을 더한다(맥 Chrome 으로 인쇄, 종록 2026-12-10). CV·논문을 고치면 이것도 다시 돌려 준다. PDF 맨 위에는 이름·소속·메일만(홈페이지·ORCID·Scholar 주소는 넣지 않는다). PDF 는 저장소에 올리지 않는다.
- **소식(News):** `index.html` 의 `<ul class="news">` 맨 위에 `<li>` 하나(날짜 + 한 줄). 6개 넘으면 오래된 것부터 지운다.
- **깃허브 링크:** 지금은 공개 코드가 없어 위 링크 줄에 깃허브를 넣지 않았다(빈 저장소로 가면 손해). 분석 코드를 공개하면 Google Scholar·ORCID 옆에 더한다.
- **연락처:** 메일은 긁어 가는 스팸 봇을 피하려고 `X@ibs.re.kr (X = jongrokdo)` 처럼(종록 2026-12-10, 예전 gmail 에서 바꿈) 적고 `mailto:` 링크를 걸지 않는다(종록 2026-12-10). `index.html` 위 링크 줄과 세 페이지 맨 아래에 있다. 버클리 메일이 생기면 같은 꼴(`X@berkeley.edu (X = …)`)로 모두 바꾼다.

## 모양 원칙

**흰 바탕에 장식 없는 깔끔한 개인 홈페이지**(종록 2026-12-10 「흰 배경에 좀 더 디자인적으로 깔끔하게 — 지금은 미래도시·공상과학 같은 분위기라 개인 홈페이지로 적절하지 않다」). 그래서 처음 판의 청록 그라데이션·배경 곡선·사진 빛 번짐·둥근 알약 버튼·어두운 화면 자동 전환을 모두 뺐다. 되돌리지 않는다.

- 페이지 셋: Home · Publications · CV(처음엔 한 페이지였고, 나눈 뒤 Research 페이지는 종록이 「필요없다」고 해서 지웠다). Home 에는 소개·사진·숫자·소식, 그리고 맨 아래 학회 사진(Photos, 종록 2026-12-10)만 둔다.
- 색: 흰 바탕, 글자 검정(`--ink`)·회색(`--muted`·`--faint`), 링크만 남색(`--accent`) 하나. 어두운 화면(`prefers-color-scheme: dark`)으로 바꾸지 않는다 — 언제나 흰 바탕.
- 장식을 더하지 않는다: 그라데이션·그림자·배경 무늬·색 띠·알약 모양 버튼·아이콘 남발 없이, 구분은 가는 회색 선과 여백으로만.
- 글꼴은 제목 `Source Serif 4`, 본문 `Inter`(구글 폰트). 본문 폭은 880px 까지. 760px 아래에서는 한 줄로 쌓인다.
- 소개의 중심은 **Neuropixels**(종록이 전문가이고 가장 내세우는 것, 종록 2026-12-10). 사람 EEG 는 지나온 이력으로 뒤에 짧게만 쓴다.
- 종록이 만든 훈련 장치는 「automated behavior」 라고 쓰지 않는다. 사람 손 없이 굴러가는 것(자동화)이 핵심이고, 생쥐가 홈케이지에서 스스로 head-fix 하고 원하는 만큼 훈련한다: 이름은 종록이 정한 「automated home-cage training system」 으로 쓴다(종록 2026-12-10).
- 소개 첫 문장(lede)·검색/링크 미리보기 설명은 연구 목적을 일반적으로 쓴다: 「to understand the neural basis of memory and decision making」. 「neural trajectory 를 본다」 를 목적처럼 쓰지 않는다(종록 2026-12-10 「trajectory 를 보는 게 내 연구의 목적은 아니다」). 논문·발표 제목 속 trajectory 는 그대로.
- 소개의 이력 순서(종록 2026-12-10): 지금 IBS 포닥(Doyun Lee) ← KAIST 박사(지도교수 Min Whan Jung, 「in vivo Neuropixels recordings 로 systems neuroscience」 정도로만 쓴다. 그 기간 Doyun Lee 와의 연구는 소개에 쓰지 않는다 — 종록 「쓸데없이 디테일」) ← 그 전 IBS 에서 Yee-Joon Kim 과 사람 EEG(2016–2019, KAIST 입학 전, 소개에 「at IBS」 표기). Yee-Joon Kim 을 KAIST 와 한 문장에 묶지 않는다(같이 한 것처럼 읽힘).
- 생쥐·사람, Neuropixels·EEG 를 나란히 쓸 때는 언제나 생쥐(mouse)·Neuropixels 를 먼저 쓴다(종록 2026-12-10).
- 연도·날짜는 왼쪽 회색 칸, 내용은 오른쪽(소식·CV 모두 같은 꼴).
- 움직임은 아주 조용한 것만: 첫 화면과 스크롤할 때 살짝 나타나기(0.5~0.6초, 6~8px). 마우스를 올렸을 때 크기·위치가 움직이는 효과, 튀는 효과는 쓰지 않는다. 「모션 줄이기」 설정이면 움직임 없이 보여 준다.
- 프로필 사진은 증명사진 원래 비율(세로가 조금 긴 827:1063, 자르지 않음), Photos 구역 사진은 3:2. 둘 다 모서리 살짝(4px), 테두리·그림자 없이. 둘 다 누르면 같은 페이지 안 크게 보기 창(`index.html` 맨 아래 `<dialog id="lightbox">`)으로 뜬다 — 새 탭으로 열지 않는다(길록 2026-12-10). 바깥·✕·Esc 로 닫힌다

## 종록 확인 필요(2026-12-10 기준)

- 버클리(조영주 랩) 합류 이야기는 아직 정해지지 않아 사이트 어디에도 쓰지 않는다(종록 2026-12-10). 정해지면 종록이 알려 준다. 센터 이름은 IBS Center for Memory and Glioscience(예전 Center for Cognition and Sociality, 소개에는 예전 이름을 쓰지 않는다(종록 2026-12-10), CV 에만 설명 한 줄. CV 의 Yee-Joon Kim 시기 2016–2019 는 그때 이름 Center for Cognition and Sociality 로 쓴다, 종록 2026-12-10)
- 공개해도 되는 발표 슬라이드·포스터
- 새 모양을 넣으면 PC 폭·폰 폭 둘 다 본다.

## 문제가 생기면

- `git push` 가 거절됨(`rejected`, `fetch first`): 다른 사람이 먼저 올린 것이 있다. `git pull --rebase` 뒤 다시 `git push`.
- `git pull` 에 충돌(`CONFLICT`): 클로드가 두 쪽을 읽고 합친다. 무엇을 남겼는지 한 줄로 알린다.
- `git pull` 이 「divergent branches」(기록이 갈라졌다)로 멈춤: **합치기(merge)로 풀지 않는다.** `git pull --rebase` 로 받는다. 같은 내용의 커밋은 git 이 알아서 뺀다. 2026-12-10 길록이 커밋 작성자 메일 하나를 고치려고 원격 기록을 다시 써서, 그 전에 받은 사본은 한 번 이렇게 멈춘다. merge 로 풀면 지운 옛 커밋이 다시 올라간다
- 사이트가 404 또는 옛 화면: Actions 화면에서 배포가 끝났는지 본다. 빨간 X 면 그 로그를 읽고 고친다.
- 자기 도메인(예: `jongrokdo.com`)을 붙이려면 길록에게 말한다. 도메인 구입 뒤 저장소에 `CNAME` 파일과 DNS 설정이 필요하다.
