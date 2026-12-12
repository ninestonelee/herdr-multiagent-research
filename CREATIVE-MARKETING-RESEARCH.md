# 영상 제작·마케팅에서 Herdr는 어디까지 쓰였나 (전방위 추가 조사)

개발자가 아닌 영상 제작자나 마케터도 Herdr로 여러 AI를 나눠 돌리고 있을까요? **결론부터 말씀드리면, 실제 사이트 SEO 감사·지역 리서치·영상 품질 검토처럼 '특정 작업 단계'를 Herdr 방(탭) 여러 개로 나눠 돌린 공개 기록은 확인됐습니다. 다만 "Herdr로 지휘해서 만든 최종 영상·광고 캠페인이 실제 외부 성과(조회·유입·전환)까지 이어졌다"는 전 과정이 한 줄로 입증된 공개 사례는 아직 확인되지 않았습니다.**

이 문서는 다섯 갈래 공개 조사 원자료와 추가 확정 사례를 한 편으로 묶어, **어디까지가 확인된 사실이고 어디부터가 주장·템플릿·오탐인지**를 쉬운 말로 정리한 종합본입니다. 단순 대상, 스킬 모음, 후보 사례를 실사용으로 부풀려 세지 않도록 증거 등급을 엄격히 나눴습니다.

## 먼저 기준부터: 증거 등급 4단계와 과대집계 금지

공개 글에는 "AI 마케팅 팀을 만들었다"는 표현이 많지만, 열어 보면 설정 템플릿만 있거나 Herdr가 이름만 스치는 경우가 흔합니다. 그래서 아래 네 단계로 딱 갈라 판정했습니다.

- **A등급 (코드·PR·실사이트 감사 확인):** 실제 사이트 대상 작업이나 병합된 코드·PR 로그에서 Herdr의 역할과 결과물이 확인된 단계입니다.
- **B등급 (구체 시연 · 운영자 실사용 보고):** 작성자가 구체적인 역할·수치·데모 화면이나 운영 중단 이유까지 공개했지만, 최종 외부 성과나 1:1 산출물 대조는 덜 닫힌 단계입니다.
- **C등급 (일부 증거 · 프리셋 · 후보):** 제작 코드·프리셋·영상 파일 중 한쪽은 확인됐으나, 같은 실행 안에서 Herdr가 지휘했다는 연결 고리가 빠진 단계입니다.
- **제외 (집계 금지):** Herdr로 지휘한 증거가 없거나, Herdr 자체 홍보 영상이거나, 이름만 같은 다른 서비스(`herdr.co`, `herdr.io`)입니다.

## 영상 제작 핵심 확인 사례 (영상 최강 근거 Aideos 상단 · Tuan3w · Superbash 외)

- **Aideos — Remotion 백그라운드 영상 QA (A등급 · 영상 분야 최강 근거):** 16:9 설명 영상과 9:16 릴을 만드는 Remotion 저장소에서 병합 PR #131로 백그라운드 영상 품질 검토(QA)를 tmux에서 Herdr로 옮겼습니다. PR 본문과 실행 로그에서 Herdr가 실제 백그라운드 영상 QA를 돌린 기록과 테스트 영상 `hello-scene`의 **양 포맷(가로·세로) 6.8점 `REVISE`(수정 필요)** 판정을 직접 확인했습니다. 다만 공식 전체 라이브 검증은 **0/4**이고 최종 공개 MP4 연결은 미공개라 **영상 품질 검토 단계 사례**로만 채택합니다. ([저장소](https://github.com/Mani212005/aideos) · [병합 PR #131](https://github.com/Mani212005/aideos/pull/131) · [커밋](https://github.com/Mani212005/aideos/commit/8e5d54b019cbe7a651590f09c6412957257f7f40))
- **Tuan3w/herdr-mobile (C등급 · 산출물 확인, Herdr 관제 미확인):** 실제 영상이 실린 공개 페이지, 제작 README(`site-film/README.md`, HyperFrames 원본 포함), 출시 MP4(`0.1.72-whats-new.mp4`)까지 원문을 직접 확인했습니다. 다만 **그 제작·렌더 실행을 Herdr 책상(페인)에서 관제(지휘)했다는 근거는 확인되지 않았습니다.** ([실제 영상 페이지](https://tuan3w.github.io/herdr-mobile/) · [제작 README](https://github.com/tuan3w/herdr-mobile/blob/main/site-film/README.md) · [출시 MP4](https://github.com/tuan3w/herdr-mobile/releases/download/v0.1.72/0.1.72-whats-new.mp4))
- **Superbash / BoxminingAI — 팀 영상 편집 진행 관리 (B등급 · 작성자 보고):** Herdr와 Ovis 환경에 웹사이트 담당 AI와 영상 컷편집 담당 AI를 같이 두고 진행 상황을 조회했으며(후속 영상에서 팀 시스템 Vidos 언급), '80분 분량 편집' 진행 보고를 적었습니다. 다만 80분은 보고받은 편집 분량이지 소요·절감 시간이 아니며, 타임라인과 최종 영상 대응은 확인되지 않았습니다. ([영상 1](https://www.youtube.com/watch?v=56OXSmx3FdA) · [후속 영상](https://www.youtube.com/watch?v=Am2TCXvivJA))
- **일부 증거만 확보된 영상 도구 4종 (C등급):**
  - `herdr-voice`: Swift+FFmpeg로 만든 15.0초 가로 출시 MP4 원본과 병합 PR #57은 확인했지만, 제작에 참여한 Claude Code가 Herdr 안에서 돌았는지는 미확인입니다. ([PR #57](https://github.com/brogrammerMW/herdr-voice/pull/57))
  - `Retake`: 영상 피드백 편집 도구에 Herdr 연동 코드와 2영상 동시 E2E가 있으나 커밋에 **모의 Herdr** 사용이 명시돼 있습니다. ([저장소](https://github.com/samahlstrom/retake/blob/main/README.md) · [E2E 커밋](https://github.com/samahlstrom/retake/commit/304404c0960ed70c8b0c7a4854c89dc8cb30d1d6))
  - `agent-feed`: Herdr 탭 기동과 Playwright·FFmpeg·Remotion 렌더 코드는 있으나 같은 실행에서 릴이 완성·게시된 로그는 없습니다. ([저장소](https://github.com/ryanlanciaux/agent-feed))
  - `herdr-automations`: Remotion 제품 데모 코드는 공개했지만 출력 MP4와 Herdr 제작 실행 기록이 없습니다. ([README](https://github.com/ram4-dev/herdr-automations#demo-video))

## 마케팅·콘텐츠 핵심 확인 사례 (Agrici Daniel · Xudong · 翔宇 외)

### 1) Agrici Daniel — 같은 제작자의 4개 실전·시연 기록

한 제작자가 실사이트 감사부터 지역 조사, 기획, 콘텐츠 데모까지 네 가지 흐름을 공개했습니다. 서로 성격이 달라 한 덩어리로 뭉뚱그리지 않고 확인 범위별로 나눠 봅니다.

- **실제 사이트 두 곳 SEO 감사 (A등급 · Herdr 8페인):** 실제 웹사이트 두 곳(각 57개·96개 URL)을 대상으로 Herdr 8개 책상(페인)에서 Claude Code로 SEO(검색엔진 최적화) 감사를 돌린 기록입니다. ([블로그 원문](https://agricidaniel.com/blog/claude-code-seo-audit))
- **실제 업체 Google Maps 리서치 (B등급 · 작성자 보고):** AI 5개, 키워드 10개, 지점 49곳을 조사해 9쪽짜리 PDF 보고서를 만들었다는 작성자 보고와 시연 영상입니다. ([Skool 글](https://www.skool.com/ai-marketing-hub/5-ai-agents-did-my-google-maps-research-live?p=dca80178) · [YouTube 영상](https://www.youtube.com/watch?v=0WIixVYPqYE))
- **6개 에이전트 출시 기획 시연 (B등급 · 시연):** Obsidian(개인 지식 노트)과 Herdr를 묶어 에이전트 6개로 출시 기획을 나누는 시연입니다. ([블로그 원문](https://agricidaniel.com/blog/herdr-for-obsidian))
- **7개 에이전트 감자 블로그·이미지 제작 데모 (B등급 · 데모):** 에이전트 7개가 Obsidian을 다루며 블로그 글과 이미지를 만드는 데모입니다. ([블로그 원문](https://agricidaniel.com/blog/ai-agents-control-obsidian))

### 2) Xudong (`@hexudong08`) — 10개 봇 다채널 운영 주장과 비용 중단

- **운영 주장과 공개 코드 (B등급 · 대응 미확인):** 약 10개 봇으로 3개 이상 채널의 기획부터 업로드까지 돌렸다고 보고했고([운영 주장](https://x.com/hexudong08/status/2127619613739626700)), 일반 프레임워크 저장소([tianyaphoto/herdr-bots](https://github.com/tianyaphoto/herdr-bots))를 공개했습니다. 다만 **저장소와 실제 운영 채널·업로드 영상의 1:1 대응은 확인하지 못했습니다.**
- **사람 승인과 비용 한계:** 별도 글에서 전체 구조와 사람 승인 단계를 설명했고([구조·승인](https://x.com/hexudong08/status/2126992658858234352)), 이후 **운영 비용 문제로 봇 가동을 멈췄다**고 솔직히 밝혔습니다([비용 정지](https://x.com/hexudong08/status/2129094443135627487)). 다중 봇 마케팅 자동화의 현실적인 한계를 보여 주는 기록입니다.

### 3) 그 밖의 마케팅 실사용 보고·시연·후보

- **Johnathan Solorzano (B등급 · 실사용 보고):** `herdr.dev`를 직접 링크하며 웹사이트 감사, 특정 리드 탐색, 영업 덱 제작을 여러 에이전트에 나눠 맡겼다고 썼습니다. 다만 결과물·발송·전환 수치는 공개되지 않았습니다. ([작성자 원문](https://www.johnathansolorzano.com/posts/its-been-a-while/))
- **Julian Goldie (B등급 · 시연/로컬 시험):** Herdr에서 Claude Code·Codex·Hermes로 랜딩 시안 10개, 출시 이메일 5통, 지역 사업자 예시 SEO 원고 6개, 로컬 시험 사이트 394단어 페이지(3.5분 보고, 근거 약한 문구 3곳 수정)를 보여 주었습니다. 실제 고객 사이트·이메일 발송·검색 순위 성과는 미확인입니다. ([런치룸 에피소드](https://ainewstodaypodcast.com/episodes/herdr-desktop-app) · [로컬 SEO 영상](https://www.youtube.com/watch?v=LcUziFMRDY0))
- **중국어 SEO 시연 · 翔宇工作流 (B등급 · 원문 확인):** 원문 확인 결과, Herdr 안에서 총괄·콘텐츠(조사 3개 병렬)·성장 검토 역할로 SEO 글쓰기 스킬을 고치는 흐름을 시연했습니다. 최종 발행 글과 유입 개선 수치는 확인되지 않았습니다. ([중국어 원문](https://xiangyugongzuoliu.com/41-herdr-ai-company/) · [영상](https://www.youtube.com/watch?v=soT6SuYzHiY))
- **프리셋·초안 후보 (C등급):** `harry81/herdr-team`은 `mkt`(지역·SNS 마케팅)·`creator`(집필·검토) 프리셋 설정과 실행기 코드를 공개했지만 실제 고객 캠페인 산출물은 없습니다([GitHub 원문](https://github.com/harry81/herdr-team#presets-dev-research-biz-mkt-creator-pkm)). `Keepsake Threads`는 마케팅 저장소에서 Meta 광고 위키 기반 전략 초안 커밋을 설명하지만 프레임·커밋 SHA 직접 확인은 못 했고([영상](https://www.youtube.com/watch?v=z9d4ePp8BzE)), 일본어 `umamon`(제작·마케팅 담당 진술이나 상세 기록은 웹 개편, [note](https://note.com/umamon_bigkiji/n/n2119aa9c91bb)), 스페인어 `Víctor Alcázar`(영상·광고 분석 스택 언급, [원문](https://victoralcazar.com/stack-agentes-ia/))도 개별 결과물 대응이 빠져 후보로만 둡니다.

## 과대집계를 막기 위해 제외한 사례들

이름이 비슷하거나 영상 결과물이 훌륭해도 **Herdr가 제작·마케팅을 지휘한 증거가 없으면 모두 집계에서 뺐습니다.**

- **Potto:** Herdr 프로젝트의 출시 영상 원본과 Remotion 재제작 사례이지만, **Herdr로 제작을 지휘했다는 증거가 없어 제외**했습니다. ([원문](https://potto.ai/skills/parallel-agent-threads-animate-for-herdr))
- **Herdr 근거가 없는 영상 제작기:** 일본어 `minicoohei`의 AI Agent Camp 홍보 영상 43편([원문](https://note.com/minicoohei/n/nad7414b62b97?hl=en))과 GitHub `sub-level/marketing-videos`([저장소](https://github.com/sub-level/marketing-videos))는 Claude Code·Remotion 실제 결과물이 있지만 Herdr 사용 기록이 없습니다.
- **동명이인 서비스:** `herdr.co`(HVAC 주거용 광고 대행사, [소개](https://herdr.co/about))와 `herdr.io`(Herdr Marketing Framework, [글](https://blog.herdr.io/marketing-frameworks/the-herdr-marketing-framework/))는 `herdr.dev`와 무관합니다.
- **단순 도구·스킬·미리보기·설정:** `djalmajr/skills`(스킬 목록만), `herdr-quicklook`·`herdr-editor-layout`(미리보기 포스터 생성용 FFmpeg), `herdr-switchboard`(자체 데모 녹화), `skanehira`·`surajssd` dotfiles(Herdr와 ComfyUI 단순 공존), `Launchscene` 제품 홍보 클립, `DaVinci Resolve·CapCut·Premiere` 연계 미확인 건은 모두 제외했습니다.

## 조사한 매체·언어 범위와 솔직한 한계

- **매체 범위:** GitHub(공개 저장소·병합 PR·커밋·공식 마켓플레이스 2026-12-08 스냅샷 2,172개 저장소·2,280개 플러그인 메타데이터), YouTube, X, Skool, LinkedIn, Reddit(`r/herdr`), Zenn·Qiita·note·Bilibili·Tistory, Hacker News, Product Hunt, Indie Hackers, Substack, 개인 블로그.
- **언어 범위:** 영어, 일본어, 중국어, 한국어, 포르투갈어(탐색 중 확보된 스페인어 1건은 보조 후보로 분리).
- **솔직히, 이번 조사에서 못 한 것:** 일부 YouTube·Reddit·외부 블로그는 직접 접속 제한으로 보관본이나 검색 색인 범위에서 대조했고, 영상 전체 프레임 전수 확인이나 각 저장소의 렌더·마케팅 스크립트 로컬 재실행은 하지 않았습니다(미검증).

## 그래서 지금 어떻게 읽고 활용하면 되나요?

1. **지금 바로 참고할 만한 실전 패턴:** Agrici Daniel의 **병렬 SEO 감사(8페인)**와 **지역 리서치(5 AI)**, Aideos의 **백그라운드 영상 품질 검토 분리**, Xudong의 **사람 승인 단계와 비용 상한 관리** 네 가지가 가장 현실적인 설계 힌트입니다.
2. **과장 걸러 내기:** 외부에서 "Herdr로 영상·마케팅 완전 자동화" 사례를 보실 때는 ① Herdr가 실제로 지휘했는지, ② 공개 결과물과 1:1로 이어지는지, ③ 비용과 검수 부담을 버텼는지 세 가지를 먼저 물어보시면 됩니다.
