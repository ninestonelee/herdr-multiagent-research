# 추가 확장 실습 3종: FoxNotes 브랜치 위임 · Pi Cowboy 5개 하네스 · 로컬 `/ticket`

> 공개본에는 영상 파일(`media/`)과 실행 기록(`runs/`)을 올리지 않았습니다. 영상은 각 항목의 원문 링크로 보세요.

기본 실습([README.md](README.md))에서 Herdr 방 세 개로 병렬 조사·리뷰·인계를 돌려 보셨다면, 이제 다른 공개 시연 세 편에서 쓰는 역할 분담 방식까지 한 번에 따라 해 보실 수 있습니다.

이 문서에는 아래 세 가지 복사용 단계별 실습을 담았습니다.

1. **FoxNotes 문서 두 갈래 위임:** `feat/faq`(FAQ 6문답)와 `feat/troubleshooting`(문제 해결 6항목)을 서로 다른 worktree·브랜치에서 커밋하기 — **기본 Herdr 재구성([foxnotes/replay.py](foxnotes/replay.py), 로컬 검증 완료)**과 **원본 `pi-herdsman` 확장 방식(원본·코드 대조만, 로컬 미실행)**을 나눠 안내합니다.
2. **Pi Cowboy · 5개 하네스 혼합:** `claude`, `codex`, `opencode`, `pig`, `pi` 5개 도구가 각자 임시 작업방(worktree)에서 0바이트 `hello-from-*.md` 파일을 로컬 커밋하기
3. **Owain Lewis · `/ticket` 로컬 실습:** 외부 GitHub에 아무것도 올리지 않고, 내 컴퓨터 안의 전용 worktree에서 이슈 166을 처리하고 `PR-body.md`만 작성하기

**솔직히, 어디까지 직접 돌려 봤고 어디까지는 원본·코드 대조만 했는지 먼저 구분해 드립니다**

좋은 점만 뭉뚱그려 적으면 따라 하시다가 환경 차이로 막혔을 때 당황하시잖아요. 그래서 확인 범위를 맨 앞에 딱 잘라 둡니다.

- **로컬에서 직접 실행하고 검증 통과까지 마친 것:** 실습 1의 **기본 Herdr 재구성([foxnotes/replay.py](foxnotes/replay.py))**은 이 컴퓨터에서 확장 없이 기본 Herdr + 기본 Pi로 실제 실행해 [foxnotes/verified.json](foxnotes/verified.json) 통과(`PASS`, 두 워커 겹침 `7.956초`)까지 확인했습니다.
- **원본 영상과 고정(pinned) 공개 코드 대조만 마쳤고, 이 컴퓨터에서 로컬 재실행은 하지 않은 것(미검증):**
  1. 실습 1의 **원본 `pi-herdsman` 확장**(이 컴퓨터에 확장 미설치: `No packages installed.`)
  2. 실습 2의 **Pi Cowboy 5개 하네스 혼합**(`pi-cowboy`)
  3. 실습 3의 **Owain Lewis `/ticket` 에이전트 자동 실행**

미실행 세 항목은 도구 버전이나 확장 이름에 작은 차이가 있을 수 있으니, 막히면 각 실습의 '고정 주소(Pinned URL)'와 '막혔을 때 다시 시도하기'를 함께 보시면서 조정해 주시면 됩니다.

---

## 먼저 알아 둘 말

| 나오는 말 | 쉽게 말하면 |
|---|---|
| git 브랜치(branch) | 원래 코드(`main`)를 건드리지 않고 따로 뻗어 나온 작업 갈래 |
| git worktree(워크트리) | 작업 갈래마다 아예 폴더를 하나씩 따로 떼어 주는 임시 작업방. 여러 에이전트가 같은 폴더에서 파일 싸움을 하지 않게 해 줍니다 |
| 리드(Lead) | 큰 일을 맡아 쓰기 담당에게 넘기거나 결과를 모아 검토·회수하는 팀장 |
| 하네스(`harness_type`) | `claude`, `codex`, `opencode`, `pig`, `pi`처럼 AI를 돌리는 각각의 코딩 도구(그릇) |
| 로컬 커밋 | 내 컴퓨터 git 기록에만 저장하고 인터넷(GitHub)에는 올리지 않는 상태 |
| 외부 발행 없음 | `git push`나 `gh pr create`처럼 바깥 GitHub에 글을 올리는 동작을 아예 안 한다는 뜻 |
| Pinned URL(고정 주소) | 나중에 저장소가 바뀌어도 지금 대조한 바로 그 시점 코드로 열리는 커밋 고정 링크 |

---

## 실습 1. FoxNotes 문서 두 갈래 위임 (FAQ 6문답 · 문제 해결 6항목)

한 번에 문서 두 개를 다 쓰라고 시키면 글이 뒤섞이잖아요. 그래서 `feat/faq`와 `feat/troubleshooting` 두 작업 갈래(브랜치)로 쪼개 서로 안 부딪히게 만드는 실습입니다. 여기서는 **지금 당장 돌려 볼 수 있는 기본 Herdr 재구성(검증 완료)**과 **원본 `pi-herdsman` 확장 방식(미실행)**을 확실히 나눠서 안내합니다.

### 원본과 고정 주소 (Pinned URL)

- 로컬 보존 GIF: media/pi-herdsman.gif (3.00초, 45프레임, SHA-256 `73fec294a06b87feb0c2f6622badbd9984bb57ce06acf9a456fc418f307425fb`)
- 원본 GIF 주소: [GitHub 첨부 GIF](https://github.com/user-attachments/assets/e1355ace-aaba-418e-a1d0-1246f1840fc6) (참고: README에 연결됐던 전체 플레이어 파일은 확인 당시 HTTP 404였습니다)
- 원본 저장소: [boadij/pi-herdsman](https://github.com/boadij/pi-herdsman)
- 고정 커밋(`e933705`): [boadij/pi-herdsman @ e933705](https://github.com/boadij/pi-herdsman/tree/e933705)
- 고정 가이드 문서: [docs/guides/project-orchestration.md @ e933705](https://github.com/boadij/pi-herdsman/blob/e933705/docs/guides/project-orchestration.md)

**관찰 경계:** 3.00초 보존 GIF에서 눈으로 직접 보이는 범위는 메인이 리드 두 명에게 위임 지시를 내리고 왼쪽 작업 트리에 `feat/faq`, `feat/troubleshooting` 두 갈래가 나타나는 지점까지입니다. 각 6개 항목 작성, 쓰기 담당 추가 위임, 독립 검토와 커밋 절차는 `e933705` 커밋의 `docs/guides/project-orchestration.md` 원문을 대조해 정리했습니다.

### 1-A. 지금 바로 실행할 수 있는 기본 Herdr 재구성 ([foxnotes/replay.py](foxnotes/replay.py), 로컬 검증 완료)

이 컴퓨터에는 `pi-herdsman` 확장이 깔려 있지 않기 때문에(`No packages installed.`), **확장 없이 기본 Herdr(`0.9.5`)와 기본 Pi(`0.73.0`)만으로** 핵심 동작을 재구성한 실행기를 따로 준비했습니다.

- **역할 구조:** 실제 메인 Pi 1개 → Pi 문서 워커 2개 (`faq`, `troubleshooting`). 원본 `pi-herdsman`처럼 리드 아래에 쓰기 담당을 한 단계 더 두는 계층은 재현하지 않습니다(`herdsman_extension_used: false`, `original_additional_agent_tier_reproduced: false`).
- **동작 방식:** Python이 임시 Git 저장소와 서로 다른 worktree 두 개(`feat/faq`, `feat/troubleshooting`)를 만들고, 두 Pi 워커가 [foxnotes/input.json](foxnotes/input.json)의 명세 근거 `F1`~`F6`에 맞춰 각각 FAQ 6문답(`docs/faq.md`)과 문제 해결 6항목(`docs/troubleshooting.md`)을 작성해 로컬 커밋한 뒤 자동 검증합니다.

**실행 전제:** Herdr 안에서 실행 (`HERDR_ENV=1`, `--workspace` 지정), `herdr`·`pi`(모델 인증 완료)·`git` 설치.

**바로 실행하는 명령:**

```bash
python3 foxnotes/replay.py --workspace "$HERDR_WORKSPACE_ID" --timeout 180
```

실행이 끝나면 출력된 임시 폴더 경로(예: `/tmp/foxnotes-...`) 안의 `repo`에서 두 브랜치와 커밋을 `git show`로 직접 확인해 보실 수 있습니다.

```bash
# <실행폴더> 자리에 foxnotes/replay.py가 출력한 경로를 넣습니다.
git -C "<실행폴더>/repo" branch --list feat/faq feat/troubleshooting
git -C "<실행폴더>/repo" show --stat feat/faq
git -C "<실행폴더>/repo" show --stat feat/troubleshooting
git -C "<실행폴더>/repo" show feat/faq:docs/faq.md
git -C "<실행폴더>/repo" show feat/troubleshooting:docs/troubleshooting.md
```

**실측 검증 기록 ([foxnotes/verified.json](foxnotes/verified.json), 실행 ID `foxnotes-2khne3y9`):**

| 항목 | 실측 결과 |
|---|---|
| 실행 방식 | 기본 Herdr(`0.9.5`) + 기본 Pi(`0.73.0`), `pi-herdsman` 확장 미사용 |
| 열린 방 / 책상 | `lead` (`w1F:tV`/`pZ`) · `faq` (`w1F:tX`/`p11`) · `troubleshooting` (`w1F:tW`/`p0`) |
| **워커 동시 겹침** | **7.956초** |
| `feat/faq` 커밋 | `3e5bb42b5be7d846d11f2a2e35d2412ce2de81ef` — 변경 파일 1개(`docs/faq.md`), 6문답(`F1`~`F6`) |
| `feat/troubleshooting` 커밋 | `58507f95b28de7f118c9f04b96a4105cbdcce5ec` — 변경 파일 1개(`docs/troubleshooting.md`), 6항목(`F1`~`F6`) |
| `main` 무변경 & 원격 | 기준 커밋 `9f8ef88935aa8908f4cfc2a9f9f3e67d9436654e` 변경 0건, `git_remotes: []` (외부 푸시 없음) |
| 최종 판정 | **PASS** |

**막혔을 때 다시 시도하기:** 실패 시 `<실행폴더>` 안의 `*.error.json`을 확인하신 뒤, `foxnotes/replay.py`를 새로 한 번 더 실행하면 새 임시 폴더에서 깨끗하게 다시 시작합니다. 제한시간이 빠듯하면 `--timeout 240`처럼 늘려 주세요.

### 1-B. 원본 `pi-herdsman` 확장 방식 (원본·코드 대조만 완료, 로컬 미실행)

`boadij/pi-herdsman` 확장을 직접 깔아서 원본과 같은 2리드(각 리드가 쓰기 담당에게 추가 위임·독립 검토) 구조를 체험하고 싶으실 때 쓰는 복사용 절차입니다. 이 절차는 **로컬에서 직접 재실행하지 않은 미검증 단계**입니다.

- **전제:** `git`, 모델 인증된 `pi`, 그리고 [boadij/pi-herdsman @ e933705](https://github.com/boadij/pi-herdsman/tree/e933705) 안내대로 설치한 `pi-herdsman` 확장과 백그라운드 실행 환경.

**1) 빈 FoxNotes 연습 저장소 만들기**

```bash
lab_dir=$(mktemp -d /tmp/foxnotes-herdsman-XXXXXX)
cd "$lab_dir"
git init -b main
cat <<'EOF' > README.md
# FoxNotes
오프라인 우선 개인용 마크다운 노트 앱(교육용 연습 저장소)
EOF
git add README.md
git commit -m "chore: FoxNotes 교육용 저장소 초기화"
pwd
```

**2) 메인 Pi에 붙여 넣을 위임 지시문**

> 이 로컬 저장소(FoxNotes)에서 두 명의 독립 Lead에게 문서 작업을 나눠 맡겨 줘.
> 1) 첫 번째 Lead: `feat/faq` 브랜치에서 FoxNotes 사용자용 FAQ 항목 정확히 6개를 `docs/faq.md`로 작성해 줘.
> 2) 두 번째 Lead: `feat/troubleshooting` 브랜치에서 FoxNotes 문제 해결 항목 정확히 6개를 `docs/troubleshooting.md`로 작성해 줘.
> 각 Lead는 직접 다 쓰지 말고 쓰기 담당 워커에게 초안을 위임한 뒤, 돌아온 내용을 독립 검토하고 자기 브랜치에 로컬 커밋까지 마쳐 줘. 원격 푸시는 하지 마. 끝나면 두 브랜치 이름, 커밋 해시, 항목 개수를 보고해 줘.

**3) 검증 명령 (`git show` + 2브랜치 검증)**

```bash
git branch --list feat/faq feat/troubleshooting
git show --stat feat/faq
git show --stat feat/troubleshooting
git show feat/faq:docs/faq.md
git show feat/troubleshooting:docs/troubleshooting.md
```

파일 이름이 다른 경로로 커밋됐으면 `git show --stat`에 찍힌 실제 파일 경로로 `git show feat/faq:<파일경로>`를 열어 보시면 됩니다. 꼬였을 때는 새 임시 폴더를 만들어 1번부터 다시 시작하시는 편이 빠릅니다.

---

## 실습 2. Pi Cowboy · 5개 하네스 혼합 (`hello-from-*.md` 0바이트 로컬 커밋, 로컬 미실행)

이번에는 AI 도구를 한 종류만 쓰지 않고, 서로 다른 코딩 도구 다섯 가지(`claude`, `codex`, `opencode`, `pig`, `pi`)를 한꺼번에 부리는 시연입니다. 각자 자기 임시 작업방(worktree)에 들어가 빈 파일(0바이트) 하나씩을 만들고 로컬 커밋하는 가벼운 '헬로월드' 실습이에요. 이 실습은 원본 MP4와 저장소 코드를 대조해 정리했으며 **로컬 재실행은 하지 않았습니다(미검증)**.

### 원본과 고정 주소 (Pinned URL)

- 로컬 보존 MP4: media/pi-cowboy.mp4 (12.61초, SHA-256 `1b52373a49d2388e1b39635a77f027ba6fbae5093012e80f3d53a294185bebb8`)
- 원본 MP4 주소: [GitHub 첨부 MP4](https://github.com/user-attachments/assets/a063b266-9079-4e3a-adcf-8ca78711bba1)
- 원본 저장소: [electric-dragon-80000v/pi-cowboy](https://github.com/electric-dragon-80000v/pi-cowboy)

**관찰 경계:** 12.61초 원본 영상에서 직접 보이는 장면은 Claude 작업 방(탭)이 빈 Markdown 파일을 만드는 모습, 약 7초에 Codex가 `hello-from-codex.md`를 커밋했다고 표시하는 모습, 약 11초에 Pi가 `hello-from-pi.md`가 0바이트이며 커밋했다고 보고하는 모습, 그리고 워커마다 이름이 다른 worktree가 열린 화면입니다. 다섯 하네스(`claude`, `codex`, `opencode`, `pig`, `pi`) 전체 목록과 `cowboy_agent` 입력 형식(`agents[]`의 `task_name`, `prompt`, `harness_type`), `/cowboy status` 명령은 저장소 코드를 대조해 정리했습니다.

### 도구 설치 및 전제

- `git`, `pi`, 그리고 [electric-dragon-80000v/pi-cowboy](https://github.com/electric-dragon-80000v/pi-cowboy) 안내에 따른 `pi-cowboy` 확장이 필요합니다.
- 하네스 CLI 5종: `claude`, `codex`, `opencode`, `pig`, `pi` (각자 로그인/모델 인증 완료 상태).
- **5개가 다 깔려 있지 않아도 괜찮습니다.** 없는 도구를 억지로 깔지 마시고, 내 컴퓨터에 이미 들어 있는 도구만 골라 `agents[]` 목록을 줄여 실행하신 뒤 실제로 돌린 하네스 이름만 적어 두시면 됩니다.

### 복사용 단계별 실습

**1) 빈 연습 저장소 만들기**

```bash
cowboy_dir=$(mktemp -d /tmp/cowboy-lab-XXXXXX)
cd "$cowboy_dir"
git init -b main
echo "# Pi Cowboy Lab" > README.md
git add README.md
git commit -m "chore: pi-cowboy 연습 저장소 초기화"
pwd
```

**2) `cowboy_agent`로 5개 작업자 동시에 띄우기 (복사용 지시문)**

`pi-cowboy`가 로드된 Pi에서 아래 지시를 보내 `cowboy_agent` 도구를 호출합니다. 각 작업자 항목에는 `task_name`, `prompt`, `harness_type` 세 칸이 그대로 들어가야 합니다.

> `cowboy_agent` 도구를 호출해서 아래 `agents[]` 목록 다섯 개를 각자 독립 worktree에서 실행해 줘. 원격 푸시는 하지 말고, 각 파일은 정확히 0바이트(빈 파일)로 만들어 로컬 커밋만 해 줘.
>
> ```json
> {
>   "agents": [
>     {
>       "task_name": "hello-claude",
>       "prompt": "Create an empty 0-byte file named hello-from-claude.md in this worktree, stage it, and make a local git commit. Do not push.",
>       "harness_type": "claude"
>     },
>     {
>       "task_name": "hello-codex",
>       "prompt": "Create an empty 0-byte file named hello-from-codex.md in this worktree, stage it, and make a local git commit. Do not push.",
>       "harness_type": "codex"
>     },
>     {
>       "task_name": "hello-opencode",
>       "prompt": "Create an empty 0-byte file named hello-from-opencode.md in this worktree, stage it, and make a local git commit. Do not push.",
>       "harness_type": "opencode"
>     },
>     {
>       "task_name": "hello-pig",
>       "prompt": "Create an empty 0-byte file named hello-from-pig.md in this worktree, stage it, and make a local git commit. Do not push.",
>       "harness_type": "pig"
>     },
>     {
>       "task_name": "hello-pi",
>       "prompt": "Create an empty 0-byte file named hello-from-pi.md in this worktree, stage it, and make a local git commit. Do not push.",
>       "harness_type": "pi"
>     }
>   ]
> }
> ```

**3) 실행 중 진행 상태 확인하기**

작업이 도는 동안 Pi 입력창에 아래 명령을 치면 각 작업자가 아직 돌고 있는지, 끝났는지 한눈에 보입니다.

```text
/cowboy status
```

**4) 검증하기 (worktree + 커밋 파일명 + 0바이트 확인)**

```bash
# 1. 작업자별 독립 worktree 목록 확인
git worktree list

# 2. 각 worktree 경로의 최근 커밋 파일명과 바이트 수 확인 (0이 나와야 통과)
# <worktree-경로> 자리에 git worktree list가 보여 준 경로를 넣습니다.
git -C "<worktree-경로>" log -1 --name-only
wc -c "<worktree-경로>"/hello-from-*.md
```

`wc -c` 결과가 정확히 `0`이고 `git log -1 --name-only`에 각 하네스 이름의 `hello-from-*.md`가 찍히면 성공입니다.

**5) 막혔을 때 다시 시도하기**

- 특정 하네스(`opencode`나 `pig` 등)가 설치되어 있지 않거나 로그인 오류로 멈추면, 해당 항목만 `agents[]`에서 빼고 나머지 하네스만으로 다시 돌립니다.
- AI가 파일 안에 안내 문구를 적어 0바이트가 안 나오면, 해당 작업자에게 "내용을 전부 비워 정확히 0바이트로 만들고 다시 커밋해 줘"라고 한 번 더 지시하시면 됩니다.
- 끝난 뒤 남은 worktree는 `git worktree remove "<worktree-경로>"`로 정리합니다.

---

## 실습 3. Owain Lewis · `/ticket` (교육용 로컬 worktree 이슈 166 + `PR-body.md`, 외부 발행 없음, 로컬 미실행)

실무에서는 이슈(티켓) 번호 하나를 던져 주면 AI가 전용 작업방(worktree)을 열고, 코드를 고치고, PR(코드 합치기 요청) 설명문까지 써 주는 흐름을 많이 씁니다. 처음 연습할 때 실제 GitHub에 이슈나 PR을 잘못 올리면 곤란하잖아요. 그래서 Owain Lewis의 `/ticket` 시연을 **내 컴퓨터 안에서만 안전하게 끝내는 교육용 버전(이슈 166 + `PR-body.md`, 외부 발행 없음)**으로 옮겼습니다. 이 실습 역시 원본 영상과 고정 커밋을 대조해 정리했으며 **에이전트 자동 실행은 로컬 미검증 상태**입니다.

### 원본과 고정 주소 (Pinned URL)

- 원본 YouTube 영상(`ZMehQM2sEjI`): [YouTube 시연 영상 보기](https://www.youtube.com/watch?v=ZMehQM2sEjI)
- 원본 저장소: [owainlewis/youtube-tutorials](https://github.com/owainlewis/youtube-tutorials)
- 고정 커밋(`5b3d3c9`): [owainlewis/youtube-tutorials @ 5b3d3c9](https://github.com/owainlewis/youtube-tutorials/tree/5b3d3c9)

### 도구 설치 및 전제

- `git`과 평소 쓰시는 AI 코딩 에이전트(Claude Code, `pi` 등 `/ticket` 지시를 실행할 도구)만 있으면 됩니다.
- **GitHub CLI(`gh`)나 원격 저장소 로그인은 필요하지 않습니다.** 이 실습은 원격 저장소를 아예 연결하지 않고(`remote` 없음), PR을 바깥에 올리는 대신 로컬 파일 `PR-body.md`로만 남깁니다.

### 복사용 단계별 실습

**1) 로컬 연습 저장소와 교육용 이슈 166 파일 만들기**

```bash
ticket_root=$(mktemp -d /tmp/ticket-166-lab-XXXXXX)
mkdir -p "$ticket_root/repo"
cd "$ticket_root/repo"
git init -b main
mkdir -p tickets src

cat <<'EOF' > src/notes.py
def normalize_title(text: str) -> str:
    return text.strip()
EOF

cat <<'EOF' > tickets/166.md
# Issue 166: 노트 제목 연속 공백 정리

## 문제
`normalize_title("  Herdr   실습   노트  ")`를 호출하면 양끝 공백만 지워지고 가운데 연속 공백이 그대로 남습니다.

## 완료 기준
1. `src/notes.py`의 `normalize_title`이 앞뒤 공백을 제거하고 가운데 연속 공백을 한 칸으로 줄여야 합니다.
2. 빈 문자열이나 공백만 있는 입력은 `""`을 반환해야 합니다.
3. 파이썬 기본 검증 명령으로 위 두 경우를 확인한 결과를 남깁니다.
4. 외부 GitHub 발행(`git push`, `gh pr create`)은 절대 하지 않고, 작업방 루트에 `PR-body.md` 파일로 변경 요약과 검증 결과를 작성합니다.
EOF

git add tickets/166.md src/notes.py
git commit -m "chore: 교육용 이슈 166과 초기 코드 준비"
pwd
```

**2) 이슈 166 전용 로컬 worktree 만들기**

`main` 갈래는 깨끗하게 두고, 이슈 166만 따로 다룰 작업방(`../ticket-166`)을 떼어 냅니다.

```bash
git worktree add -b ticket/166 ../ticket-166
```

**3) 에이전트에 붙여 넣을 `/ticket` 교육용 지시문**

방금 만든 `../ticket-166` 폴더에서 에이전트(Claude Code, `pi` 등)를 열고 아래 지시문을 복사해 보냅니다. (원본 커밋 `5b3d3c9`의 `/ticket` 커스텀 명령을 등록해 두셨다면 `/ticket 166` 뒤에 로컬 안전 조건을 덧붙여 쓰시면 됩니다.)

> 지금 이 worktree(`ticket/166` 브랜치)에서 로컬 티켓 파일 `tickets/166.md`(이슈 166)를 처리해 줘.
> 1) `tickets/166.md`의 완료 기준대로 `src/notes.py`를 수정해 줘.
> 2) 파이썬으로 `normalize_title("  Herdr   실습   노트  ") == "Herdr 실습 노트"`와 `normalize_title("   ") == ""` 두 가지를 직접 실행해 확인해 줘.
> 3) 변경 요약, 수정한 파일, 실행한 검증 명령과 결과, 남은 한계를 담은 `PR-body.md`를 이 worktree 루트에 작성해 줘.
> 4) `src/notes.py`와 `PR-body.md`를 로컬 커밋해 줘.
> 5) **중요:** 원격 푸시(`git push`)나 외부 PR 생성(`gh pr create`)은 절대 하지 마. 로컬 커밋과 `PR-body.md` 작성까지만 하고 끝내 줘.

**4) 검증하기 (worktree · 커밋 · `PR-body.md` · 외부 발행 0건 확인)**

```bash
# 1. 이슈 166 전용 worktree가 분리돼 있는지 확인
git worktree list

# 2. 작업방 안에서 코드 동작 직접 재확인
python3 -c 'import sys; sys.path.insert(0, "../ticket-166/src"); from notes import normalize_title; assert normalize_title("  Herdr   실습   노트  ") == "Herdr 실습 노트"; assert normalize_title("   ") == ""; print("이슈 166 동작 PASS")'

# 3. 로컬 커밋과 PR-body.md 내용 확인
git -C ../ticket-166 log -1 --stat
cat ../ticket-166/PR-body.md

# 4. 원격 저장소가 비어 있는지 확인 (아무 출력도 없으면 외부 발행 0건)
git -C ../ticket-166 remote -v
```

**5) 막혔을 때 다시 시도하기**

- 에이전트가 습관처럼 `gh pr create`나 `git push`를 실행하려고 하면 바로 중단시키고, "외부 발행은 빼고 `PR-body.md` 파일만 로컬에 써 줘"라고 다시 지시하세요. 원격(`remote`)을 등록하지 않았기 때문에 실수로 푸시를 눌러도 바깥으로 나가지 않지만, 확인해 두는 편이 안전합니다.
- `ticket/166` 작업방을 처음부터 다시 만들고 싶으면 원래 저장소(`repo`) 안에서 아래 두 줄로 지우고 2번부터 다시 시작하시면 됩니다.
  ```bash
  git worktree remove --force ../ticket-166
  git branch -D ticket/166
  ```

---

## 확인한 범위와 아직 못 해 본 범위 한눈에 구분하기

어디까지가 실제 돌려 본 결과이고, 어디까지가 원본·코드 대조인지 섞이지 않게 마지막으로 표에 정리해 둡니다.

| 구분 | 대상 | 확인한 것 | 못 한 것 (미검증 범위) |
|---|---|---|---|
| **핵심 실습 ([README.md](README.md))** | `run.py` A · B · C | 실제 Herdr 3건 + 리플레이 3건, 총 6건 로컬 실행 및 `verify.py` 통과 ([verified-runs.json](verified-runs.json)) | 원본 30.47초 영상의 미공개 모델·Herdr 정확한 버전·브라우저 프로필 인증 방식 |
| **스냅샷·현장 ([stage/README.md](stage/README.md))** | `snapshot/replay.py` · `stage/river.py` | 스냅샷 20→6(겹침 4.332초, [snapshot/verified.json](snapshot/verified.json)) 및 현장 GitHub 15→10·1차 수정 통과([stage/evidence.json](stage/evidence.json)) | 비로그인 환경에서의 X 실시간 10건 수집(로그인 리다이렉트로 0건) |
| **확장 실습 1-A (기본 Herdr 재구성)** | [foxnotes/replay.py](foxnotes/replay.py) | 기본 Herdr + 기본 Pi로 실제 메인 + 워커 2개 실행, 2개 worktree 각 파일 1개(6+6) 커밋, `main` 무변경, 겹침 7.956초 **PASS** ([foxnotes/verified.json](foxnotes/verified.json)) | 원본 `pi-herdsman` 확장의 추가 계층(리드→쓰기 담당) 재현은 범위 외 |
| **확장 실습 1-B (원본 확장)** | `boadij/pi-herdsman` (`e933705`) | 보존 GIF(3.00초, 45프레임)와 `docs/guides/project-orchestration.md` 대조 | 이 컴퓨터에서 `pi-herdsman` 확장 설치 및 로컬 재실행 (**미검증**) |
| **확장 실습 2** | Pi Cowboy · 5개 하네스 | 보존 MP4(12.61초)와 `electric-dragon-80000v/pi-cowboy`의 `cowboy_agent` / `agents[]` / `/cowboy status` 코드 대조 | 이 컴퓨터에서의 5개 하네스 로컬 재실행 (**미검증**) |
| **확장 실습 3** | Owain Lewis · `/ticket` | YouTube `ZMehQM2sEjI`와 `owainlewis/youtube-tutorials` 커밋 `5b3d3c9` 대조 후 로컬 이슈 166·`PR-body.md` 안전 실습 설계 | 이 컴퓨터에서의 `/ticket` 에이전트 로컬 재실행 (**미검증**) |

---

## 그래서 지금 뭘 하면 되나요?

1. **지금 바로 검증된 브랜치 위임을 해 보려면:** Herdr 안에서 `python3 foxnotes/replay.py --workspace "$HERDR_WORKSPACE_ID" --timeout 180`을 돌려 `PASS`와 두 worktree 커밋을 `git show`로 확인해 보세요.
2. **도구 설치 없이 티켓 worktree 흐름을 연습하려면:** **실습 3(이슈 166 로컬 worktree + `PR-body.md`)**을 돌려 `git worktree list`, 파이썬 `PASS`, `PR-body.md`, `git remote -v` 비어 있음 네 가지를 확인하시면 성공입니다.
3. **여러 AI 도구가 이미 깔려 있다면:** **실습 2**에서 내 컴퓨터에 있는 하네스 2~3개만 먼저 골라 `hello-from-*.md` 0바이트 커밋과 `/cowboy status`를 확인하시면 충분합니다.
4. 기본 A·B·C와 스냅샷 실습으로 돌아가시려면 [README.md](README.md)로, RiverAi7z 30.47초 큐시트를 보시려면 [RIVER-DEMO.md](RIVER-DEMO.md)로 이동하시면 됩니다.
