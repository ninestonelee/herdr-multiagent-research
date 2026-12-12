# 현장 시연 안내: `stage/river.py`로 실제 브라우저 두 탭 띄우기

이 폴더의 [river.py](river.py)는 RiverAi7z의 30.47초 공개 시연과 가장 가까운 형태로, **Herdr 방 세 개 + Ego 브라우저 탭 두 개**를 실제로 열어 GitHub Trending과 X 검색 화면을 동시에 조회하는 현장 진행용 스크립트입니다.

다만 미리 알고 시작하셔야 할 점이 하나 있습니다. **X 실시간 검색은 브라우저에 로그인되어 있지 않으면 로그인 안내 화면으로 막힙니다.** 그래서 이 스크립트를 돌렸을 때 독자 여러분 화면에서도 X 게시물이 똑같이 10건 나온다고 약속할 수 없습니다. 로그인 쿠키가 없는 환경에서는 X가 0건으로 남고, 메인이 그 한계를 그대로 보고한 채 GitHub 근거만으로 트렌드 3개를 정리하는 것이 정상 동작이에요.

---

## 먼저 알아 둘 말

| 나오는 말 | 쉽게 말하면 |
|---|---|
| `river-lead` | 전체 조사를 지휘하고 최종 보고서(`report.json`)를 쓰는 팀장 Pi |
| `github-hot` / `x-hot` | GitHub Trending과 X 검색을 각각 맡는 옆방(탭) 워커 Pi 두 명 |
| Ego 브라우저 (`ego-browser`) | AI가 페이지에 들어가 화면에 보이는 목록을 직접 읽는 브라우저 도구 |
| DOM 관찰 | 브라우저 화면에 실제로 그려진 글 목록(저장소 카드·게시물 카드)을 코드로 읽어 오는 것 |
| 1차 검증과 자동 수정 (`review_corrections`) | 팀장이 쓴 트렌드 근거 URL이 선정 10개 안에 다 들어 있는지 스크립트가 자동 검사하고, 어긋나면 한 번 더 고치게 하는 안전장치 |

---

## 실행 전 준비와 명령어

실행하려면 네 가지가 준비되어 있어야 합니다.

1. Herdr 안에서 실행 (`echo "$HERDR_ENV"`가 `1`, 작업공간 ID 확인)
2. `herdr`, `pi`(모델 인증 완료), `ego-browser` 실행 파일 설치
3. 인터넷 연결 (GitHub Trending과 X 접속용)
4. (선택) X 실시간 게시물까지 보고 싶다면 진행자 본인의 브라우저 프로필에 미리 로그인해 두어야 합니다.

아래처럼 실행합니다. `--output`을 생략하면 시스템 임시 폴더에 `pi-river-<무작위>` 폴더가 만들어집니다.

```bash
python3 stage/river.py --workspace "$HERDR_WORKSPACE_ID"
```

결과 폴더를 따로 보관하고 싶으시면 `--output <폴더경로>`를 붙이시면 됩니다. 스크립트 내부에서 자기 위치를 기준으로 경로를 잡기 때문에 저장소 폴더 안이 아니어도 `river.py` 경로만 맞춰 주면 돌아갑니다.

### 지원하는 옵션

| 옵션 | 기본값 | 설명 |
|---|---|---|
| `--workspace` | `$HERDR_WORKSPACE_ID` | 팀장·워커 방(탭)을 열 Herdr 사무실 ID |
| `--output` | 시스템 임시 폴더 | 실행 결과 폴더(`pi-river-...`)를 만들 상위 폴더 |

(`--dispatch`와 `--observe`는 스크립트가 워커를 부를 때 내부적으로 쓰는 옵션이라 직접 치실 필요는 없습니다.)

---

## 실행하면 화면에서 벌어지는 일

1. **브라우저 탭 두 개 준비:** Ego 브라우저에 전용 작업 공간(taskSpace)과 탭 두 개(`p1`, `p2`)를 만듭니다.
2. **팀장 방(`river-lead`) 열기:** 팀장 Pi가 `github-hot`과 `x-hot` 워커 방 두 개를 백그라운드(`--no-focus`)로 동시에 띄웁니다.
3. **두 출처 동시 관찰:**
   - `github-hot`은 `p1` 탭에서 `https://github.com/trending?since=weekly` 화면을 열어 저장소 목록을 읽고 `github-hot.json`에 남깁니다.
   - `x-hot`은 `p2` 탭에서 지난 7일(`since:<7일 전>`) X 검색 화면을 열어 게시물 목록이나 로그인 차단 여부를 `x-hot.json`에 남깁니다.
4. **보고서 작성과 자동 검증:** 팀장 Pi가 두 관찰 결과(`observations.json`)를 읽고 `report.json`을 작성합니다. 그다음 `river.py`가 아래 세 가지를 자동으로 검사합니다.
   - `github`·`x` 각 배열이 중복 없이 10개 이하이고, 전부 워커가 실제 관찰한 URL인지
   - `trends`가 3개 이하이고, 각 트렌드에 붙은 근거 URL이 전부 최종 선정 배열 안에 들어 있는지
   - 만약 어긋나면 같은 `river-lead` 방에 수정 요청을 한 번 더 보내 고친 뒤 다시 검증합니다.

---

## 실제 돌려 본 검증 기록 ([evidence.json](evidence.json))

이 안내서는 `2026-12-08T14:28:34Z`에 실제 Herdr(`w1F`) + Ego 브라우저 환경에서 돌린 [evidence.json](evidence.json)(실행 ID `pi-river-j2fy028y`, 기준 시작일 `2026-12-01`)을 바탕으로 적었습니다.

| 항목 | 실측 결과 |
|---|---|
| 열린 방 / 책상 | `river-lead` (`w1F:tK`/`pQ`) · `github-hot` (`w1F:tN`/`pS`, 브라우저 `p1`) · `x-hot` (`w1F:tM`/`pR`, 브라우저 `p2`) |
| **GitHub Trending (`github-hot`)** | DOM에서 **15개** 저장소 관찰(`login_redirect: false`) → 그중 **10개** 최종 선정 (**15 → 10**) |
| **X 검색 (`x-hot`)** | 로그인 온보딩 페이지(`https://x.com/i/jf/onboarding/web?...&mode=login`)로 리다이렉트(`login_redirect: true`) → 관찰 **0건** (`x: []`) |
| **자동 검증과 수정 (`review_corrections: 1`)** | 1차 보고서에서 일부 트렌드 근거 URL이 선정 10개 밖에 있어 검증 실패 → 메인이 `anthropics/formal-math`·`p-e-w/heretic`을 빼고 `zhouxiaoka/autoclip`·`andrewyng/openworker`를 넣도록 수정해 **모든 근거 URL이 선정 10개 안에 연결된 트렌드 3개**로 통과 |

최종 통과한 세 가지 트렌드는 모두 GitHub 실제 관찰 근거만으로 정리되었습니다.

1. **로컬·온디바이스 LLM 추론 엔진 급부상** (`jesdga95/basalt`, `magnitudedev/magnitude`, `jundot/omlx`)
2. **코딩 에이전트 생태계 확장** (`cursor/plugins`, `VoltAgent/awesome-design-md`, `cathrynlavery/diagram-design`, `stablyai/orca`)
3. **에이전틱 리서치·콘텐츠 자동화** (`mvanhorn/last30days-skill`, `zhouxiaoka/autoclip`, `andrewyng/openworker`)

---

## 솔직히, 이 점은 꼭 알고 쓰셔야 합니다

- **독자에게 똑같은 X 검색 결과를 약속할 수 없습니다.** X는 비로그인 상태나 봇 감지에 걸리면 검색 결과를 아예 보여 주지 않고 로그인 페이지로 돌려보냅니다. 위 실측에서도 X는 0건이었고, 세 트렌드는 GitHub 근거만으로 나왔습니다.
- **GitHub Trending 목록도 매일 바뀝니다.** 오늘 15개가 관찰됐더라도 내일 돌리면 다른 저장소들이 뜹니다.
- **X까지 포함한 10+10건(20 → 6) 합성을 안정적으로 실습하고 싶다면 돌아가는 길이 있습니다.** 로그인 벽을 자꾸 뚫으려 애쓰지 마시고, 바로 위 폴더의 고정 표본 실습기([../snapshot/replay.py](../snapshot/replay.py))를 쓰시면 됩니다. `2026-12-02~2026-12-08 UTC`의 X 편의표본 10건과 위에서 관찰한 GitHub 10건으로 출처별 3트렌드(총 6개)를 오프라인·실제 Herdr 양쪽에서 모두 재연할 수 있어요. 자세한 실행법은 [../README.md](../README.md)에 있습니다.

---

## 그래서 지금 어디까지 나오면 성공인가요?

1. `python3 stage/river.py --workspace "$HERDR_WORKSPACE_ID"`를 돌렸을 때 Herdr 방 3개(`river-lead`, `github-hot`, `x-hot`)와 Ego 브라우저 탭 2개가 열리고,
2. 마지막에 오류 없이 `report.json` 내용이 출력되며,
3. X가 막혔을 때도 지어내지 않고 `x: []`와 차단 사유를 `limitations`에 정직하게 적고, GitHub 근거 URL과 1:1로 맞물린 트렌드 3개가 나오면 현장 시연 성공입니다.
