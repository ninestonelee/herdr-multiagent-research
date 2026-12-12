# Herdr 공개 시연 카탈로그: 원문 150건에서 추린 X 30편·외부 21편, 확인 수준까지 한눈에

> 공개본에는 영상 파일(`media/`)과 실행 기록(`runs/`)을 올리지 않았습니다. 영상은 각 항목의 원문 링크로 보세요.

이 문서는 공개 X 원글 **150건**(기존 조사 장부 138건 + 2차 보강 12건)과 외부 공개 영상 기록 **21건**을 모두 대조해서 장르별로 찾아보기 쉽게 묶어 둔 전체 목록입니다. 기준일은 **2026-12-08**이고, 원본 기계 데이터는 [catalog.json](catalog.json), 영상 목록 화면은 [lab.html](lab.html)입니다.

X 원글 150건에서 같은 미디어 ID를 중복 제거하면 **고유 X 미디어 33건**(영상 31건 · GIF 2건)이 나옵니다. 이 가운데 Herdr와 직접 관련 있는 시연이 **30건**, 다른 제품 발표나 도구를 인용하다가 함께 딸려 들어온 무관 영상이 **3건**이에요. 조사 때 확인한 영상 **40개**(같은 영상의 4K·720p 인코딩 포함)는 원작자 저작물이라 공개본에 올리지 않았고, 표 안의 원문 링크로 보시면 됩니다.

**숫자 읽으실 때 한 가지만 먼저 약속할게요.** X 관련 30건과 외부 21건을 그냥 더해 "51개 고유 사례"라고 부르지 않습니다. 왜냐하면 같은 작성자가 YouTube와 X 양쪽에 올린 같은 시연(예: Joel Hooks의 **E03**과 **X32**)이나, 같은 저장소에서 길이만 다르게 자른 편집본(예: Pi Herdsman의 **E08·E09·E20**)이 섞여 있기 때문이에요. 아래 표에서는 51개 기록을 빠짐없이 다 보여 드리되, 교차 게시와 중복 관계는 행마다 꼬리표를 달아 두었습니다.

- 영상 40개 목록 보기: [lab.html](lab.html) (원문 링크)
- 대표 30.47초 영상 장면별 큐시트: [RIVER-DEMO.md](RIVER-DEMO.md)
- 내 검은 창에서 따라 하기: [README.md](README.md) · [ADDITIONAL-LABS.md](ADDITIONAL-LABS.md)

---

## 먼저 알아 둘 말 (사무실 비유)

기술 용어가 한꺼번에 나오면 표가 잘 안 읽히잖아요. 이 표에서는 여러 AI 에이전트를 나눠 돌리는 Herdr 화면을 **사무실**로 바꿔서 씁니다. 아래 표 하나만 먼저 보시고 내려가시면 훨씬 편하게 읽힙니다.

| 나오는 말 | 쉽게 말하면 |
|---|---|
| 워크스페이스(workspace) | 프로젝트별 사무실 |
| 탭(tab) | 사무실 안의 방. 일의 종류마다 방을 따로 엽니다 |
| 페인(pane) / 칸 | 방 안의 책상. AI 에이전트 하나가 여기 앉아 일합니다 |
| 사이드바(sidebar) | 왼쪽 벽에 붙은 현황판. 누가 일하는 중이고 누가 쉬는지 보여 줍니다 |
| 터미널 / TUI | 명령어를 치고 결과를 보는 검은 창 |
| worktree | 원본 폴더를 건드리지 않고 작업자마다 따로 파 주는 임시 작업방 |
| 훅(hook) / 웹훅(webhook) | 일이 끝나면 자동으로 다음 담당자를 깨워 주는 알림 통로 |
| 체크포인트(checkpoint) | 앞 사람이 어디까지 했는지 남겨 두는 중간 저장표 |
| 표본 프레임 / 프레임 OCR | 영상 전체를 다 보지 않고, 정해진 초의 화면만 사진으로 뽑아 눈이나 글자 인식(OCR)으로 읽은 것 |

---

## 조사 범위와 최종 숫자 한눈에 보기

| 구분 | 최종 건수 | 무슨 뜻이고, 볼 때 뭐가 달라지나 |
|---|---:|---|
| 조사한 X 원글 (`queried_posts`) | **150건** | 기존 장부 138건 + 2차 추가 12건. 150건 모두 FxTwitter 공개 조회 정상(`ok`) |
| 고유 X 미디어 (`unique_x_media`) | **33건** | 영상 31건 + GIF 2건. 원 게시물 미디어 ID당 딱 1건만 세서 인용 중복을 없앴습니다 |
| └ Herdr 관련 X 시연 (`herdr_related_x_media`) | **30건** | 30건 모두 로컬 파일 확보 완료. 장르 A~D 표에 빠짐없이 수록했습니다 |
| └ Herdr 무관 인용 영상 (`unrelated_quoted_x_media`) | **3건** | Spotify Xirp(**X16**), Cursor Grok Build(**X17**), lane CLI(**X21**). 관련 표와 재생 목록에서 제외하고 맨 아래 별도 표로 뺐습니다 |
| 외부 영상 기록 (`external_video_records`) | **21건** | YouTube 12건 + 직접 미디어 9건(GitHub·jsDelivr·Zenn·Reddit). X와 합산하지 않습니다 |
| 조사 때 확보한 미디어 파일(공개본 미포함) | **40개** | X 관련 30건(31개 파일, RiverAi7z 4K+720p 두 인코딩 포함) + 외부 직접 미디어 9건(9개 파일). YouTube 12건은 원문 링크로 봅니다 |
| 집계 밖 맥락 참고 인용 (`context_only_quoted_media_outside_catalog`) | **1건** | `@Michaelzsguo`의 9월 `herdr machine add` 글([원문](https://x.com/Michaelzsguo/status/2097469744370663483)). 8월 원본(**X33**)을 인용한 별도 녹화라 중복 집계하지 않고 맥락 참고로만 남겼습니다 |

---

## 솔직히, 이 카탈로그를 보실 때 꼭 구분해야 할 네 가지

좋은 사례만 모아 놓으면 나중에 직접 열어 봤을 때 "어, 영상에는 Pi가 안 나오네?" 하고 당황하실 수 있잖아요. 그래서 확인한 범위와 못 한 범위를 먼저 투명하게 밝혀 둡니다.

1. **재생해서 끝까지 본 것과 메타데이터·표본만 본 것을 섞지 않았습니다.** YouTube **12편**은 영상 페이지의 제목·길이 정보와 AI 검색 도구(Grok)가 찾아 요약한 설명·자막 발췌까지만 확인했고, 직접 재생해 관람하지 않았습니다. X **33편**은 원글·메타데이터와 지정 초 표본 프레임 2장만 확인했습니다. 로컬 파일 중 3편(`media/all-pi-lanes.gif`, `media/pi-toolkit.webm`, `media/modem-pi-subagents.mp4`)은 내려받은 로컬 파일의 지정 초 프레임에서 글자(OCR)를 읽었습니다. 제목이나 챕터가 없는 링크는 억지로 지어내지 않고 **미확인**으로 적어 두었습니다.
2. **Pi가 직접 일한 것과 이름만 스쳐 간 것을 갈라 두었습니다.** 표의 `Pi 근거` 칸에는 원문과 설명이 실제로 밝힌 정도만 적었습니다. `지휘·워커 명시`, `지휘 명시`, `워커 명시`, `참여 명시`, `선택 지원`, `언급만`, `미명시`, `미확인`을 꼭 확인하고 골라 보세요.
3. **같은 영상을 채널별로 여러 번 세지 않습니다.** X에서는 원 게시물의 미디어 ID당 1건만 셉니다. 또 **E03(YouTube)**과 **X32(X)**는 Joel Hooks 본인이 답글로 묶은 같은 시연의 교차 게시이고(단, 플랫폼 간 파일 동일성·재인코딩 여부는 미확인), **E08·E09·E20**은 같은 `pi-herdsman` 저장소의 다른 버전·길이 자료입니다. **E14·E15**도 같은 Zenn 글 안의 두 장면이에요.
4. **1줄 재연 입력은 독자가 따라 해 보도록 만든 예시입니다.** 로컬 프레임 OCR로 실제 입력 문장을 직접 확인한 두 편(**E06**, **E07**)은 아래 별도 단락과 표 메모에 실제 입력을 따로 적었습니다. 나머지 행의 1줄 입력은 영상 속 역할 분담을 내 검은 창에서 그대로 시험해 볼 수 있게 정리한 방문자용 예시입니다.

---

## 장르별 빠른 이동

각 장르 표에서는 **Pi 역할이 뚜렷하게 명시된 시연**을 위쪽에 배치했습니다. 찾으시는 목적에 맞는 장르로 바로 내려가시면 됩니다.

| 장르 | 다루는 흐름 | 수록 건수 (외부 / X) | 짝이 맞는 실습 |
|---|---|---:|---|
| [장르 A · 병렬 조사](#장르-a--병렬-조사-여러-출처를-방마다-나눠-동시에-조사) | 여러 출처를 옆방에 나눠 동시에 조사하고 한 표로 회수 | 외부 2 · X 2 | `run.py --scenario A` |
| [장르 B · 구현과 교차 리뷰](#장르-b--구현과-교차-리뷰-만드는-방과-검토하는-방-나누기) | 임시 작업방(worktree)별 구현과 독립 리뷰어 교차 검수 | 외부 9 · X 6 | `run.py --scenario B` |
| [장르 C · 운영·원격·체크포인트 인계](#장르-c--운영원격체크포인트-인계-오래-도는-작업과-알림인계) | 완료 알림(훅), 장기 루프, 원격·모바일 제어, 세션 인계 | 외부 7 · X 13 | `run.py --scenario C` |
| [장르 D · 참관 전용](#장르-d--참관-전용-화면-구경도구-비교단순-병렬-실행) | 화면 배치 구경, 제품 비교, 단순 병렬 실행 | 외부 3 · X 9 | 관람·비교 참고 |
| [제외 표 · Herdr 무관 인용 영상](#별도-표--herdr와-무관해-제외한-인용-영상-3건) | 다른 제품 발표·CLI가 인용으로 섞인 3건 | X 3 | 카탈로그 집계 제외 |


---

## 장르 A · 병렬 조사 (여러 출처를 방마다 나눠 동시에 조사)

팀장 Pi가 GitHub·X·코드 문서 같은 조사 과제를 옆방(탭) 여러 개에 동시에 맡기고, 돌아온 보고를 한 표로 합치는 시연들입니다. `run.py --scenario A`로 직접 따라 해 보실 수 있어요.

> 이 장르에는 외부 **2건**, X 관련 **2건**이 들어 있습니다. (교차 게시·같은 저장소 다중 클립 여부는 각 행 메모를 참고해 주세요.)

| 번호 · 출처 · 로컬 파일 | Pi 근거 | 역할 · 확인 수준 · 관찰 메모 | 1줄 재연 입력 | 관찰점 |
|---|---|---|---|---|
| **E02** · HERDR Tuto: Orchestration d'Agents Autonomes (15분 24초)<br>[원문](https://www.youtube.com/watch?v=6PFpWLLilHs) · 로컬 파일 없음(유튜브 원문) | **지휘·워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Onevex가 Pi 지휘자로 Pi 칸 세 개에 도시별 시각을 묻는 예제를 소개한다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 기준 시각을 09:00 UTC로 고정하고 서울·도쿄·파리의 해당 시각을 각각 조사해 줘. | 부모가 세 도시와 날짜·시간대를 한 표에 모으는지 본다. |
| **E06** · pi-toolkit · herdr-subagents 데모 (WebM, 제목 미기재) (60초)<br>[원문](https://cdn.jsdelivr.net/npm/@maxiaochao/pi-toolkit@0.10.11/packages/herdr-subagents/docs/demo.webm) | **지휘·워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | 부모 Pi가 읽기 전용 세 과제를 개별 칸에 나누고 Fleet에 상태·요약을 모으는 데모라고 패키지 문서가 설명한다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 로컬 파일(`media/pi-toolkit.webm`) 15초·55초 프레임 OCR 확인: `pi --extension ./packages/herdr-subagents/extensions/herdr-subagents.ts --model pudu/gpt-5.6-sol` 실행, 실제 입력 `Use herdr_subagents to run a foreground read-only batch with concurrency 3... API, Recovery, and Tests` 확인, 55초 `API Recovery Tests completed - 3 settled` 표시. | 요구사항·제약·남은 질문을 세 조사자에게 따로 맡겨 줘. | 세 상태가 완료된 뒤 각 근거가 같은 요약에 모이는지 본다. |
| **X11** · @RiverAi7z (영상 · 30.47초)<br>[X 원문](https://x.com/RiverAi7z/status/2095423739253112901) | **지휘·워커 명시**<br>근거: X 게시자 원문·설명 기준 | 메인 Pi가 독립 백그라운드 탭의 Pi 워커에 GitHub·X 자료 수집을 나눈다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(5.48초, 21.94초) 관찰: 서로 다른 터미널 출력과 텍스트 진행을 확인했다. 수집처와 하네스 종류는 게시물·후속 설정에서 확인했다. / 4K 원본 전 구간 장면 대조는 [RIVER-DEMO.md](RIVER-DEMO.md) 참고 | GitHub 문서와 X 사용기를 각자 읽고 링크·주장을 하나씩 가져와 줘. | 메인이 응답 가능한 동안 독립 탭이 동작하고 출처 두 개가 합쳐지는지 본다. |
| **X22** · @Jilles (영상 · 32초)<br>[X 원문](https://x.com/Jilles/status/2075776811787505672) | **지휘 명시**<br>근거: X 게시자 원문·설명 기준 | pi-herdr-squad의 메인 Pi가 읽기 전용 조사자를 새 Herdr 탭에 띄워 상태를 회수한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(5.76초, 23.05초) 관찰: 서로 다른 터미널 출력과 조사 텍스트를 확인했다. 읽기 전용 권한은 본문 설명이다. | 파일을 변경하지 말고 입력 자료에서 요구사항 한 개와 근거 문장을 찾아 줘. | 조사자의 보고가 메인에 돌아오고 입력 파일 변경이 없는지 본다. |

---

## 장르 B · 구현과 교차 리뷰 (만드는 방과 검토하는 방 나누기)

코드를 고치는 작업자(구현자)와 그 결과를 검수하는 작업자(리뷰어)를 서로 다른 임시 작업방(worktree)과 방(탭)으로 나눠 돌리는 시연들입니다. `run.py --scenario B`와 짝이 맞습니다.

> 이 장르에는 외부 **9건**, X 관련 **6건**이 들어 있습니다. (교차 게시·같은 저장소 다중 클립 여부는 각 행 메모를 참고해 주세요.)

| 번호 · 출처 · 로컬 파일 | Pi 근거 | 역할 · 확인 수준 · 관찰 메모 | 1줄 재연 입력 | 관찰점 |
|---|---|---|---|---|
| **E01** · Pi Agent 多智能体实战：用 pi-herdr-agents 搭建 AI 团队｜subagent 自定义 + workflow 工作流编排｜旅行规划与 3D 赛车开发全流程教程｜附可复用开源配置 (31분 18초)<br>[원문](https://www.youtube.com/watch?v=y1TXjYlRjBU) · 로컬 파일 없음(유튜브 원문) | **지휘·워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | 역할별 Pi 팀이 밴쿠버 일정 HTML과 레이싱 예제를 만들고 부모가 자식 상태를 추적한다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 밴쿠버 하루 일정 HTML과 검토를 별도 워커에게 맡겨 줘. | HTML 산출물과 검토 회신이 분리되는지 본다. |
| **E20** · 제목 미확인 (1분 01초)<br>[원문](https://www.reddit.com/r/PiCodingAgent/comments/1x1jrjq/pi_herdsman_update_from_async_subagents_to/) · [직접 미디어](https://v.redd.it/q147ohpwmfuh1/CMAF_1080.mp4?source=fallback) · [교차글 2](https://www.reddit.com/r/herdr/comments/1x2dot6/pi_herdsman_update_coordinating_multiple_pi/) · [교차글 3](https://www.reddit.com/r/OpenSourceAI/comments/1x2drh0/pi_herdsman_update_opensource_multiagent_coding/) | **지휘·워커 명시**<br>근거: 게시자가 같은 작업을 설명하고 세 영상 길이가 같아 한 시연으로 묶음. 파일 동일성 미검증. | 게시자 설명에 따르면 Pi Manager가 노트 앱 기능 두 개를 Lead에게 분배하고, 각 Lead가 자체 worktree에서 구현 에이전트를 지휘한다.<br>· 확인: Arctic Shift의 Reddit 영상 메타데이터 3건 대조<br>· 메모: 전체 재생 미관람(파일 형식·길이 및 작성자 설명 기준) | 노트 검색과 즐겨찾기를 각각 한 Lead에 맡기고, 별개 worktree에서 구현자 결과를 회수해 줘. | 기능별 Lead와 구현자를 구분하고 두 변경 결과가 어느 worktree에 있는지 본다. |
| **E08** · Pi Herdsman · Manager→Lead→Agent README GIF (3초)<br>[원문](https://github.com/user-attachments/assets/e1355ace-aaba-418e-a1d0-1246f1840fc6) · [저장소](https://github.com/boadij/pi-herdsman) | **계층 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Pi Herdsman 저장소가 Manager→Lead→Agent 실시간 데모로 소개하는 GIF다. Reddit 녹화는 노트 앱 기능 두 개의 분배를 설명한다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 전체 재생 미관람(파일 형식·길이 및 작성자 설명 기준) | 노트 검색과 정렬을 서로 다른 Lead에 맡기고 각각 구현·검증 보고를 받아 줘. | 기능별 worktree와 Lead의 확인 결과가 유지되는지 본다. |
| **E10** · herdr-orchestrate · 전 Pi 레인 50초 편집 GIF (50초)<br>[원문](https://github.com/alexhooi/herdr-orchestrate/raw/main/demo-pi.gif) · [저장소](https://github.com/alexhooi/herdr-orchestrate) | **Pi 워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | alexhooi가 Sol 백엔드·Kimi UI의 Pi 레인과 교차 검토·브라우저 검증·병합을 26분 무인 실행의 편집본으로 공개했다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 로컬 파일(`media/all-pi-lanes.gif`) 15초·45초 프레임 OCR 확인: 15초 Splitwise-lite·`HERD_WORKSPACE=w4N`·`impl-sol state=review`·`git diff --stat server.py`·`bg 1 running = 1 done`, 45초 `127.0.0.1:8791` 브라우저 자동 검증(`browser_new_page`, `browser_list_pages`)·`bg 7 done` 표시. | 데이터 함수와 화면을 별도 레인에서 구현한 뒤 제3자가 브라우저로 검토하게 해 줘. | 두 구현 결과와 리뷰 의견이 모인 다음 병합되는지 본다. |
| **E21** · Pi Cowboy · MP4 (12.61초)<br>[원문](https://github.com/user-attachments/assets/a063b266-9079-4e3a-adcf-8ca78711bba1) · [저장소](https://github.com/electric-dragon-80000v/pi-cowboy) | **워커 명시**<br>근거: RIVER-DEMO.md의 표본 관찰 기록 | Claude·Codex·Pi가 각 worktree에서 빈 Markdown 파일을 만드는 혼합 워커 시연이다.<br>· 확인: MP4 길이와 SHA-256 직접 확인<br>· 메모: 표본 관찰 인용: 약 7초에 Codex가 hello-from-codex.md 커밋을 보고하고 약 11초에 Pi가 hello-from-pi.md의 크기 0바이트와 커밋을 보고한다. | 워커별 worktree에서 hello-from-<워커>.md를 빈 파일로 만들고 커밋한 뒤 보고해 줘. | 각 worktree에서 git log -1 --name-only로 파일명을, wc -c로 크기를 확인한다. |
| **X26** · @ivanfioravanti (영상 · 15초)<br>[X 원문](https://x.com/ivanfioravanti/status/2119921810267636201) | **워커 명시**<br>근거: X 게시자 원문·설명 기준 | Fable이 계획하고 네 Pi·DeepSeek 워커가 구현한다. Claude Code·Opus가 PR을 검토한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(2.7초, 10.8초) 관찰: 여러 출력 창과 오른쪽 격자 배치를 확인했다. 모델과 세부 역할은 작성자가 밝혔다. | 독립된 네 함수에 워커를 배정하고 별도 검토자가 변경 목록을 확인하게 해 줘. | 구현자와 검토자가 분리되고 파일 담당이 겹치지 않는지 본다. |
| **X27** · @oscabriel (영상 · 1분 00초)<br>[X 원문](https://x.com/oscabriel/status/2076783677552652456) | **워커 명시**<br>근거: X 게시자 원문·설명 기준 | Claude Code의 Fable이 worktree별 Pi·GPT-5.6-Sol 워커를 띄우고 회신을 받아 리뷰한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(10.81초, 43.22초) 관찰: 여러 칸의 출력과 뒤쪽의 결과 텍스트가 보인다. | 기능과 테스트에 다른 worktree를 주고 Fable 역할의 리더에게 각각 보고해 줘. | 리더가 두 diff를 읽고 승인·반려 근거를 남기는지 본다. |
| **E13** · Herdr Gives You Full Control Over Multiple AI Agents (11분 37초)<br>[원문](https://www.youtube.com/watch?v=ZMehQM2sEjI) · 로컬 파일 없음(유튜브 원문) | **선택 지원**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Owain Lewis의 /ticket이 이슈별 탭·브랜치·worktree를 만들고 워커에 구현을 맡긴다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 예제 이슈 번호 하나에 독립 브랜치와 워커를 배정해 줘. | 구현 보고에 같은 이슈와 브랜치가 남는지 본다. |
| **X04** · @eliasstravik (영상 · 15초)<br>[X 원문](https://x.com/eliasstravik/status/2110815273305682291) · [인용글](https://x.com/eliasstravik/status/2115561860879777807) | **선택 지원**<br>근거: X 게시자 원문·설명 기준 | 보드의 작업을 worktree별 워커에 배정하고 두 번째 에이전트가 변경을 검토한다. Pi는 워커 선택지다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(2.7초, 10.8초) 관찰: 보드 소개와 승인 화면을 포함한 짧은 제품 시연. / 원 게시물 미디어 ID(`2110813220969558016`) 기준 1건 집계(인용 경로 포함 총 2개 글 연결) | 버튼 문구 변경 카드를 만들어 구현자와 별도 리뷰어를 붙여 줘. | 리뷰가 통과될 때까지 카드가 병합 대기 상태인지 본다. |
| **X05** · @eliasstravik (영상 · 18.60초)<br>[X 원문](https://x.com/eliasstravik/status/2115561860879777807) | **선택 지원**<br>근거: X 게시자 원문·설명 기준 | shepherdr v2의 프로젝트별 조율자가 작업을 만들고 워커와 검토자를 배정한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(3.35초, 13.39초) 관찰: 컴퓨터·휴대폰 UI와 대화 입력을 소개하는 화면. | 모바일 요청으로 오탈자 카드 하나를 만들고 승인 대기까지 보내 줘. | 카드의 worktree와 검토 결과가 같은 작업에 연결되는지 본다. |
| **E14** · Zenn(shunk031) · 첫째 GIF (다른 탭 Codex 워커) (1분 00초)<br>[원문](https://static.zenn.studio/user-upload/deployed-images/afa7ca8fe1de11639f7bc395.gif) · [Zenn 원글](https://zenn.dev/shunk031/articles/herdr-orchestrate-workers-skill) | **미명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Zenn의 첫 GIF는 다른 탭의 Codex 워커가 hello.txt를 만들고 탭을 정리하는 사례다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 전체 재생 미관람(파일 형식·길이 및 작성자 설명 기준) | 워커에게 hello.txt 생성을 요청하고 결과 확인 뒤 탭을 정리해 줘. | 실제 파일 확인이 탭 정리보다 먼저인지 본다. |
| **X01** · @sunny_b11 (GIF · 4초)<br>[X 원문](https://x.com/sunny_b11/status/2121598676028227790) | **미명시**<br>근거: X 게시자 원문·설명 기준 | Artu가 작업을 나누고 Bunny·Codex가 구현, Devin이 PR 검토, Grok이 조사한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(0.72초, 2.88초) 관찰: Herdr와 모델 로고를 이은 역할 배치도. 실제 작업 화면은 두 표본에 없다. | PR 요약기의 요구사항 하나를 구현자와 리뷰어에게 나누고 리더가 두 보고를 모아 줘. | 구현 diff와 리뷰 의견이 서로 다른 작성자로 돌아오는지 확인한다. |
| **X12** · @RiverAi7z (영상 · 22.40초)<br>[X 원문](https://x.com/RiverAi7z/status/2092925979094405506) | **미명시**<br>근거: X 게시자 원문·설명 기준 | Grok·Claude Opus·Codex가 각자 안을 작성하고 상호 검토한 뒤 메인이 종합한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(4.03초, 16.13초) 관찰: 작업 공간이 여러 출력 칸으로 바뀐다. 모델별 판단 내용은 본문 근거다. | 입력 검증 함수의 구현안 두 개를 서로 리뷰하고 한 안을 골라 줘. | 초안·교차 검토·최종 선택의 작성자를 구별한다. |
| **E11** · Herdr: Beginner To Advanced in 15 min (Basics, Multi-Agent, Remote Machines…) (15분 44초)<br>[원문](https://www.youtube.com/watch?v=WTmCkYMelIU) · 로컬 파일 없음(유튜브 원문) | **미확인**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Opus 5.5 리드와 워커 넷, Codex 및 컴퓨터 사용 에이전트를 설명하는 강좌다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 구현자와 화면 검토자를 나눠 버튼 한 개의 동작을 검증해 줘. | 리더가 워커 결과와 검토 결과를 각각 받는지 본다. |
| **E17** · Herdr: Run Parallel AI Agents with Tidewave (9분 24초)<br>[원문](https://www.youtube.com/watch?v=MVFwvr1MPqo) · 로컬 파일 없음(유튜브 원문) | **미확인**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Tidewave 시연에서는 worktree와 서버 포트를 분리하고 브라우저 문맥을 Phoenix 앱의 OpenCode에 넘긴다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 페이지 상태 설명을 워커에게 전달해 수정안 하나를 받아 줘. | 작업별 포트와 수정 대상 화면을 구분한다. |

---

## 장르 C · 운영·원격·체크포인트 인계 (오래 도는 작업과 알림·인계)

작업이 끝났을 때 완료 알림(훅·웹훅)으로 다음 단계를 깨우거나, 휴대폰·다른 컴퓨터(SSH·원격)에서 작업을 이어받고 인계하는 운영 시연들입니다. `run.py --scenario C`와 연결됩니다.

> 이 장르에는 외부 **7건**, X 관련 **13건**이 들어 있습니다. (교차 게시·같은 저장소 다중 클립 여부는 각 행 메모를 참고해 주세요.)

| 번호 · 출처 · 로컬 파일 | Pi 근거 | 역할 · 확인 수준 · 관찰 메모 | 1줄 재연 입력 | 관찰점 |
|---|---|---|---|---|
| **E03** · Pi Coding Agent + Herdr: Long-Running AI Agent Loops (9분 09초)<br>[원문](https://www.youtube.com/watch?v=u2sbzYgREtQ) · [저장소](https://github.com/joelhooks/pi-bellwether) · 로컬 파일 없음(유튜브 원문) | **지휘·워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Joel Hooks가 Pi Bellwether로 칸을 다루고 Pi Intercom·Pi Until로 통지와 반복 작업을 연결한다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 교차 게시 대조: [X32](https://x.com/joelhooks/status/2102111971172855998)와 같은 시연(작성자가 같은 시연의 YouTube 링크를 제시했다. X 549.033초와 YouTube 표시 549초가 일치한다. 플랫폼 간 동일 파일 또는 재인코딩 여부는 미확인이다.) / 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 후속 워커에 작은 작업을 보내고 완료 메시지로 다음 턴을 시작해 줘. | 실행 종료와 다음 지시가 연결되는지 본다. |
| **E09** · Pi Herdsman · 초기 docs GIF (7초)<br>[원문](https://github.com/boadij/pi-herdsman/raw/main/docs/assets/demo.gif) · [저장소](https://github.com/boadij/pi-herdsman) | **지휘·워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | 초기 Herdsman GIF는 리드 Pi가 비동기 워커에 코딩을 맡기는 그림으로 소개된다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 전체 재생 미관람(파일 형식·길이 및 작성자 설명 기준) | 리드는 대화를 유지하고 워커가 끝나면 한 줄 결과를 받게 해 줘. | 상주 리드에 완료 알림이 돌아오는지 본다. |
| **X25** · @joelhooks (영상 · 1시간 33분 49초)<br>[X 원문](https://x.com/joelhooks/status/2076903279536259372) | **지휘·워커 명시**<br>근거: X 게시자 원문·설명 기준 | 한 Pi가 이슈를 읽고 다른 Pi 칸에 다음 지시를 보낸다. 작성자 챕터는 55분 38초다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(3338초, 3346초) 관찰: 55:38과 55:46에서 터미널 한 칸이 좌우로 나뉜 화면을 확인했다. 전달 방향은 챕터·본문 근거다. / 작성자 챕터 55:38 기준 표본 확인(전체 1시간 33분 미재생) | 열린 이슈 하나를 워커에 맡기고 완료 상태를 받은 뒤 다음 이슈를 골라 줘. | 다음 지시가 첫 작업의 종료 이후 나오는지 본다. |
| **X32** · @joelhooks (영상 · 9분 09초)<br>[X 원문](https://x.com/joelhooks/status/2102111971172855998) · [본인 답글](https://x.com/joelhooks/status/2102112875104145467) · [저장소: pi-bellwether](https://github.com/joelhooks/pi-bellwether) · [저장소: pi-until](https://github.com/joelhooks/pi-until) | **지휘·워커 명시**<br>근거: X 게시자 원문·설명 기준 | 작성자 설명에서 Pi 세션은 장기 작업을 이어 간다. pi-bellwether가 패인과 작업공간을 관리하고 pi-until이 반복과 감시를 맡는다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(99초, 395초) 관찰: 99초에 여러 칸에 Intercom 메시지와 UNTIL 점검이 보인다. 395초에는 왼쪽 검증 출력과 오른쪽 시간 초과 메시지·후속 점검이 보인다. / 교차 게시 대조: [E03 YouTube](https://www.youtube.com/watch?v=u2sbzYgREtQ)와 같은 시연(작성자가 같은 시연의 YouTube 링크를 제시했다. X 549.033초와 YouTube 표시 549초가 일치한다. 플랫폼 간 동일 파일 또는 재인코딩 여부는 미확인이다.) | 검토 워커에게 PR 상태를 확인시킨 뒤 대기 중이면 한 번만 재확인해 줘. | 워커 회신, 다음 점검 조건, 시간 초과 표시를 확인한다. |
| **E07** · modem-dev/pi-herdr-subagents 데모 (MP4, 제목 미기재) (1분 02초)<br>[원문](https://github.com/user-attachments/assets/a016390a-4d6a-4a74-ad72-293f0d1b5c2f) · [저장소](https://github.com/modem-dev/pi-herdr-subagents) | **부모·자식 설계**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | modem-dev의 Pi 서브에이전트 데모. 저장소는 자식이 완료되면 부모를 깨우는 방식을 설명한다. 영상의 구체적인 과제는 미확인이다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 로컬 파일(`media/modem-pi-subagents.mp4`) 2초·8초 프레임 OCR 확인: 2초 자막 `Prompt your orchestrator`, 8초 자막 `Orchestrator coordinates`와 실제 입력 `orchestrate a docs improvement for this repo, the pi-herdr-subagents extension. Start by spawning the planner subagent...` 확인. | 명명한 자식에게 한 줄 결과를 요청한 뒤 부모의 완료 알림을 확인해 줘. | 결과 전달과 단순 idle 표시를 구별한다. |
| **X23** · @Howaboua (영상 · 11분 14초)<br>[X 원문](https://x.com/Howaboua/status/2087232392209531166) | **지휘 명시**<br>근거: X 게시자 원문·설명 기준 | 마스터 Pi가 워커 배치 위치와 이름을 정하고 완료 답변이나 차단 알림을 받는다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(121.38초, 485.51초) 관찰: 발표자와 터미널이 보이고 뒤쪽 표본에는 여러 칸이 열린다. | 기존 칸을 관찰 대상으로 등록하고 새 탭 워커에게 요약을 맡겨 줘. | 마스터가 워커 위치와 최초 지시, 완료 답변을 함께 식별하는지 본다. |
| **X24** · @Howaboua (영상 · 42분 01초)<br>[X 원문](https://x.com/Howaboua/status/2088284804982710344) | **지휘 명시**<br>근거: X 게시자 원문·설명 기준 | 같은 작성자의 음성 제어·Shepherdr·LAN 원격 UI 후속 녹화다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(453.79초, 1815.16초) 관찰: 터미널 옆에 음성 UI와 파형이 나타난다. | 두 워커 중 이름을 지정한 한 세션에만 음성 지시를 보낸다고 가정해 줘. | 대상 세션과 회신이 섞이지 않는지 본다. |
| **E05** · Herdr Crash Course — Step-by-Step Setup (16분 43초)<br>[원문](https://www.youtube.com/watch?v=Ct-mtWqV3Ro) · 로컬 파일 없음(유튜브 원문) | **워커 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | tau가 Herdr 안에 Pi 세션을 만들고 hello world 작업을 지시하는 과정이 자막에 나온다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 새 Pi 세션에 hello world 한 줄을 요청하고 회신을 받아 줘. | 부모와 Pi 작업자의 출력 위치를 비교한다. |
| **X15** · @OnewKonew (영상 · 30초)<br>[X 원문](https://x.com/OnewKonew/status/2115701609774698746) | **워커 명시**<br>근거: X 게시자 원문·설명 기준 | Grok Bot이 지시 후 턴을 끝내고 상주 Pi가 완료 훅으로 봇을 깨워 REPORT.md를 전달한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(5.4초, 21.6초) 관찰: 봇의 턴 종료와 연관 작업의 세션 유지를 설명하는 슬라이드. | Pi에 한 문장 요약을 맡기고 완료 보고가 도착할 때만 리더를 깨워 줘. | 폴링 없이 작업당 한 번 알림이 생기고 결과가 남는지 본다. |
| **X33** · @Michaelzsguo (영상 · 32.93초)<br>[X 원문](https://x.com/Michaelzsguo/status/2093445508236820786) | **워커 명시**<br>근거: X 게시자 원문·설명 기준 | 작성자 설명에서 MacBook Pro의 Claude Code가 지휘한다. Oracle VPS의 Codex는 GitHub 저장소를, Raspberry Pi 5의 Codex는 OpenClaw·Hermes를 관리한다. Omarchy의 중첩 Herdr에서는 Codex가 Qwen 모델을 쓰는 Pi Agent를 감독한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(6초, 24초) 관찰: 6초와 24초 모두 터미널 네 칸이 보인다. 6초의 사양 요청에 이어 24초에는 여러 칸에 CPU·메모리·운영체제 출력이 보인다. 원격 연결 경로와 감독 관계는 게시자 설명에 근거한다. / 주의: 왼쪽 아래 Raspberry Pi 5는 기기명이며 코딩 에이전트 Pi가 아님 | 두 호스트에서 사양을 조회하고 한 호스트에서는 감독자가 Pi 워커의 결과를 받아 전달하게 해 줘. | 보고마다 호스트와 실행자를 확인한다. Raspberry Pi 기기와 Pi 코딩 에이전트를 구분한다. |
| **E04** · Herdr App 最强可定制多智能体协作平台｜你的Herdr它不一样？！｜Herdr App 使用方法详解｜Herdr App 管理多工作站智能体团队｜Herdr App 定制专属工作台 (21분 39초)<br>[원문](https://www.youtube.com/watch?v=Va9KIu2dGBI) · 로컬 파일 없음(유튜브 원문) | **워커 기동 명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Herdr App에서 오른쪽 칸에 Pi Agent를 띄우고 trip-coordinator 정의를 읽는다고 설명한다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 여행 조율자 정의를 읽은 세션에 일정 초안을 인계해 줘. | 세션 이름과 역할 정의, 인계받은 작업이 일치하는지 본다. |
| **X28** · @dgalarza (영상 · 1분 24초)<br>[X 원문](https://x.com/dgalarza/status/2111804695807230037) | **참여 명시**<br>근거: X 게시자 원문·설명 기준 | worktree와 작업공간을 함께 만든 뒤 Codex·Claude Code·Pi가 같은 터미널에서 서로 지시한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(15.1초, 60.41초) 관찰: ‘Worktree and workspace in one step’에서 세 에이전트 창으로 전환된 표본을 확인했다. | 새 worktree 이름을 담은 짧은 작업서를 만들고 다음 세션에 전달해 줘. | 작업명·worktree·회신 대상이 끝까지 일치하는지 본다. |
| **E15** · Zenn(shunk031) · 둘째 GIF (좌우 칸 DONE 회수) (38초)<br>[원문](https://static.zenn.studio/user-upload/deployed-images/b77fac3bd37ba16e42663130.gif) · [Zenn 원글](https://zenn.dev/shunk031/articles/herdr-orchestrate-workers-skill) | **미명시**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Zenn의 둘째 GIF는 좌우 칸에서 워커의 DONE이 부모 입력으로 돌아온 뒤 워커 칸을 닫는 사례다.<br>· 확인: 미디어 파일 형식·길이 확인<br>· 메모: 전체 재생 미관람(파일 형식·길이 및 작성자 설명 기준) | 오른쪽 워커가 DONE과 결과를 반환하면 왼쪽 부모가 종료를 기록하게 해 줘. | 부모 수신과 오른쪽 칸 종료 시점을 구별한다. |
| **X02** · @herdrdev (영상 · 30.37초)<br>[X 원문](https://x.com/herdrdev/status/2097048015303229936) · [인용글](https://x.com/Voxyz_ai/status/2097070213250372025) · [인용글](https://x.com/danielbergholz/status/2097333098513826032) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 공식 0.9.0 소개. 하나의 클라이언트가 여러 머신의 에이전트·프로젝트를 표시한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(5.47초, 21.86초) 관찰: 기능 목록과 데스크톱 앱 화면. 개별 에이전트 간 메시지는 판독하지 못했다. / 원 게시물 미디어 ID(`2097038215244824576`) 기준 1건 집계(인용 경로 포함 총 2개 글 연결) | 두 가상 머신 A·B의 작업 상태를 한 목록에 모아 줘. | 같은 작업 이름에도 머신과 세션을 구분할 수 있는지 본다. |
| **X03** · @siabarrier69 (영상 · 34초)<br>[X 원문](https://x.com/siabarrier69/status/2127913181146390640) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 사내 조사·보고서의 다섯 모델 순차 연결을 줄이고 리더는 마일스톤에서 검토한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(6.12초, 24.48초) 관찰: 단계별 연결과 Grok Bot 역할을 설명하는 한국어 슬라이드. | 자료 조사와 PPT 초안을 분리하고 조사 완료 시점에만 사람에게 검토를 요청해 줘. | 중간 승인 횟수와 어느 결과가 다음 단계로 전달됐는지 센다. |
| **X09** · @zezenta0x128 (영상 · 56초)<br>[X 원문](https://x.com/zezenta0x128/status/2130173498169737284) | **미명시**<br>근거: X 게시자 원문·설명 기준 | WhatsApp으로 개인 데스크톱과 회사 VPS의 Herdr 에이전트를 조작한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(10.08초, 40.32초) 관찰: 에이전트별 채팅과 질문 응답 UI가 보인다. | 데스크톱·VPS 작업 중 하나만 골라 결정 요청에 답해 줘. | 답변이 요청을 낸 세션으로만 돌아가는지 본다. |
| **X13** · @miyagawa (영상 · 29초)<br>[X 원문](https://x.com/miyagawa/status/2113515792948158772) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 상주 참모가 다른 Herdr 에이전트를 기동하고 진행 상황을 추적한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(5.22초, 20.88초) 관찰: 음성 파형과 일본어 자막이 있는 오디오 클립. 터미널 실행 장면은 표본에 없다. | 회의 메모 한 줄로 작업 지시문을 만들어 새 담당자에게 넘겨 줘. | 참모가 전달한 지시와 돌아온 결과에 같은 작업명이 있는지 본다. |
| **X14** · @miyagawa (영상 · 1분 05초)<br>[X 원문](https://x.com/miyagawa/status/2123937148974055464) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 참모가 비대화형 호출에 실패하면 에이전트를 직접 띄워 프롬프트를 전달한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(11.67초, 46.67초) 관찰: 한 작업 화면과 나뉜 터미널 화면을 확인했다. | 비대화형 실행을 실패로 가정하고 체크포인트에서 대화형 워커에게 넘겨 줘. | 같은 과제가 두 번 실행되지 않는지 본다. |
| **X19** · @herdrdev (영상 · 1분 10초)<br>[X 원문](https://x.com/herdrdev/status/2115841188661952978) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 공식 herdr-core 소개. 에이전트 기동·상호 통신과 외부 앱에서의 터미널 연결을 설명한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(12.63초, 50.52초) 관찰: 터미널 목록과 서로 통신한다는 자막, 입력·출력이 보인다. | 두 세션에 서로 다른 이름을 주고 한쪽 질문에 다른 쪽이 답하게 해 줘. | 답변이 최초 요청 세션에 돌아오는지 본다. |
| **E12** · Kullandığım En İyi AI Orkestrasyon Aracı: Herdr Desktop (7분 39초)<br>[원문](https://www.youtube.com/watch?v=b85ThZsJFrE) · 로컬 파일 없음(유튜브 원문) | **미확인**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | 터키어 Herdr Desktop 강좌에서 Claude에 Codex 인계를 요청한다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | Claude 역할에 미완료 항목을 정리시켜 Codex 역할에게 전달해 줘. | 다음 세션에서 원래 요청의 조건이 유지되는지 본다. |

---

## 장르 D · 참관 전용 (화면 구경·도구 비교·단순 병렬 실행)

여러 에이전트를 한 화면에 띄워 두거나 원격 화면·도구 비교를 보여 주는 영상들입니다. 에이전트끼리 직접 일을 맡기고 결과를 회수하는 장면까지는 원문이나 표본에서 확인되지 않아 참관용으로 따로 모았습니다.

> 이 장르에는 외부 **3건**, X 관련 **9건**이 들어 있습니다. (교차 게시·같은 저장소 다중 클립 여부는 각 행 메모를 참고해 주세요.)

| 번호 · 출처 · 로컬 파일 | Pi 근거 | 역할 · 확인 수준 · 관찰 메모 | 1줄 재연 입력 | 관찰점 |
|---|---|---|---|---|
| **X29** · @max_grev (영상 · 36초)<br>[X 원문](https://x.com/max_grev/status/2109427651027083373) | **참여 명시**<br>근거: X 게시자 원문·설명 기준 | Maestro에서 Codex·Claude Code·Pi 세션을 Herdr가 관리한다. Pi의 개별 수행 과제는 미기재.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(6.48초, 25.92초) 관찰: 휴대 장치의 원형 화면에서 아이콘과 텍스트 응답을 확인했다. | Maestro의 세션 선택과 응답 표시를 따라 본다. | 세션 관리를 확인한 것과 Pi가 작업을 위임한 것을 구별한다. |
| **X30** · @max_grev (영상 · 32.87초)<br>[X 원문](https://x.com/max_grev/status/2109088460082684310) · [인용글](https://x.com/max_grev/status/2109427651027083373) | **참여 명시**<br>근거: X 게시자 원문·설명 기준 | Maestro에서 대화를 선택하고 버튼을 눌러 에이전트에 말하는 초기 기기 시연이다. Herdr 연결 설명은 후속 글에 있다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(5.92초, 23.66초) 관찰: 실외에서 손에 든 원형 장치의 화면이 바뀐다. / 원 게시물 미디어 ID(`2109085555208470528`) 기준 1건 집계(인용 경로 포함 총 2개 글 연결) | 기기 선택 화면을 후속 연결 설명과 함께 본다. | 어떤 프로토콜 설명이 Pi에 명시적으로 적용되는지 본다. |
| **X31** · @rubs_murga (영상 · 3.23초)<br>[X 원문](https://x.com/rubs_murga/status/2128206160331477025) | **참여 명시**<br>근거: X 게시자 원문·설명 기준 | Tailscale로 연결한 두 컴퓨터에서 Herdr와 Pi를 구동하고 개인 노트북으로 감시한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(0.58초, 2.33초) 관찰: 노트북·모니터 화면을 비춘 매우 짧은 영상이다. | 두 컴퓨터와 감시 장치를 찾아본다. | 작성자가 장래 계획으로 적은 자동 조사와 현재 모니터링을 구별한다. |
| **E18** · Herdr: Managing Agents Like A Power User (19분 46초)<br>[원문](https://www.youtube.com/watch?v=a5uUuBYrTOQ) · 로컬 파일 없음(유튜브 원문) | **언급만**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | NeuralNine 오프닝에서 Pi·Codex·OM·Claude가 함께 언급된다. 구체적인 Pi 지휘 경로는 미확인이다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 14분 31초 부근에서 지시 발신자와 수신자를 찾아본다. | 하네스 이름과 실제 작업 배정의 증거를 구별한다. |
| **X07** · @Jilles (영상 · 6분 37초)<br>[X 원문](https://x.com/Jilles/status/2071659646222303332) | **언급만**<br>근거: X 게시자 원문·설명 기준 | Codex·Claude Code·Pi 병렬 운영자를 위한 Herdr 소개. Pi에 배정한 과제는 명시되지 않는다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(71.38초, 285.53초) 관찰: 사이드바가 있는 터미널과 세션 화면이 보인다. | 작업 중·대기 중 상태를 구분해 표시하는 위치를 찾아본다. | 동시 표시와 에이전트 간 위임의 증거를 구별한다. |
| **X06** · @SteveEdson (GIF · 6초)<br>[X 원문](https://x.com/SteveEdson/status/2121177646314787317) | **미명시**<br>근거: X 게시자 원문·설명 기준 | Fable로 Herdr 데스크톱 에이전트 조작용 3D 화면을 만들었다고 설명한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(1.08초, 4.32초) 관찰: 3D 사막과 차량이 보인다. 워커 배정이나 메시지는 확인되지 않는다. | 첨부 GIF를 열고 차량 화면과 에이전트 상태 표식을 찾아본다. | 조작 UI와 실제 작업 완료를 구별한다. |
| **X08** · @lovyan03 (영상 · 38.40초)<br>[X 원문](https://x.com/lovyan03/status/2130164511265235442) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 외부 노트북에서 집 Mac의 Herdr에 SSH 접속하고 외부 장치의 USB를 사용한다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(6.91초, 27.65초) 관찰: 터미널을 띄운 노트북과 연결된 장치가 보인다. | 영상에서 개발 호스트와 장치를 연결한 쪽을 각각 표시한다. | 원격 화면 접속과 워커 간 인계를 구별한다. |
| **X10** · @maxdotvue (영상 · 7.38초)<br>[X 원문](https://x.com/maxdotvue/status/2127851870727381218) | **미명시**<br>근거: X 게시자 원문·설명 기준 | herdr-core로 에이전트를 띄운다는 짧은 본인 보고. 과제는 미기재.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(1.33초, 5.31초) 관찰: 왼쪽 목록과 나란히 열린 에이전트 창이 보인다. | 두 창의 이름과 현재 표시 상태를 읽는다. | 두 세션의 존재와 실제 인계 여부를 따로 판단한다. |
| **X18** · @GPTaku (영상 · 1분 17초)<br>[X 원문](https://x.com/GPTaku/status/2121574958803632518) | **미명시**<br>근거: X 게시자 원문·설명 기준 | Grok Bot과 Mac Studio Claude Code가 Herdr용 Whosup의 Windows 지원 수정을 진행했다는 사용기다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(13.91초, 55.66초) 관찰: 한국어 설명이 붙은 화면 녹화. 본문이 말하는 커밋은 판독하지 못했다. | 영상에서 수정 대상과 지시를 보낸 도구 이름을 찾아본다. | Herdr용 도구를 고친 사실과 Herdr가 수정 작업을 지휘했다는 주장을 구별한다. |
| **X20** · @OLDPANN (영상 · 5분 02초)<br>[X 원문](https://x.com/OLDPANN/status/2130146742545060185) | **미명시**<br>근거: X 게시자 원문·설명 기준 | Herdr·T3 Code·Orca·Paseo의 상태 관리·원격·협업 기능 비교다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(54.34초, 217.37초) 관찰: T3 Code 화면과 네 제품의 공통점 슬라이드가 보인다. | 네 도구 가운데 Herdr를 설명하는 구간을 찾는다. | 다른 도구 화면을 Herdr 기능의 증거로 쓰지 않는다. |
| **E16** · Aprenda Herdr em 6 minutos (6분 16초)<br>[원문](https://www.youtube.com/watch?v=Rjgxo1vLVUE) · 로컬 파일 없음(유튜브 원문) | **미확인**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | Daniel Bergholz가 CourseShelf worktree에서 Claude 두 세션을 병렬 실행한다. 상호 지시는 미확인이다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 두 세션의 worktree 표시를 찾아본다. | 동시 실행만으로 상호 리뷰를 단정할 수 있는지 본다. |
| **E19** · 一个人如何同时管理 5 个 AI Coding Agent？实测 Herdr 团队利器 ｜ Herdr 使用详细教程 (19분 03초)<br>[원문](https://www.youtube.com/watch?v=HhzrW5IsF_k) · 로컬 파일 없음(유튜브 원문) | **미확인**<br>근거: AI 검색 도구(Grok)가 찾아 요약한 영상 설명·자막 발췌 (영상은 직접 재생하지 않음) | 다섯 에이전트를 관리하는 Herdr 중국어 강좌다. 제목·게시물만으로는 Pi 팀 여부가 불명확하다.<br>· 확인: 영상 페이지의 제목·길이 확인<br>· 메모: 영상 직접 재생 안 함(페이지 제목·길이 및 조사자 자막·설명 발췌 기준, 챕터 없는 구간 미확인) | 역할이 보이는 세션 하나를 찾아 이름을 적는다. | 동시 세션 수와 실제 인계 횟수를 구별한다. |

---

## 로컬 파일 프레임 OCR로 실제 입력·타임코드를 확인한 3편

아래 세 편은 인터넷 링크 설명만 읽은 것이 아니라, **이 폴더에 직접 받아 둔 로컬 영상 파일에서 지정한 초의 화면을 뽑아 글자(OCR)로 읽어 낸 기록**입니다. 단, 지정된 두 시점의 프레임만 읽었을 뿐 영상 전체를 처음부터 끝까지 재생해 관람한 것은 아니에요.

| 시연 · 로컬 파일 | OCR 확인 시점 | 로컬 프레임에서 직접 읽은 실제 입력·화면 증거 | 확인 한계 |
|---|---|---|---|
| **E06** · `@maxiaochao/pi-toolkit`<br>로컬: `media/pi-toolkit.webm` | **15초 · 55초** | **15초:** `pi --no-extensions ... --extension ./packages/herdr-subagents/extensions/herdr-subagents.ts --model pudu/gpt-5.6-sol` 실행 확인.<br>실제 입력: `"Use herdr_subagents to run a foreground read-only batch with concurrency 3. Create exactly three explorer tasks named API, Recovery, and Tests. Inspect packages/herdr-subagents/src/tool.ts, packages/herdr-subagents/src/reconcile.ts, and packages/herdr-subagents/tests/extension-contract.ts respectively. Return one concise sentence per task, then summarize all three findings in one line."`<br>`herdr_subagents_control list`로 `explorer`·`reviewer`·`worker` 역할 목록 표시.<br>**55초:** `herdr_subagents 3 tasks - concurrency 3` → `API Recovery Tests completed - 3 settled - concurrency 3` 완료 및 요약 작성 화면 확인. | 15초·55초 두 프레임 OCR 기준. 중간 실행 과정 전체는 미재생. |
| **E07** · `modem-dev/pi-herdr-subagents`<br>로컬: `media/modem-pi-subagents.mp4` | **2초 · 8초** | **2초:** 하단 자막 `Prompt your orchestrator`와 시작 화면 확인.<br>**8초:** 하단 자막 `Orchestrator coordinates`와 왼쪽 현황판 `herdr` 작업 중(`working`) 상태 확인.<br>실제 입력: `"I'd like you to orchestrate a docs improvement for this repo, the pi-herdr-subagents extension. Start by spawning the planner subagent to study the repo and create todos for two tasks: 1) a new section near the top of README.md explaining the concept of interactive subagents and listing the default subagents that ship with this setup, and 2) adding the modem logo and sponsorship info to the README, similar to modem-dev/hunk. Work autonomously; only stop to ask me something if you're blocked"` | 2초·8초 두 프레임 OCR 기준. 8초 이후 완료·부모 깨우기 장면은 미재생. |
| **E10** · `alexhooi/herdr-orchestrate`<br>로컬: `media/all-pi-lanes.gif` | **15초 · 45초** | **15초:** `Splitwise-lite` 웹 화면, `HERD_WORKSPACE=w4N`, `impl-sol state=review task="backend done, awaiting batch review" & git diff --stat server.py`, Chrome 자동 테스트 배너, 하단 `bg 1 running = 1 done` 확인.<br>**45초:** `127.0.0.1:8791`의 `Splitwise-lite`에서 `browser_new_page`, `browser_list_pages` 호출과 `Client-side validation blocked correctly with a clear...` 검증 문구, 하단 `bg 7 done` 확인. | 15초·45초 두 프레임 OCR 기준. 50초 전체 편집본의 나머지 구간 및 원본 26분 녹화는 미재생. |

---

## 2차 보강으로 새로 들어온 시연과 중복·누락 대조 정리

처음 정리한 1차 목록(X 148 원글·외부 20건) 이후 2차 대조에서 새로 확인해 반영한 시연 3건과, 중복이라서 따로 늘리지 않은 건들을 한자리에 모아 두었습니다.

### 1) 새로 보강한 시연 3건 피드백

- **X32 · `@joelhooks` (`pi-bellwether` · `pi-until`, 9분 09초)** — [X 원문](https://x.com/joelhooks/status/2102111971172855998) · [본인 답글](https://x.com/joelhooks/status/2102112875104145467)
  - **중복 대조:** 작성자가 본인 답글로 **E03 YouTube**([원문](https://www.youtube.com/watch?v=u2sbzYgREtQ), 549초) 링크를 직접 달아 두었고 길이도 549.033초로 맞습니다. **같은 시연의 교차 게시**로 표시해 두었습니다(단, 플랫폼 간 파일 동일성·재인코딩 여부는 미확인). 7월 장편 녹화인 **X25**([원문](https://x.com/joelhooks/status/2076903279536259372), 1시간 33분 49초)와는 글 번호와 길이가 다른 별도 시연입니다.
  - **표본 관찰:** X 로컬 영상의 **99초** 표본에서 여러 칸의 Intercom 메시지와 `UNTIL` 점검이, **395초** 표본에서 왼쪽 검증 출력과 오른쪽 시간 초과 메시지·후속 점검이 보였습니다.
- **X33 · `@Michaelzsguo` (4분할 원격 + 중첩 Herdr 안의 Pi Agent, 32.93초)** — [X 원문](https://x.com/Michaelzsguo/status/2093445508236820786)
  - **중복 대조:** 기존 1차 목록에 없던 완전한 새 시연입니다. 같은 작성자의 9월 게시물([원문](https://x.com/Michaelzsguo/status/2097469744370663483))은 `herdr machine add`를 소개하며 이 8월 원본을 인용한 별도 녹화라, 중복 집계하지 않고 '맥락 참고 1건'으로만 분리했습니다.
  - **표본 관찰과 주의점:** **6초** 표본의 사양 조회 요청에 이어 **24초** 표본에서 네 칸의 CPU·메모리·운영체제 출력이 보입니다. 단, **왼쪽 아래의 Raspberry Pi 5는 소형 컴퓨터 기기 이름이고, 코딩 에이전트 Pi는 오른쪽 아래 Omarchy의 중첩 Herdr 안에서 Qwen 모델로 돌아가는 쪽**입니다. 두 "Pi"를 헷갈리지 않으셔야 해요.
- **E21 · `Pi Cowboy` (혼합 하네스 worktree별 커밋, 12.61초)** — [원본 MP4](https://github.com/user-attachments/assets/a063b266-9079-4e3a-adcf-8ca78711bba1) · [저장소](https://github.com/electric-dragon-80000v/pi-cowboy)
  - **확인 근거:** 로컬 MP4 길이(12.61초)와 파일 지문(SHA-256 `1b52373a...`)을 직접 확인했습니다. 약 7초 Codex 커밋 보고와 약 11초 Pi 0바이트 커밋 보고는 [RIVER-DEMO.md](RIVER-DEMO.md)의 표본 관찰 기록에 근거합니다.

### 2) 중복·깨진 링크·추가 채널 누락 점검 결과

- **기존 일치로 중복 제외한 X 후보:** `@OnewKonew`([원문](https://x.com/OnewKonew/status/2115701609774698746))는 2차 조사에도 다시 잡혔지만, 기존 **X15**와 트윗 ID·미디어 ID(`2115701576442748928`)가 완전히 같아서 한 번만 셌습니다.
- **같은 프로젝트의 여러 클립(합산 금지):** `boadij/pi-herdsman`은 **E08**(3초 README GIF) · **E09**(7초 초기 docs GIF) · **E20**(Reddit 61초 MP4, 3개 서브레딧 교차 게시 메타데이터를 1건으로 통합·파일 동일성 미검증) 세 건이 서로 다른 길이·버전으로 실려 있습니다. `shunk031`의 Zenn 기사도 **E14**(60.33초) · **E15**(38초) 두 장면으로 나뉩니다.
- **깨진 원본 링크 안내:** `Pi Herdsman` README가 연결하는 전체 MP4(`d6ee6687-a96d-493e-ae75-429f586be393`)와 `@maxiaochao/pi-toolkit` README의 GitHub 첨부(`8ddf3ae6-a11a-492b-9cae-d9496ba65b67`)는 확인 당시 HTTP 404였습니다. 그래서 이 표에는 현재 살아 있는 파일 주소와 로컬 사본만 걸어 두었습니다.
- **추가 채널 누락 점검(Bilibili · 일본어 Zenn · 한국어 YouTube · Loom · Asciinema):** 웹 검색 결과의 제목·설명·자막 발췌를 대조한 결과, Herdr와 Pi 팀 협업 화면 녹화로 새로 추가할 고유 링크는 **0건**이었습니다(검색 결과만 대조했고 영상은 재생하지 않음).

---

## 별도 표 · Herdr와 무관해 제외한 인용 영상 3건

X 원글 150건을 전수 조사하다 보면, 글쓴이가 Herdr 이야기를 하면서 **다른 제품 영상을 인용(quote)**해 둔 경우가 있습니다. 이 3건은 Herdr 시연이 아니므로 위 장르 표와 [lab.html](lab.html) 영상 목록에서 모두 뺐고, 나중에 헷갈리지 않도록 제외 사유만 여기 따로 기록해 둡니다.


| 번호 · 출처 · 로컬 파일 | Pi 근거 | 역할 · 확인 수준 · 관찰 메모 | 1줄 재연 입력 | 관찰점 |
|---|---|---|---|---|
| **X16** · @lucas_flatwhite (영상 · 1분 05초)<br>[X 원문](https://x.com/lucas_flatwhite/status/2087134601110274215) · [인용글](https://x.com/lucas_flatwhite/status/2087343565781467238) · 재생 목록 제외(Herdr 무관) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 인용된 원본은 Spotify Xirp 소개다. 인용자의 Herdr 설명과 제품이 다르다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(11.64초, 46.56초) 관찰: 도구 로고와 공유 문맥 소개 자막이 보인다. | 인용 글과 영상 원 게시자의 제품명을 대조한다. | Xirp 영상을 Herdr 시연으로 인용하지 않는다. |
| **X17** · @build (영상 · 2분 51초)<br>[X 원문](https://x.com/build/status/2127470300136964424) · [인용글](https://x.com/_orangepillkr/status/2127529270373490701) · 재생 목록 제외(Herdr 무관) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 인용된 원본은 Cursor의 Grok Build 전환 발표다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(30.76초, 123.03초) 관찰: Grok Build 실행 화면과 발표자가 보인다. | 원본 게시물의 제품명을 확인한다. | 인용자의 Herdr 사용 경험과 이 발표 영상을 분리한다. |
| **X21** · @lukeed05 (영상 · 38.20초)<br>[X 원문](https://x.com/lukeed05/status/2093066144685113635) · [인용글](https://x.com/yesh/status/2097317973073477904) · 재생 목록 제외(Herdr 무관) | **미명시**<br>근거: X 게시자 원문·설명 기준 | 인용된 원본은 lane의 worktree·메모리 CLI 소개다.<br>· 확인: X 게시물·미디어 메타데이터·표본 프레임 2장 (전체 재생 아님)<br>· 메모: 표본(6.88초, 27.5초) 관찰: 터미널 여러 칸과 작업 출력이 보인다. | 게시자가 이름 붙인 CLI와 worktree 기능을 읽는다. | Herdr에서 해당 작업을 수행했다는 근거가 있는지 살핀다. |

---

## 그래서 지금 이렇게 보시면 됩니다

목록이 길다고 처음부터 끝까지 다 열어 보실 필요는 전혀 없습니다. 딱 세 단계로만 보셔도 충분해요.

1. **감부터 잡기 (3분):** [lab.html](lab.html)에서 맨 위 **RiverAi7z 30.47초 영상(X11)**의 X 원본을 열어 장면 시간표대로 훑어 보세요. "아, 팀장 Pi가 옆방 두 개를 열어 일을 나눠 주는구나" 하는 그림이 바로 잡힙니다.
2. **내 관심 장르에서 2편만 고르기:** 위 장르 A·B·C 표에서 `Pi 근거`가 **지휘·워커 명시**인 편 두 개만 골라 원문 링크로 열어 보시거나, [lab.html](lab.html)의 **조사한 공개 영상 40개 목록**에서 작성자 이름으로 검색해 보세요.
3. **내 검은 창에서 한 번 돌려 보기:** [README.md](README.md) 안내대로 연습 명령(`--mode replay`)부터 0.02초 만에 돌려 보신 뒤, 마음에 든 행의 **1줄 재연 입력**을 내 Pi에 넣어 시험해 보시면 됩니다.

**여기까지 되면 오늘 성공입니다:** 관심 있는 장르에서 시연 한 편을 골라 ① 원문 설명과 직접 확인한 표본의 경계를 구분해 읽고, ② 그 행의 **관찰점**을 확인하면서 내 검은 창에서 한 번 재연해 보시면 충분히 잘하신 거예요.
