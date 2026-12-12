# Herdr 실습실: 공개 영상 보고, 내 검은 창에서 그대로 돌려 보기

> 공개본에는 영상 파일(`media/`)과 실행 기록(`runs/`)을 올리지 않았습니다. 영상은 각 항목의 원문 링크로 보세요.

이 저장소는 여러 AI 에이전트에게 일을 나눠 맡기는 공개 시연을 눈으로 확인하고, 같은 역할 분담을 내 컴퓨터 검은 창(터미널)에서 직접 돌려 보는 실습실입니다.

순서는 간단합니다. 먼저 [lab.html](lab.html)을 열어 30.47초 원본 영상을 보시고, 그다음 [run.py](run.py)로 기본 시나리오 **A(병렬 조사) · B(구현과 리뷰) · C(체크포인트 인계)**를 돌려 보시면 됩니다. 더 나아가 고정 20건 표본 합성([snapshot/replay.py](snapshot/replay.py)), 기본 Herdr FoxNotes 문서 분담([foxnotes/replay.py](foxnotes/replay.py)), 실제 브라우저 현장 시연([stage/README.md](stage/README.md))까지 모두 바로 실행할 수 있습니다.

---

## 먼저 알아 둘 말 (사무실 비유)

용어가 낯설면 명령어 치기 전에 겁부터 나잖아요. 아래 표 하나만 먼저 훑어 두시면 끝까지 막힘없이 읽힙니다.

| 나오는 말 | 쉽게 말하면 |
|---|---|
| 워크스페이스(`--workspace`) | 프로젝트별 사무실 |
| 탭(tab) | 사무실 안의 방. 에이전트 역할마다 방을 따로 엽니다 |
| 페인(pane) | 방 안의 책상. AI 에이전트 하나가 앉아 일하는 자리예요 |
| 리드(`lead`) | 일을 나눠 주고 마지막에 결과를 회수하는 팀장 Pi |
| 워커(worker) | 옆방에 들어가 맡은 일만 처리하는 실무 Pi (`github`, `x`, `builder`, `reviewer`, `first`, `successor`, `faq`, `troubleshooting`) |
| 터미널 | 명령어를 입력하는 검은 창 |
| JSON | 프로그램이 읽기 좋게 정리된 데이터 파일 |
| 연습 모드(`--mode replay` / `--mode offline`) | 유료 AI 모델·Herdr 없이 고정 응답으로 흐름만 빠르게 돌려 보는 리허설 |
| 실제 모드(`--mode herdr`) | Herdr 안에 방 3개를 실제로 띄우고 진짜 Pi 모델로 돌리는 실전 |
| 픽스처(`--source fixture`) | 미리 저장해 둔 안전한 공개 발췌 자료 ([fixtures/research.json](fixtures/research.json)) |
| 라이브(`--source live`) | 지금 인터넷에서 공개 원문을 바로 받아 오는 실시간 입력 (시나리오 A 전용) |
| 체크포인트(checkpoint) | 앞 사람이 어디까지 했는지 남겨 두는 중간 저장표 |
| 영수증(`receipt`) | 워커 결과를 팀장이 진짜 받아 왔는지 맞춰 보는 16자리 확인 번호 |

---

## 1단계: `lab.html` 먼저 열기

명령어부터 치면 "지금 내가 뭘 따라 하는 거지?" 하고 감이 잘 안 옵니다. 그래서 [lab.html](lab.html)부터 여시는 게 제일 빠릅니다.

Finder에서 `lab.html`을 더블클릭하시거나, 검은 창에서 아래처럼 열어 주세요.

```bash
open lab.html
```

페이지가 열리면 세 가지를 한눈에 보실 수 있습니다.

1. **RiverAi7z 원본 영상 (`media/2095423340681072640-original.mp4`, 30.47초 · 4K · 무음):** 공개본에서는 X 원문 링크로 열고, 장면 시간표를 보며 따라가시면 됩니다. 자세한 장면별 큐시트는 [RIVER-DEMO.md](RIVER-DEMO.md)에 있습니다.
2. **추가 공개 시연 미디어:** Pi Herdsman 3초 GIF(media/pi-herdsman.gif)와 Pi Cowboy 12.61초 MP4(media/pi-cowboy.mp4) 는 원본 링크로 열어 보실 수 있습니다.
3. **복사 버튼이 붙은 연습 명령:** 클릭 한 번으로 명령어를 복사할 수 있어요.

**솔직히, 원본 30.47초 영상 끝에는 '결과 회수'가 보이지 않습니다**

원본 영상은 30.47초 지점에서 GitHub Trending 페이지와 X 검색 결과 화면을 보여 주고 딱 끝납니다. 각 방의 워커가 조사한 결과를 메인 Pi가 다시 받아서 한 표로 정리하는 장면은 녹화되어 있지 않아요. 그래서 이 실습실의 [run.py](run.py)는 원본이 끝난 바로 그 지점 다음까지 이어서, **팀장(lead)이 워커 결과를 진짜 회수하고 `receipt` 영수증까지 맞춰 `status: "PASS"`를 남기는 과정**을 끝까지 확인하도록 설계했습니다.

---

## 2단계: 실행 전 준비 (위치, 모델 인증, 시간)

아래 예시는 저장소를 내려받은 폴더 안에서 치는 짧은 명령으로 적었습니다. 스크립트들이 자기 파일 위치를 기준으로 입력 자료를 찾도록 만들어져 있어서, 꼭 이 폴더 안에 있어야만 돌아가는 건 아닙니다. 다른 위치에 계시면 `python3 /내려받은/폴더/run.py ...`처럼 스크립트 경로만 붙여 실행하셔도 됩니다.

```bash
cd herdr-multiagent-research
```

- **기본 조건:** Python 3.9 이상만 있으면 됩니다. 추가 Python 패키지는 하나도 깔지 않아도 돼요.
- **연습 모드(`--mode replay`, `--mode offline`)는 지금 바로 됩니다:** Herdr, Pi 모델 로그인, 인터넷 없이도 바로 흐름을 확인할 수 있습니다.
- **실제 모드(`--mode herdr`)를 돌리려면 네 가지를 확인합니다:**
  1. **Herdr 안에서 실행:** 검은 창에서 `echo "$HERDR_ENV"`를 쳤을 때 `1`이 나와야 합니다. 사무실 ID(`HERDR_WORKSPACE_ID`)도 확인해 두세요.
  2. **프로그램 설치 확인:** `command -v herdr pi`를 쳤을 때 둘 다 경로가 나와야 합니다.
  3. **Pi 모델 인증 점검:** 본 실행 전에 짧은 질문으로 모델이 정상 응답하는지 먼저 확인합니다.
     ```bash
     pi -p "안녕이라고 한 줄로 답해 줘"
     ```
     여기서 답이 안 나오거나 로그인 오류가 뜨면, `run.py`를 돌려도 `Pi 종료 코드 ... pi -p로 모델 인증 및 연결을 점검하세요.`라는 메시지와 함께 멈춥니다.
  4. **제한시간:** `run.py`의 기본 제한시간(`--timeout`)은 **240초**(최소 10초)입니다. 실측 기준 실제 모드는 A가 약 17.39초, B가 약 24.47초, C가 약 20.45초 걸렸습니다. 모델 응답이 느린 날이면 `--timeout 360`처럼 넉넉히 잡아 주시면 됩니다.

---

## 3단계: `run.py` 실제 옵션 한눈에 보기

[run.py](run.py)가 실제로 받는 옵션은 아래 7개뿐입니다.

| 옵션 | 넣을 수 있는 값 | 기본값 | 설명 |
|---|---|---|---|
| `--scenario` | `A`, `B`, `C` | `A` | `A` 병렬 조사, `B` 구현·리뷰, `C` 체크포인트 인계 |
| `--mode` | `replay`, `herdr` | `replay` | `replay`는 고정 응답 연습, `herdr`는 실제 Herdr 방 + Pi 모델 실행 |
| `--source` | `fixture`, `live` | `fixture` | 시나리오 A의 입력 선택. `fixture`는 저장된 발췌, `live`는 실시간 공개 원문. **B와 C에서는 `live`를 쓸 수 없습니다** |
| `--workspace` | Herdr 작업공간 ID | `$HERDR_WORKSPACE_ID` | 실습용 방(탭)을 열 Herdr 사무실 ID (`--mode herdr`에서 필수) |
| `--model` | `provider/model` 문자열 | 비움(Pi 기본 모델) | 특정 모델을 콕 집어 쓰고 싶을 때만 적습니다 |
| `--timeout` | 초 단위 정수(10 이상) | `240` | 전체 실행 제한시간. 10초보다 작으면 시작하지 않습니다 |
| `--output` | 폴더 경로 | 시스템 임시 폴더 | 고유 실행 폴더(`pi-demo-<A|B|C>-<무작위>`)를 만들 상위 폴더. 기록을 남기려면 `--output ./runs`를 붙입니다 |

---

## 4단계: 핵심 A · B · C 직접 돌려 보기

처음에는 연습 모드(`--mode replay`)로 전체 모양부터 보신 뒤, 실제 모드(`--mode herdr`)로 넘어가는 순서를 권합니다. 작은 성공부터 확인하고 올라가면 마음이 편하잖아요.

### 먼저: 연습 모드 (`--mode replay`) 3종

아래 세 줄은 Herdr 밖의 일반 검은 창에서도 바로 돌아갑니다. `--output ./runs`를 빼면 시스템 임시 폴더에 결과가 만들어집니다.

```bash
python3 run.py --scenario A --mode replay --source fixture --output ./runs
python3 run.py --scenario B --mode replay --output ./runs
python3 run.py --scenario C --mode replay --output ./runs
```

### 다음: 실제 모드 (`--mode herdr`) 3종

Herdr 안의 검은 창에서 실행합니다. 실행이 시작되면 `lead` 방 하나가 먼저 열리고, 그 팀장 Pi가 워커 방 두 개를 추가로 열어 일을 맡깁니다.

```bash
python3 run.py --scenario A --mode herdr --source live --workspace "$HERDR_WORKSPACE_ID" --output ./runs
python3 run.py --scenario B --mode herdr --workspace "$HERDR_WORKSPACE_ID" --output ./runs
python3 run.py --scenario C --mode herdr --workspace "$HERDR_WORKSPACE_ID" --output ./runs
```

특정 모델로 지정해 보고 싶으시면 끝에 `--model <provider/model>`을 붙이시면 됩니다. 네트워크가 막혀 있다면 시나리오 A만 `--source fixture`로 바꿔서 돌리실 수 있어요.

### 시나리오별 입력 · 기대 관찰 · 회수 기준

- **시나리오 A · 출처별 병렬 조사 (`github`, `x`):**
  - 입력은 `--source fixture`일 때 [fixtures/research.json](fixtures/research.json), `--source live`일 때 GitHub(`https://raw.githubusercontent.com/boadij/pi-herdsman/HEAD/README.md`)와 X(`https://api.fxtwitter.com/RiverAi7z/status/2095423739253112901`) 공개 원문입니다.
  - 팀장(`lead`)이 `github` 방과 `x` 방 두 개를 **동시에** 백그라운드(`--no-focus`)로 엽니다.
  - `tab-lead.json`, `tab-github.json`, `tab-x.json`의 탭·페인 ID 3개가 모두 다르고, 두 워커의 실행 시간이 겹치며(`overlap_seconds > 0`), 각 인용문(`quote`, 10~140자)이 원문 안에 그대로 존재하고, `lead.json` 요약이 RiverAi7z의 Herdr 방식과 별도 프로젝트 Pi Herdsman을 섞지 않으면 통과입니다.
- **시나리오 B · 구현과 독립 리뷰 (`builder`, `reviewer`):**
  - SQLite `items(value INTEGER NOT NULL)` 테이블에서 중복을 빼고 오름차순으로 정렬하는 SQL을 짜게 합니다. 테스트 입력 4건(`[[4, 1, 4, 3], [], [-2, 0, -2, 4], [11, 2, 11]]`) → 기대 출력(`[[1, 3, 4], [], [-2, 0, 4], [2, 11]]`).
  - `builder`가 SQL 작성과 읽기 전용 SQLite 4건 테스트를 끝낸 뒤(`builder.json`), 별도 방의 `reviewer`가 결과를 독립 검토해 `verdict: "PASS"`, `tests: 4`를 남기면 통과입니다.
- **시나리오 C · 체크포인트 인계 (`first`, `successor`):**
  - 4개 대기열 `["repo", "post", "thread", "release"]` 중 `first`가 앞의 2개(`done: ["repo", "post"]`)만 처리하고, 남은 2개(`remaining: ["thread", "release"]`)와 체크포인트 지문(`checkpoint_sha256`: `b7f45bf80adf87b6a7380840ad4e0090ba2ac864abcca3f1ef50b88db51b12e0`)을 남깁니다.
  - 이어서 새 세션 `successor`가 그 지문을 검증하고 남은 2개(`processed: ["thread", "release"]`)만 중복·누락 없이 이어서 완료하면 통과입니다.

---

## 5단계: 결과 회수 검증과 실패 시 재시도

에이전트 방이 멈춰 보인다고(`idle` 상태) 일이 제대로 끝난 건 아닙니다. 그래서 두 겹으로 결과를 확인합니다.

1. **영수증 대조(`dispatch.json` ↔ `lead.json`):** 워커들이 끝나면 `dispatch.json`에 16자리 `receipt` 영수증이 발급됩니다. 팀장 Pi가 이 영수증 번호와 역할 목록(`roles`), 종합 요약(`summary`), `status: "PASS"`를 정확히 `lead.json`에 적어야 회수가 성립합니다.
2. **독립 검증 스크립트([verify.py](verify.py)):** 실행이 끝난 폴더를 넣으면 탭/페인 3개 분리 여부, A의 동시 겹침 시간, B의 SQL 재실행, C의 체크포인트 해시까지 자동으로 다시 검사합니다.

```bash
python3 verify.py <실행폴더>
```

### 실패했을 때 원인 찾기와 재시도 방법

실행 도중 문제가 생기면 결과 폴더 안에 `*.error.json`(`lead.error.json`, `dispatch.error.json`, `github.error.json`, `builder.error.json` 등)이 남습니다. 먼저 이 파일을 열어 에러 문장을 보세요.

**재시도할 때는 기존 폴더를 고치지 말고 `run.py`를 새로 한 번 더 실행**하시면 됩니다. `run.py`는 같은 폴더에서 워커가 중복 실행되지 않도록 `dispatch.started` 잠금 파일을 두기 때문에, 새로 실행하는 편이 새 폴더(`pi-demo-...`)에 깨끗하게 쌓여서 안전합니다.

| 오류 메시지 / 증상 | 왜 생기나요? | 이렇게 해결하세요 |
|---|---|---|
| `Herdr 안에서 실행하고 --workspace를 지정하세요.` | 일반 터미널에서 `--mode herdr`을 쳤거나 사무실 ID가 비어 있습니다. | Herdr 안의 검은 창에서 `echo "$HERDR_ENV"`가 `1`인지 확인하고 `--workspace "$HERDR_WORKSPACE_ID"`를 넘깁니다. |
| `Pi 종료 코드 ...` 또는 JSON 형식 오류 | Pi 모델 인증이 풀렸거나 모델이 JSON 대신 긴 설명을 섞어 답했습니다. | `pi -p "안녕"`으로 인증부터 확인하고, 계속 흔들리면 `--model`로 안정적인 모델을 지정해 재시도합니다. |
| `실행 제한시간을 넘겼습니다.` | 모델 응답이나 네트워크가 제한시간보다 길어졌습니다. | `--timeout 360`처럼 시간을 늘려 다시 실행합니다. |
| `--source live`에서 연결·다운로드 실패 | GitHub 또는 FxTwitter 실시간 호출이 네트워크에서 막혔습니다. | 뚫으려 애쓰지 마시고 `--source fixture`로 바꿔 우회 실행하시면 됩니다. |

---

## 6단계: 바로 실행 가능한 추가 실측 실습 두 가지

기본 A·B·C 외에, 실제 검증 통과까지 마친 두 가지 실습 스크립트가 같은 폴더 안에 들어 있습니다.

### (1) 20건 고정 표본으로 6개 트렌드 뽑기 ([snapshot/replay.py](snapshot/replay.py))

실시간 X 검색은 비로그인 환경에서 막히기 쉽습니다([stage/README.md](stage/README.md)). 그래서 **`2026-12-02~2026-12-08 UTC`의 X 공개 게시물 편의표본 10건**과 **`stage/evidence.json`에서 실제 관찰·선정한 GitHub 10건**을 [snapshot/sources.json](snapshot/sources.json)에 고정해 두고, 출처별 3개씩 **총 6개 트렌드(20 → 6)**를 뽑는 실습입니다.

```bash
# 1) 오프라인 연습 모드 (Herdr·모델 없이 20 → 6 구조 확인)
python3 snapshot/replay.py --mode offline

# 2) 실제 Herdr + Pi 모델 모드 (방 3개 병렬 분석)
python3 snapshot/replay.py --mode herdr --workspace "$HERDR_WORKSPACE_ID" --timeout 180
```

- **실측 검증 기록 ([snapshot/verified.json](snapshot/verified.json)):**
  - `offline` (`river20-fzn1n_5w`): `PASS`, `20 → 6`, `model_synthesis: false`, 입력 지문 `94509f449d75fc032f61e29b5b5d56a1aff70834cc396ef546b060e85760780f`
  - `herdr` (`river20-tmyyjgv2`): `PASS`, `20 → 6`, `model_synthesis: true`, **두 실제 워커 동시 겹침 `4.332초`**, 열린 방 `lead` (`w1F:tQ`/`pV`) · `github` (`w1F:tS`/`pX`) · `x` (`w1F:tR`/`pW`)
- **솔직한 주의점:** X 10건과 GitHub 10건은 모두 편의표본입니다. X 전체 검색 랭킹이나 AI 분야 전체 대표성을 뜻하지 않으니, 실습에서도 "이 20건 표본 안에서의 경향"으로 읽어 주시면 됩니다.

### (2) 기본 Herdr로 FoxNotes 문서 두 갈래 커밋하기 ([foxnotes/replay.py](foxnotes/replay.py))

Pi Herdsman의 FoxNotes 시연(FAQ 6개 + 문제 해결 6개)을 **별도 `pi-herdsman` 확장 없이 기본 Herdr + 기본 Pi만으로 재구성**해 바로 돌려 볼 수 있는 스크립트입니다. Python이 임시 Git 저장소와 서로 다른 두 worktree(`feat/faq`, `feat/troubleshooting`)를 만들고, **실제 메인 Pi 1개와 Pi 문서 워커 2개**가 병렬로 문서를 써서 각 브랜치에 커밋한 뒤 `main`이 건드려지지 않았는지까지 자동 검증합니다.

```bash
python3 foxnotes/replay.py --workspace "$HERDR_WORKSPACE_ID" --timeout 180
```

- **실측 검증 기록 ([foxnotes/verified.json](foxnotes/verified.json), 실행 ID `foxnotes-2khne3y9`):**
  - `status: "PASS"`, `herdsman_extension_used: false`, `original_additional_agent_tier_reproduced: false` (확장 미설치·기본 Herdr 재구성)
  - **두 실제 워커 동시 겹침: `7.956초`**, 열린 방 `lead` (`w1F:tV`/`pZ`) · `faq` (`w1F:tX`/`p11`) · `troubleshooting` (`w1F:tW`/`p0`)
  - `feat/faq` 커밋 `3e5bb42b5be7d846d11f2a2e35d2412ce2de81ef` (`docs/faq.md` 파일 1개, FAQ 6문답, 근거 `F1`~`F6`)
  - `feat/troubleshooting` 커밋 `58507f95b28de7f118c9f04b96a4105cbdcce5ec` (`docs/troubleshooting.md` 파일 1개, 문제 해결 6항목, 근거 `F1`~`F6`)
  - `main` 브랜치(`9f8ef88935aa8908f4cfc2a9f9f3e67d9436654e`) **무변경**, `git_remotes: []` (외부 푸시 0건).

---

## 실제 돌려 본 전체 검증 기록 요약

이 실습실의 핵심 검증 기록은 모두 JSON 파일로 그대로 보관되어 있습니다.

### 1) `run.py` 핵심 A · B · C — 실제 3건 + 연습 3건, 총 6건 PASS ([verified-runs.json](verified-runs.json))

| 구분 | 시나리오 | 실측 폴더 | 입력 | 열린 방/책상 (`lead` / 워커 1 / 워커 2) | 실측 수치 | 영수증(`receipt`) | 결과 |
|---|---|---|---|---|---|---|---|
| **실제** | **A (병렬 조사)** | `runs/pi-demo-A-86t8jo9i` | `live` | `w1F:tD`/`pH` · `w1F:tE`/`pJ` (`github`) · `w1F:tF`/`pK` (`x`) | 전체 약 17.39초 · **워커 겹침 3.053초** | `32b2c0571dd7eb6c` | **PASS** |
| **실제** | **B (구현·리뷰)** | `runs/pi-demo-B-77t_it62` | `fixture` | `w1F:tG`/`pM` · `w1F:tH`/`pN` (`builder`) · `w1F:tJ`/`pP` (`reviewer`) | 전체 약 24.47초 · 테스트 4건 통과 | `b894aef3b937f87c` | **PASS** |
| **실제** | **C (인계)** | `runs/pi-demo-C-i85l18z_` | `fixture` | `w1F:t9`/`pD` · `w1F:tA`/`pE` (`first`) · `w1F:tC`/`pG` (`successor`) | 전체 약 20.45초 · 체크포인트 해시 일치 | `b8bb1ecdf83adfb1` | **PASS** |
| **연습** | **A (병렬 조사)** | `runs/pi-demo-A-a6skdo4r` | `fixture` | — | 고정 응답 통과 | `66162dfbed37d204` | **PASS** |
| **연습** | **B (구현·리뷰)** | `runs/pi-demo-B-k10qxbnw` | `fixture` | — | 고정 응답 통과 | `461b8864efeafe19` | **PASS** |
| **연습** | **C (인계)** | `runs/pi-demo-C-e0qmw30k` | `fixture` | — | 고정 응답 통과 | `e67bf471da5597bc` | **PASS** |

실행 폴더(`runs/`) 원본은 공개본에 올리지 않았습니다. 여섯 건의 요약은 [verified-runs.json](verified-runs.json)에 있습니다.

### 2) 현장·스냅샷·FoxNotes 검증 기록

| 실습 | 검증 파일 | 핵심 실측 결과 |
|---|---|---|
| 현장 브라우저 시연 (`stage/river.py`) | [stage/evidence.json](stage/evidence.json) | GitHub DOM **15 → 10**, X 로그인 리다이렉트 **0건**, 1차 검증 실패 수정(`review_corrections: 1`) 후 GitHub 근거 트렌드 3개 통과 |
| 고정 20건 스냅샷 (`snapshot/replay.py`) | [snapshot/verified.json](snapshot/verified.json) | `offline`·`herdr` 모두 **PASS**, **20 → 6**, 실제 워커 겹침 **4.332초** |
| FoxNotes 기본 Herdr 재구성 (`foxnotes/replay.py`) | [foxnotes/verified.json](foxnotes/verified.json) | **PASS**, 확장 미설치, 두 worktree 각 파일 1개(6+6) 커밋, `main` 무변경, 실제 워커 겹침 **7.956초** |

---

## 이 실습실 파일 안내

- [lab.html](lab.html) — 원본 영상 링크·장면 시간표·명령 복사를 한 화면에 모은 실습실 페이지
- [RIVER-DEMO.md](RIVER-DEMO.md) — RiverAi7z 30.47초 원본 큐시트, 진행자 프롬프트 4개, 파일 SHA-256 대조표
- [ADDITIONAL-LABS.md](ADDITIONAL-LABS.md) — FoxNotes(기본 Herdr 재구성 vs 원본 확장 분리), Pi Cowboy 5개 하네스, Owain Lewis `/ticket` 확장 실습지
- [stage/README.md](stage/README.md) — `stage/river.py` 실제 브라우저 현장 진행 안내와 X 로그인 경계
- [run.py](run.py) · [verify.py](verify.py) · [verified-runs.json](verified-runs.json) — 핵심 A·B·C 실행기, 자동 검증기, 실측 6건 PASS 기록
- [snapshot/replay.py](snapshot/replay.py) · [snapshot/sources.json](snapshot/sources.json) · [snapshot/verified.json](snapshot/verified.json) — 10+10 고정 표본 6트렌드 실습기와 검증 기록
- [foxnotes/replay.py](foxnotes/replay.py) · [foxnotes/input.json](foxnotes/input.json) · [foxnotes/verified.json](foxnotes/verified.json) — 기본 Herdr FoxNotes 2브랜치 worktree 실습기와 검증 기록
- [fixtures/research.json](fixtures/research.json) — 시나리오 A 오프라인 발췌 자료

---

## 그래서 지금 어디까지 하면 성공인가요?

- **1단계 최소 성공:** [lab.html](lab.html)에서 30.47초 영상을 보시고, 검은 창에서 `--mode replay` A·B·C 세 줄과 `python3 snapshot/replay.py --mode offline`을 돌려 모두 `PASS`가 뜨면 기본 흐름은 잡으신 겁니다.
- **2단계 전체 성공:** Herdr 안에서 `pi -p` 인증을 확인한 뒤 `run.py --mode herdr`, `snapshot/replay.py --mode herdr --workspace "$HERDR_WORKSPACE_ID" --timeout 180`, `foxnotes/replay.py --workspace "$HERDR_WORKSPACE_ID" --timeout 180` 중 하나 이상을 돌려 방 3개가 열리는 것을 보시고, `run.py` 결과는 `python3 verify.py <실행폴더>`까지 통과하면 완전히 성공이에요.
- 브랜치 분리, 5개 하네스 혼합, 로컬 티켓 worktree 같은 다른 작업 분담 방식까지 살펴보고 싶으시면 [ADDITIONAL-LABS.md](ADDITIONAL-LABS.md)로 이어서 보시면 됩니다.
