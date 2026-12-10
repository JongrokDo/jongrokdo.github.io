# CLAUDE.md — 도종록 개인 웹사이트

도종록(Jongrok Do, 뇌과학 연구자)의 개인 연구 홈페이지다. 주소는 https://jongrokdo.github.io 이다.

## 누가 고치나

두 사람이 같은 저장소를 고친다. 지금 대화하는 사람이 누구인지 보고 맞춰 답한다.

| 사람 | 깃허브 | 어디서 | 몫 |
|---|---|---|---|
| 도종록(주인) | `JongrokDo` | VS Code + Claude Code | 글 내용·논문·사진, 직접 고치고 올린다 |
| 도길록(형) | `gilrokdo`(협업자) | 맥, 도대니랩 폴더의 `customers/jongrokdo/` | 디자인·구조·도메인 연결, 종록이 막힌 것 |

- **누가 하든 시작 전에 `git pull`.** 다른 사람이 먼저 올린 것이 있을 수 있다.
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
| `research.html` | Research — 큰 질문 한 단락 + 주제 카드(`<div class="rtopic">`: 설명, 그 주제 논문 제목 목록, 대표 그림 하나). 논문 제목은 `publications.html#<이름>` 으로 이어진다 |
| `publications.html` | Publications — 그림 없이 한 줄씩 간단한 번호 목록(종록 2026-12-10). 최신이 위, 번호는 오래된 것이 [1]. `[n] 저자(성 + 이름 첫 글자, 본인 <b>Do J</b>). "제목"(DOI 링크) 저널약자 권 (호), 쪽 (연도)`. 아래에 학회 초록. 논문마다 `<li id="<이름>">` |
| `cv.html` | CV — Positions·Education·Talks·Posters·Skills(종록 CV 2025-01 판을 웹 양식으로 옮긴 것) |
| `style.css` | 모양 — 색·글꼴·간격. 색은 맨 위 `:root` 변수에서 바꾼다(밝은 화면·어두운 화면 둘 다) |
| `main.js` | 작은 기능 — 바깥 링크 새 탭, 스크롤하면 떠오르기, 숫자 올라가기, 논문 인용 수(OpenAlex 에서 열 때마다 받음), 그림 누르면 크게 보기 창, 위 메뉴 그림자. 대상은 CSS 선택자로 자동으로 잡으니 글을 더해도 손댈 필요 없다 |
| `favicon.svg` | 브라우저 탭 아이콘 |
| `images/profile.jpg` | 프로필 사진. 지금은 종록이 준 정사각형 사진(원본 Dropbox 「도종록님.jpg」 3405px 에서 좌우 227px·아래 455px 를 잘라 900×900, 2026-12-10, PC 380px로 크게 보임). 바꿀 때도 900×900px 안팎, 300KB 이하로 맞추고 style.css 의 aspect-ratio 를 사진 비율에 맞춘다. 없으면 「JD」 동그라미가 대신 나온다 |
| `images/pubs/<이름>.jpg` · `<이름>-full.jpg` | 논문 그림. 앞의 것은 목록 미리보기(대표 부분을 자른 것), `-full` 은 누르면 뜨는 전체 그림. 실제 논문 그림을 오픈 라이선스(CC BY 등)로 가져와 크게 보기 창 설명에 출처·라이선스를 적는다 |
| `.nojekyll` | GitHub Pages 가 Jekyll 변환 없이 파일을 그대로 내보내게 한다. 지우지 않는다 |
| `README.md` | 저장소 첫 화면 설명(영어 한 줄) |

네 페이지 모두 `<head>`·위 메뉴·맨 아래·그림 창이 같은 내용으로 들어 있다(빌드 도구가 없어서). 메뉴나 맨 아래를 고치면 **네 파일을 다 같이** 고친다. 지금 페이지 메뉴에는 `class="active" aria-current="page"` 를 붙인다. `style.css?v=N`·`main.js?v=N` 숫자는 CSS·JS 를 고칠 때마다 네 파일에서 같이 올린다(예전 파일이 브라우저에 남지 않게).

## 처음 한 번 — 종록 컴퓨터 준비

1. VS Code 에 Claude Code 확장을 설치하고 로그인한다.
2. git 이 없으면 설치한다(윈도우는 https://git-scm.com , 맥은 `xcode-select --install`).
3. 저장소를 받는다: `git clone https://github.com/JongrokDo/jongrokdo.github.io.git`
4. VS Code 에서 그 폴더를 연다(파일 → 폴더 열기). 이 CLAUDE.md 가 자동으로 읽힌다.
5. 커밋에 찍힐 이름을 정한다(그 폴더에서 한 번): `git config user.name "Jongrok Do"` · `git config user.email "<깃허브 계정 메일>"`
6. 처음 `git push` 때 깃허브 로그인 창이 뜨면 `JongrokDo` 계정으로 로그인한다.

길록 맥은 이미 준비돼 있다(원격이 `github.com/` 아래라 개인 계정 `gilrokdo` 로 올라간다).

## 고치고 올리는 순서

1. **먼저 최신을 받는다:** `git pull`
2. 고친다(`*.html`·`style.css`).
3. **확인:** `python3 -m http.server 8000` 을 띄우고 http://localhost:8000 을 연다(윈도우는 `python` 일 수 있다). 브라우저 창을 좁혀 폰 폭(약 360px)에서도 본다.
4. **올린다:** `git add <바꾼 파일들>` → `git commit -m "무엇을 바꿨는지 한 줄"` → `git push`
5. **배포 확인:** 1~2분 뒤 https://jongrokdo.github.io 를 새로고침한다. 안 바뀌어 보이면 강력 새로고침(Ctrl+Shift+R, 맥 Cmd+Shift+R).
   진행 상황은 https://github.com/JongrokDo/jongrokdo.github.io/actions 에서 본다(초록 체크 = 배포 끝).

GitHub Pages 설정: 저장소 Settings → Pages → 「Deploy from a branch」, 브랜치 `main`, 폴더 `/ (root)`. 이름이 `<계정>.github.io` 라 따로 켤 것은 없다.

## 자주 하는 일

- **논문 추가:** `publications.html` 의 첫 `<ol class="plist">` 맨 위에 기존 `<li id="…">` 한 줄을 복사해 넣고 바꾼다(`id` 는 `저널약자+연도`, 번호는 하나 올린다). 프리프린트는 끝에 `<span class="pk">Preprint</span>`. 그리고 `research.html` 의 맞는 주제(지금 둘: 생쥐 행동·신경회로, 사람 EEG) `Papers` 목록에 제목 한 줄, `index.html` 의 요약 숫자·`data-dois`·소식 한 줄도 같이 고친다. 새 주제가 생기면 `research.html` 에 `<div class="rtopic">` 묶음을 하나 더 만든다.
  - (아래 그림·요약·초록 규칙은 `research.html` 의 주제 대표 그림과, 예전 그림 목록 모양을 되살릴 때만 쓴다. 예전 모양은 git 기록 `2fe7964` 의 publications.html 에 있다)
  - 그림: 논문에서 가장 중요한 그림(보통 Figure 1 이나 그래픽 초록). 미리보기는 대표 부분을 3:2 안팎으로 잘라 가로 720~900px, 전체는 가로 1600px 이하 JPG. `data-caption` 에 그림 제목 한 줄과 `© 저자, 저널 연도, 라이선스` 를 쓴다. 라이선스가 재사용을 막으면(bioRxiv 「no reuse」 등) 그림 대신 글자 타일(`thumb tile`)을 둔다
  - 제목·저자(본인은 `<b>Jongrok Do</b>`)·저널·연도·DOI, `.tldr` 에 쉬운 영어 한두 문장 요약, Paper·PDF·Scholar 링크(Scholar 는 검색 결과가 아니라 종록 스칼라 프로필의 그 논문 상세 페이지 `citations?view_op=view_citation&…&citation_for_view=87flz6gAAAAJ:<논문 id>` — 프로필 논문 목록에서 그 논문을 눌러 주소를 복사한다. 프로필에 아직 없으면 버튼을 뺀다), `.cites` 의 `data-doi`(인용 수 자동), 오픈 라이선스 논문이면 `<details class="abs">` 에 초록 원문
  - 제1저자면 `<span class="first">First author</span>`, 프리프린트면 `<span class="kind">Preprint</span>`
  - 위 요약 숫자(`data-count`)와 소식(News) 한 줄도 같이 고친다 본인 이름은 `<b>Jongrok Do</b>`. 제1저자·공동 제1저자 표시는 종록이 원할 때 저자 이름 뒤 `*` 와 목록 아래 설명 한 줄로 한다. 프리프린트는 `bioRxiv` 링크로 같은 모양에 넣는다.
- **사진 넣기:** 사진 파일을 `images/profile.jpg` 로 저장하고 `index.html` 의 `<img src="images/profile.jpg?v=N">` 숫자를 올린다. 사진은 종록이나 길록이 고른 것만 넣는다.
- **학회 발표 추가:** `cv.html` 의 Talks(구두)·Posters 목록 맨 위에 `<li>` 한 줄. 초록이 학술지에 실린 것(예: VSS → Journal of Vision)은 `publications.html` 아래 `Conference abstracts` 에도 한 줄. 발표 자료(슬라이드·포스터 PDF)가 생기면 `files/` 에 두고 제목을 그 파일로 링크한다(공개해도 되는 것만).
- **CV:** `cv.html` 에 웹 양식으로 옮겨 두었다. 논문은 CV 에 다시 쓰지 않는다(Publications 와 겹침). 종록의 CV PDF 에는 전화번호·주소가 있어 그대로 올리지 않는다 — PDF 를 올리려면 그것들을 뺀 판을 종록에게 받는다.
- **소식(News):** `index.html` 의 `<ul class="news">` 맨 위에 `<li>` 하나(날짜 + 한 줄). 6개 넘으면 오래된 것부터 지운다.
- **깃허브 링크:** 지금은 공개 코드가 없어 위 링크 줄에 깃허브를 넣지 않았다(빈 저장소로 가면 손해). 분석 코드를 공개하면 Google Scholar·ORCID 옆에 더한다.
- **연락처:** 지금 메일은 `jongrok.do@gmail.com`(IBS 연구실 페이지에 이미 공개된 주소)이다. `index.html` 위 링크 줄의 Email 과 네 페이지 맨 아래에 있다. 버클리 메일이 생기면 모두 같이 바꾼다.

## 모양 원칙

연구자 개인 페이지에서 가장 널리 따라 하는 한 장짜리 구성(Jon Barron 의 페이지 계열: 위에 소개와 사진, 아래에 논문 목록)을 뼈대로, 종록이 준 레퍼런스(sanghyun.phd.sh·laurendelong21.github.io)처럼 소식·논문 그림·카드를 더해 풍성하게 했다(2026-12 길록 「훨씬 더 풍성한 방향, 깔끔한 애니메이션은 꼭」). al-folio·academicpages 같은 Jekyll 틀(깃허브 별 1.6~1.8만)도 봤지만, 빌드 단계 없이 클로드와 바로 고치기 쉬운 쪽을 골랐다.

- **페이지 넷: Home · Research · Publications · CV**(종록 2026-12-10 「페이지를 나눴으면」 — 처음엔 한 페이지였다). Home 에는 소개·숫자·소식만 둔다. Research 는 주제 설명과 대표 그림, 논문 자세한 내용은 Publications 한 곳에만 둔다(겹치지 않게).
- 초록(Abstract)은 눌러서 펼치고 접는다. 0.3초 동안 높이가 바뀐다.
- 스크롤하면 떠오르는 효과는 `#` 링크로 건너뛰어 들어올 때 꺼진다(지나가는 구역이 빈 화면으로 보였다, 2026-12-10). 바깥 링크는 새 탭으로 열린다(방문자가 이 페이지를 잃지 않게).
- 움직임은 깔끔한 것만 쓴다: 첫 화면 차례 등장, 배경 곡선 그리기, 스크롤하면 떠오르기, 숫자 올라가기, 그림 크게 보기 창. 0.6~0.9초 안. **마우스를 올렸을 때 크기·위치가 움직이는 효과는 쓰지 않는다**(길록 2026-12-10 「너무 별로」, 색만 바뀐다). 튀는 효과·자동 재생 슬라이드는 넣지 않는다.
- 「모션 줄이기」 설정(`prefers-reduced-motion`)이면 움직임 없이 보여 준다. 새 움직임도 이 규칙을 지킨다.
- 글꼴은 제목 `Source Serif 4`, 본문 `Inter`(구글 폰트). 색은 청록(`--accent`) 하나에 따뜻한 주황(`--warm`)을 제1저자 표시에만 쓴다.
- 본문 폭은 960px 까지. 760px 아래에서는 한 줄로 쌓인다.
- 사진은 원본 비율(세로)로 자르지 않고 둥근 사각형에 넣는다. 누르면 크게 보는 창은 논문 그림에만 쓴다(사진은 안 뜬다, 길록 2026-12-10).

## 종록 확인 필요(2026-12-10 기준)

- 버클리 직함(박사후연구원 등) — 시작은 2027년(종록 2026-12-10). 센터 이름은 IBS Center for Memory and Glioscience(예전 Center for Cognition and Sociality, 소개에 한 번만 예전 이름 병기)
- `publications.html` 학회 초록의 2015 한국심리학회 항목: 스칼라 제목(Recognition memory and neural pattern similarity…)과 CV 제목(Recollection of episodes and multivoxel pattern similarity…)이 다르다 — 같은 발표인지
- 공개해도 되는 발표 슬라이드·포스터
- 새 모양을 넣으면 밝은 화면·어두운 화면(`prefers-color-scheme: dark`)·폰 폭 셋 다 본다.

## 문제가 생기면

- `git push` 가 거절됨(`rejected`, `fetch first`): 다른 사람이 먼저 올린 것이 있다. `git pull` 뒤 다시 `git push`.
- `git pull` 에 충돌(`CONFLICT`): 클로드가 두 쪽을 읽고 합친다. 무엇을 남겼는지 한 줄로 알린다.
- 사이트가 404 또는 옛 화면: Actions 화면에서 배포가 끝났는지 본다. 빨간 X 면 그 로그를 읽고 고친다.
- 자기 도메인(예: `jongrokdo.com`)을 붙이려면 길록에게 말한다. 도메인 구입 뒤 저장소에 `CNAME` 파일과 DNS 설정이 필요하다.
