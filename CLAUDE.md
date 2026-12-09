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
| `index.html` | 페이지 전부 — 소개, 요약 숫자, 소식(News), 연구, 논문, 이력(Background). 내용은 여기만 고친다 |
| `style.css` | 모양 — 색·글꼴·간격. 색은 맨 위 `:root` 변수에서 바꾼다(밝은 화면·어두운 화면 둘 다) |
| `main.js` | 움직임 — 스크롤하면 떠오르기, 숫자 올라가기, 위 메뉴에 지금 구역 표시. 대상은 CSS 선택자로 자동으로 잡으니 글을 더해도 손댈 필요 없다 |
| `favicon.svg` | 브라우저 탭 아이콘 |
| `images/profile.jpg` | 프로필 사진. 지금은 IBS 연구실 페이지 사진(256×334). 고화질이 생기면 정사각형 600×600px 안팎, 300KB 이하로 바꾼다. 없으면 「JD」 동그라미가 대신 나온다 |
| `images/pubs/*.svg` | 논문 옆 그림. 논문 주제를 나타내게 새로 그린 것이다. 진짜 그림(논문 Figure·그래픽 초록)으로 바꿀 때는 3:2 비율 PNG/JPG 로 같은 자리에 넣고 `index.html` 의 `src` 를 바꾼다 |
| `.nojekyll` | GitHub Pages 가 Jekyll 변환 없이 파일을 그대로 내보내게 한다. 지우지 않는다 |
| `README.md` | 저장소 첫 화면 설명(영어 한 줄) |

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
2. 고친다(`index.html`·`style.css`).
3. **확인:** `python3 -m http.server 8000` 을 띄우고 http://localhost:8000 을 연다(윈도우는 `python` 일 수 있다). 브라우저 창을 좁혀 폰 폭(약 360px)에서도 본다.
4. **올린다:** `git add <바꾼 파일들>` → `git commit -m "무엇을 바꿨는지 한 줄"` → `git push`
5. **배포 확인:** 1~2분 뒤 https://jongrokdo.github.io 를 새로고침한다. 안 바뀌어 보이면 강력 새로고침(Ctrl+Shift+R, 맥 Cmd+Shift+R).
   진행 상황은 https://github.com/JongrokDo/jongrokdo.github.io/actions 에서 본다(초록 체크 = 배포 끝).

GitHub Pages 설정: 저장소 Settings → Pages → 「Deploy from a branch」, 브랜치 `main`, 폴더 `/ (root)`. 이름이 `<계정>.github.io` 라 따로 켤 것은 없다.

## 자주 하는 일

- **논문 추가:** `Publications` 의 `<ol class="pubs">` 맨 위에 기존 `<li>` 하나를 복사해 넣고 그림·제목·저자·저널·연도·DOI 링크를 바꾼다. 제1저자면 `<span class="first">First author</span>` 를 둔다. 위 요약 숫자(`data-count`)와 소식(News) 한 줄도 같이 고친다. 본인 이름은 `<b>Jongrok Do</b>`. 제1저자·공동 제1저자 표시는 종록이 원할 때 저자 이름 뒤 `*` 와 목록 아래 설명 한 줄로 한다. 프리프린트는 `bioRxiv` 링크로 같은 모양에 넣는다.
- **사진 넣기:** 사진 파일을 `images/profile.jpg` 로 저장하면 끝이다. 다른 이름을 쓰면 `index.html` 의 `<img src>` 도 바꾼다. 사진은 종록이나 길록이 고른 것만 넣는다.
- **CV 넣기:** `cv.pdf` 를 루트에 두고 소개 아래 링크 줄(`Google Scholar / ORCID / GitHub`)에 `<a href="cv.pdf">CV</a>` 를 더한다.
- **소식(News):** `<ul class="news">` 맨 위에 `<li>` 하나(날짜 + 한 줄). 6개 넘으면 오래된 것부터 지운다.
- **연락처:** 지금 메일은 `jongrok.do@gmail.com`(IBS 연구실 페이지에 이미 공개된 주소)이다. 위 링크 줄의 Email 과 맨 아래 두 곳에 있다. 버클리 메일이 생기면 두 곳을 같이 바꾼다.

## 모양 원칙

연구자 개인 페이지에서 가장 널리 따라 하는 한 장짜리 구성(Jon Barron 의 페이지 계열: 위에 소개와 사진, 아래에 논문 목록)을 뼈대로, 종록이 준 레퍼런스(sanghyun.phd.sh·laurendelong21.github.io)처럼 소식·논문 그림·카드를 더해 풍성하게 했다(2026-12 길록 「훨씬 더 풍성한 방향, 깔끔한 애니메이션은 꼭」). al-folio·academicpages 같은 Jekyll 틀(깃허브 별 1.6~1.8만)도 봤지만, 빌드 단계 없이 클로드와 바로 고치기 쉬운 쪽을 골랐다.

- 한 페이지로 둔다. 위 메뉴는 같은 페이지 안 구역으로 내려가는 링크다.
- 움직임은 깔끔한 것만 쓴다: 첫 화면 차례 등장, 배경 곡선 그리기, 스크롤하면 떠오르기, 숫자 올라가기, 마우스 올리면 살짝 뜨기. 0.6~0.9초 안. 튀는 효과·자동 재생 슬라이드·팝업은 넣지 않는다.
- 「모션 줄이기」 설정(`prefers-reduced-motion`)이면 움직임 없이 보여 준다. 새 움직임도 이 규칙을 지킨다.
- 글꼴은 제목 `Source Serif 4`, 본문 `Inter`(구글 폰트). 색은 청록(`--accent`) 하나에 따뜻한 주황(`--warm`)을 제1저자 표시에만 쓴다.
- 본문 폭은 920px 까지. 760px 아래에서는 한 줄로 쌓인다.
- 새 모양을 넣으면 밝은 화면·어두운 화면(`prefers-color-scheme: dark`)·폰 폭 셋 다 본다.

## 문제가 생기면

- `git push` 가 거절됨(`rejected`, `fetch first`): 다른 사람이 먼저 올린 것이 있다. `git pull` 뒤 다시 `git push`.
- `git pull` 에 충돌(`CONFLICT`): 클로드가 두 쪽을 읽고 합친다. 무엇을 남겼는지 한 줄로 알린다.
- 사이트가 404 또는 옛 화면: Actions 화면에서 배포가 끝났는지 본다. 빨간 X 면 그 로그를 읽고 고친다.
- 자기 도메인(예: `jongrokdo.com`)을 붙이려면 길록에게 말한다. 도메인 구입 뒤 저장소에 `CNAME` 파일과 DNS 설정이 필요하다.
