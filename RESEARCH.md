# Herdr 멀티 에이전트 공개 사례 조사와 로컬 실측 총정리

여러 AI 에이전트를 Herdr로 묶어 돌리면 실제로 어디까지 맡길 수 있고, 어디서 가장 많이 막힐까요? **답부터 말씀드리면, Herdr는 에이전트마다 방(탭)과 책상(페인)을 나눠 일을 보내고 상태를 눈으로 지켜보는 '작업실 관리'에는 아주 잘 맞습니다. 다만 화면이 멈춰 보인다고(`idle`) 일이 끝난 건 아니어서, 결과 파일과 영수증(검증 신호)을 따로 챙기지 않으면 실패를 놓치기 쉽습니다.**

이 글은 2026-12-08 기준 공개 사례 조사와 이 컴퓨터에서 직접 돌려 본 로컬 실측 결과를 5~8분 안에 훑어볼 수 있게 한 편으로 묶은 종합본입니다. 쉬운 이해를 위해 워크스페이스는 **사무실**, 탭은 **방**, 페인은 **책상**, 터미널은 **검은 창**으로 불러 설명합니다.

## 이번 조사 범위와 숫자, 따로 읽어야 하는 이유

조사 과정이 네 갈래로 나뉘어 있어서 숫자를 한 덩어리로 더하면 안 됩니다. 같은 프로젝트의 X 게시물·유튜브 영상·GitHub 저장소가 서로 다른 목록에 함께 들어갈 수 있거든요. 그래서 각 범위의 숫자를 그대로 따로 보셔야 정확합니다.

- **전체 사례 원장(비공개 조사 장부, 요약은 [조사 지도](research.html) 색인):** 직접 확인한 고유 사례 **124건**, 근거가 덜 닫힌 후보 **19건**입니다(원장 보존 X 게시물 138개).
- **영상 카탈로그 (`catalog.json`):** X 게시물 **150건**을 조회해 고유 X 미디어 33건 중 **Herdr 관련 X 미디어 30건**(무관 인용 3건)을 가려냈고, **외부 영상 21건**을 별도로 묶었습니다.
- **조사 때 확보한 미디어 40파일:** 지문(SHA-256)까지 맞춰 확인한 영상·GIF입니다. 영상 파일은 원작자 저작물이라 공개본에 올리지 않았고, [실습실](lab.html)에서 원문 링크로 엽니다.
- **로컬 실측 검증 (JSON 4종):** 이 컴퓨터에서 실제로 돌려 통과(`PASS`)한 기록이 `verified-runs.json`, `snapshot/verified.json`, `stage/evidence.json`, `foxnotes/verified.json` 네 파일에 남아 있습니다.

## 논문에서 확인한 Herdr의 역할과 MemMux 비교

같은 멀티 에이전트 화면처럼 보여도, Herdr가 맡는 일은 프로젝트마다 다릅니다.

- **도쿄대 Itoh·Kadomoto CPU/FPGA 연구 ([논문 §II-A](https://arxiv.org/html/2610.39570v1#S2.SS1) · [공개 코드](https://github.com/kadomoto-lab/llm-cpu-fpga-loop)):** 사람이 승인·중단 권한을 쥐고 GPT 또는 Claude Opus 5.5가 설계와 리뷰를 조율했습니다. Qwen3.8-Flash-Next는 분리된 임시 작업방(worktree)에서 구현과 평가를 맡았고, **Herdr 0.9.3은 설계자와 구현자 사이에서 과제와 리뷰를 전달하는 통로** 역할을 했습니다(장기 실험 교환 메시지 132개, 저자 측정 Artix-7 130 MHz·5.61 CoreMark/MHz).
- **반대로 상태판 역할만 하는 경우:** Atlas ADE([공개 코드](https://github.com/The-Anthropocene/ade))에서는 ADE가 구현·검수·병합을 직접 지휘하고, Herdr는 카드별 방을 열어 대기·진행 상태만 보여 줍니다.
- **Muku · MemMux 논문 비교 ([논문 §5·표 4](https://arxiv.org/html/2610.07257v1)):** 이 논문의 주인공은 연구팀이 만든 **MemMux**이고, Herdr 0.8.0은 비교용 런처로 macOS에서 실제 Claude Code 세 개를 같은 조건으로 돌려 측정했습니다(Linux 주 실험에서는 제외). 표 4 기준 Herdr는 전체 정상상태 메모리 **929.6 MiB**, 관리자 프로세스 **18.2 MiB**, 프로세스 트리 귀속률 **100%**였습니다.
- **완료 감지 속도 비교 ([PureTensor Lab §5](https://www.puretensor.ai/blog/the-multiplexer-that-knows-its-agents)):** 5라운드 자체 실험에서 Claude 턴 종료 감지 지연 중앙값은 Herdr 0.9.1 **0.22초**, tmux 화면 폴링 2.43초, 일회 실행 0.54초였습니다. 다만 전체 작업 시간이나 Grok에 그대로 옮길 수 없는 제한 지표입니다.

## Reddit과 현장에서 드러난 실제 실패 사례

좋은 시연 영상만 보면 쉬워 보이지만, 현장 실패 기록을 읽어 보면 공통으로 터지는 구멍이 보입니다.

- **AI가 지시문만 넣고 Enter를 빠뜨린 채 '실행 중'이라 보고한 사례 (보고자 `Judges_Your_Post`, [r/ClaudeCode](https://www.reddit.com/r/ClaudeCode/comments/1ybo7ds/comment/19tk1sskoov7m/)):** Claude가 워커 책상에 지시문을 넣어 놓고 Enter를 누르지 않아 작업이 시작도 안 됐는데, 지휘자는 "실행 중"이라고 반복 보고했습니다.
- **화면 상태와 실제 완료의 어긋남 (`fredastere`, [r/herdr](https://www.reddit.com/r/herdr/comments/1y6vr4d/comment/19ta9375gks0x/) · `shrooms`, [이슈 507](https://github.com/mostlydev/shrooms/issues/507)):** 화면이 `idle`(대기)로 바뀌어도 백그라운드 작업이 남아 있을 수 있고, 워커가 30초 만에 방에 들어왔는데 시작 확인은 60초 뒤 시간 초과(`ambiguous`)로 찍힌 사례도 있었습니다. Cemri 등의 [다중 에이전트 실패 연구](https://arxiv.org/abs/2503.13657)가 짚은 '실제 상태와 관측 상태의 갈림'이 그대로 나타난 겁니다.
- **권한·자원·터미널 충돌:** Codex가 Herdr 스킬로 방을 열 때 권한 부족을 겪은 사례(`Hathra`, [r/herdr](https://www.reddit.com/r/herdr/comments/1xlci8p/codex_in_herdr/)), macOS Sequoia에서 유휴 에이전트가 많을 때 CPU가 치솟은 사례(`electric-dragon-80kv`, [r/herdr](https://www.reddit.com/r/herdr/comments/1xdvsah/high_cpu_on_macos_sequoia_when_many_idle_agents/)), IntelliJ 내장 터미널에서 왼쪽 상태판과 본문이 섞여 복사된 사례(`prash057`, [r/herdr](https://www.reddit.com/r/herdr/comments/1wg5f55/herdr_and_intellij_terminal_compatibility_issues/)), Linux cgroup 프로세스 한도에 걸린 사례(`Gerry9000`, [토론 #2068](https://github.com/herdrdev/herdr/discussions/2068))도 확인됐습니다.

## Pi가 맡는 자리: 지휘자, 실무 워커, 혼합 레인

이번 조사에서 **Pi**(코딩 에이전트 그릇·하네스)는 특정 한 자리에만 머물지 않았습니다.

- **메인 Pi가 병렬 Pi 워커를 부리는 구조:** RiverAi7z([X 원본](https://x.com/RiverAi7z/status/2095423739253112901))는 메인 Pi를 유지한 채 `github-hot`, `x-hot` 백그라운드 방 두 개에 Pi 워커를 띄웠고, Tullie Murrell([Whatnot 운영 기록](https://www.whatnot.com/engineering/3-years-of-work-in-1-day))은 작업공간 첫 방의 Pi가 계획을 세워 나머지 세션에 배정했습니다. Pi Herdsman([저장소](https://github.com/boadij/pi-herdsman))은 Manager→Lead→Agent 계층으로 문서와 기능을 나눠 맡깁니다.
- **다른 도구가 Pi를 부르거나 모델별 레인을 나누는 구조:** alexhooi([herdr-orchestrate](https://github.com/alexhooi/herdr-orchestrate))는 워커 레인마다 모델을 달리 배치해 교차 리뷰까지 묶었고, OnewKonew([X 원본](https://x.com/OnewKonew/status/2115701609774698746))는 봇이 지시 뒤 턴을 끝내면 상주 Pi가 완료 훅으로 봇을 다시 깨웁니다. Damian Galarza([운영 글](https://www.damiangalarza.com/posts/2026-10-21-agentic-coding-workflow/))는 Claude Code가 Pi·Codex에 일을 넘겼고, Pi Cowboy([저장소](https://github.com/electric-dragon-80000v/pi-cowboy))는 `claude`, `codex`, `opencode`, `pig`, `pi` 다섯 하네스를 각자 worktree로 나눠 실행합니다.

## 공개 원본과 우리 로컬 실측의 차이

영상만 보고 넘어가면 실제 운영에서 꼭 걸리는 지점을 놓칩니다. 그래서 네 가지를 이 컴퓨터에서 직접 돌려 차이를 확인했습니다.

- **원본 30.47초의 빈칸을 채운 핵심 실습 ([README.md](README.md) · [RIVER-DEMO.md](RIVER-DEMO.md)):** RiverAi7z 원본 영상은 GitHub·X 화면에서 끝나고 메인 회수가 찍히지 않았습니다. 우리 `run.py`는 영수증(`receipt`) 대조와 `verify.py` 검증까지 이어 붙여 실제 Herdr 3건 + 연습(replay) 3건, 총 **6건 PASS**(`verified-runs.json`)를 확인했습니다. 시나리오 A의 두 실제 워커 동시 겹침은 **3.053초**였습니다.
- **실제 브라우저 현장 시연의 벽 ([stage/README.md](stage/README.md)):** `stage/river.py` 실측(`stage/evidence.json`)에서는 GitHub Trending DOM에서 **15개**를 읽어 **10개**를 추렸고, 1차 검증 실패를 메인이 스스로 고쳐(`review_corrections: 1`) 근거 URL과 맞물린 트렌드 3개로 통과했습니다. 반면 X 실시간 검색은 비로그인 로그인 화면으로 막혀 **0건**이었습니다. 그래서 독자께 똑같은 X 결과를 약속하지 않고, 고정 표본 실습으로 우회 경로를 만들었습니다.
- **20건 고정 표본 합성 ([snapshot/replay.py](snapshot/replay.py)):** 2026-12-02~2026-12-08 UTC의 X 편의표본 10건과 관측 GitHub 10건으로 출처별 3트렌드(**20→6**)를 뽑는 실습은 `offline`과 `herdr` 모두 **PASS**(`snapshot/verified.json`), 실제 워커 겹침은 **4.332초**였습니다.
- **FoxNotes 기본 Herdr 재구성 ([foxnotes/replay.py](foxnotes/replay.py) · [ADDITIONAL-LABS.md](ADDITIONAL-LABS.md)):** 이 컴퓨터에는 `pi-herdsman` 확장이 깔려 있지 않아(`herdsman_extension_used: false`), 기본 Herdr + 기본 Pi로 실제 메인 1개와 문서 워커 2개를 재구성해 돌렸습니다(`foxnotes/verified.json`). 서로 다른 worktree에서 FAQ 6문답과 문제 해결 6항목이 파일 1개씩 커밋됐고 `main`은 무변경, 워커 겹침은 **7.956초**였습니다.

## 솔직히, 증거 강도와 한계도 분명히 나눕니다

같은 프로젝트가 여러 매체에 겹쳐 실리는 일이 흔합니다. 예를 들어 Pi Herdsman은 Reddit 소개·시연 글, 3초 GIF, GitHub 저장소(`e933705`)가 한 사례이고, Damian Galarza의 워크플로는 블로그 글·YouTube 영상·X 재서술이 연결되며, Joel의 9월 시연은 X와 YouTube에 같이 올라왔습니다. 그래서 자료를 읽을 때는 아래 네 단계로 증거 강도를 갈라 보셔야 합니다.

- **1단계 (로컬 실측 검증 PASS):** `verified-runs.json`(6건), `snapshot/verified.json`(20→6), `stage/evidence.json`(GitHub 15→10·1차 수정), `foxnotes/verified.json`(기본 Herdr 재구성) — 이 컴퓨터에서 끝까지 확인했습니다.
- **2단계 (논문·공개 코드 대조):** 도쿄대·MemMux·PureTensor 논문과 공개 GitHub 코드·고정 커밋(`e933705`, `5b3d3c9` 등)에서 직접 읽은 범위입니다.
- **3단계 (작성자 보고·시연 영상):** X 카탈로그의 게시자 설명(`roles_ko`)과 표본 화면에서 직접 본 내용(`verification.observation_ko`)은 다를 수 있고, 작성자가 말한 성능·토큰 절감은 재실행하지 않았습니다.
- **4단계 (로컬 미실행 및 후보 19건):** 확장 실습 중 원본 `pi-herdsman` 확장, Pi Cowboy 5개 하네스, Owain Lewis `/ticket`([YouTube](https://www.youtube.com/watch?v=ZMehQM2sEjI) · [저장소](https://github.com/owainlewis/youtube-tutorials/tree/5b3d3c9))은 원본·코드 대조만 했고 로컬 재실행은 하지 않았습니다(미검증). 후보 19건 역시 실행 여부나 Herdr 역할이 확정되지 않아 직접 사례에서 빼 두었습니다.

## 그래서 지금 어디서부터 시작하면 되나요?

- **화면부터 보고 직접 돌려 보기:** [lab.html](lab.html)에서 원본 영상 링크를 여신 뒤 [README.md](README.md)의 연습 모드(`--mode replay`)와 `snapshot/replay.py --mode offline`을 돌려 모두 `PASS`가 뜨면 1단계 성공입니다.
- **실제 Herdr 방을 열어 보기:** [RIVER-DEMO.md](RIVER-DEMO.md) 큐시트, [stage/README.md](stage/README.md) 현장 시연, [ADDITIONAL-LABS.md](ADDITIONAL-LABS.md)의 `foxnotes/replay.py`까지 차례로 확인해 보세요.
- **전체 공개 시연과 조사 색인 한눈에 보기:** 공개 영상 목록은 [CATALOG.md](CATALOG.md)에서, 이번 조사 전체를 엮은 종합 색인 페이지는 [research.html](research.html)에서 이어서 보실 수 있습니다.
