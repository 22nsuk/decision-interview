# Decision Interview

[English](README.en.md) · [변경 사항](CHANGELOG.md) · [평가 방법](evals/README.md)

계획을 검토하다 보면 이미 정한 내용을 다시 묻거나, 중요한 선택을 남겨둔 채 세부사항으로 흐를 수 있습니다.
“질문해줘”라는 요청만으로는 무엇부터 묻고 언제 마칠지 충분히 정해지지 않습니다.
Decision Interview는 결과를 바꿀 미결정 사항과 그 선행 조건을 찾아 질문하는 독립 스킬입니다.
대화에서 정한 조건을 보존하고, 다음 행동에 필요한 만큼 명확해지면 결정과 남은 쟁점을 정리합니다.

## 핵심 동작

- 현재 대화와 지정 자료를 먼저 확인하고, 조사할 사실과 사용자가 정할 선택을 구분합니다.
- 여러 안건의 순서와 의존 관계를 대화에 보이는 짧은 목록으로 유지하며 기본적으로 한 번에 한 질문을 합니다.
- 개선 목표가 열려 있으면 “무엇이 달라졌으면 하나요?”부터 묻습니다. 검토한 자료는 질문의 배경으로 쓰고, 목표가 이미 정해졌으면 다음 선택으로 넘어갑니다.
- 질문의 초점이 맞지 않는다고 하면 남은 선택지를 다시 권하지 않습니다. 이해한 목표를 다시 말하고, 새 목표가 아직 불분명하면 열린 질문부터 합니다. 목표와 다음에 비교할 것을 함께 말했다면 바로 그 비교로 넘어갑니다. 후보 하나만 뺐을 때는 나머지로 계속 비교합니다.
- 선택지는 같은 상황에서 무엇을 하고, 결과가 어떻게 달라지며, 무엇을 감수하는지 비교합니다. 여러 안을 조합한 답도 받습니다.
- 질문과 선택지 전체를 턴의 마지막 채팅 메시지에 남기는 것이 기본입니다. 호스트의 선택 UI는 답할 때까지 보이고 답할 수 있으며, 자유 입력을 받고, 시간이 지나도 기본값을 제출하지 않는다고 확인된 경우에만 사용합니다. 답하기 전에 턴이 끝난다면 턴 종료 후에도 선택지를 보고 답할 수 있어야 합니다. 사용자가 선택지를 잃어버렸다고 하면 원래 순서로 다시 보여줍니다.
- 확인된 결정·사실·제안·불확실성을 구분하고, 수치·단위·금지 조건·예외·순서를 보존합니다.
- 결정 변경의 영향을 받는 선택만 다시 살피고, 조건 충돌이나 불분명한 위임 범위는 필요한 부분만 확인합니다.
- 반복해서 보류되는 질문은 근거 수집이나 다음 행동으로 연결합니다. 요약과 인계문에는 자격 증명을 넣지 않고 필요한 개인정보만 남깁니다.

고정 질문 수, 모호성 점수, 필수 보조 에이전트, MCP 서버, 자동 파일 저장을 요구하지 않습니다.
스킬 본문은 영문이며 대화는 사용자의 언어를 따릅니다.

### 답변 대기 설정

기본값 `wait`에서는 원래 질문만 하고 답을 기다립니다. 답이 늦어져도 대기 시간을 따로 묻지 않습니다. 인터뷰 중에는 자연어로 덮어쓸 수 있습니다.

- “이번 인터뷰에서는 질문마다 2분 기다리고, 답이 없으면 그 질문을 보류하고 다음 독립 안건으로 넘어가줘.”
- “이번 질문만 5분 뒤에도 답이 없으면 1안을 가정하고 계획을 이어가줘.”
- “이제부터는 내가 답할 때까지 기다려줘.”

시간은 질문이 표시된 시점부터 잽니다. 답이 없고 대체안을 지정해 두었다면 그 안을 먼저 적용합니다. 그 선택에 따라 정할 수 있게 된 사항도 이어서 묻고, 요약에 대체안을 사용한 경위를 남깁니다. 대체안이 없으면 질문을 보류하고 다음 독립 안건으로 넘어갑니다. 그런 안건도 없으면 무엇이 미결인지 정리합니다. 호스트가 질문에 답할 수 있는 상태로 시간을 재고 대화를 재개할 수 없거나 시간 제한 지침을 읽을 수 없다면 그 한계를 알리고 답을 기다립니다. 이 절차는 시간 제한을 쓸 때만 읽는 [references/timed-replies.md](skills/decision-interview/references/timed-replies.md)에 있습니다.

모든 인터뷰에 다른 기본값을 쓰려면 호스트가 읽는 본인 지침 파일(Codex의 `AGENTS.md`, Claude Code의 `CLAUDE.md`)에 아래처럼 양수와 시간 단위로 적어 둡니다. 스킬은 설치된 기본값보다 사용자 지침을 우선하며, 이 설정은 스킬을 업데이트해도 유지됩니다.

```text
decision-interview 스킬의 응답 정책은 `after 2 minutes`로 한다.
```

설치한 [SKILL.md](skills/decision-interview/SKILL.md)의 `Default reply policy` 값을 직접 바꿀 수도 있지만, 설치본을 교체하는 업데이트 때마다 다시 바꿔야 합니다.

### 언제 충분히 명확한가

다음 행동의 결과·범위·중요한 제약이 구체적이고, 그 행동을 바꿀 선택이 결정되었거나 명시적으로 위임되었으면 종료를 검토합니다.
구체적인 안을 원할 때는 대표 상황 하나에서 사용자가 무엇을 선택하고 어떤 결과를 보게 되는지 짚어봅니다. 지금까지의 답으로 여전히 서로 다른 핵심 동작이 가능하다면, 그 차이를 결정할 질문을 이어갑니다.
남은 불확실성도 그 행동을 진행할 수 있는 처리 방법이 정해졌거나 이후 단계에만 영향을 주어야 합니다.
예를 들어 성능을 측정할 실험은 시작할 수 있어도, 측정 결과가 없는 상태에서 출시까지 준비되었다고 판단하지 않습니다.
중단 요청·시간 소진·근거 부족으로도 인터뷰를 마칠 수 있지만, 그때는 진행 가능한 일과 막힌 일을 구분합니다.

### 실행 권한 예시

- “오늘은 논의만 하자” 이후 “버튼 문구는 Save draft로 정하자”라고 하면 결정만 기록합니다. 이 선택 자체는 파일 수정 승인이 아닙니다.
- 인터뷰 중 “이제 `index.html`의 버튼 문구를 Save draft로 바꿔줘”라고 요청하거나, 앞서 “문구가 정해지면 그 파일을 수정해줘”라고 승인했다면 해당 수정은 다시 승인받지 않고 진행합니다. 로컬 수정 승인에 게시·배포까지 포함되지는 않습니다.

새로운 실행 요청·제한·승인 철회를 반영하며, 중요한 실행 범위가 불분명할 때만 필요한 부분을 확인합니다.
스킬이 권한을 부여하는 것이 아니라 사용자의 유효한 요청과 호스트의 지침·권한이 실행 범위를 정합니다.

## 사용 예시

아이디어나 계획에 관해 **질문을 통한 논의를 원할 때** 사용합니다.
일반적인 사실 질문, 코드 리뷰, 이미 명확한 수정 작업을 긴 인터뷰로 전환하지 않습니다.
다른 작업으로 바꾸거나 중단을 요청하면 인터뷰 모드를 종료합니다.

### 아이디어 구체화

```text
$decision-interview 개인용 독서 기록 도구를 만들고 싶어.
어떤 불편을 해결할지부터 질문으로 구체화해줘.
```

### 계획 검토

```text
$decision-interview 첨부한 데이터 이전 계획을 질문으로 검토해줘.
특히 중단 시간과 실패 시 복구 조건을 살펴보고, 구현은 아직 하지 마.
```

예를 들어 이전 대상 100건 중 한 건의 검증이 실패하면 어떤 결과를 원하시나요?

1. **100건을 함께 보류한다.** 오류를 고칠 때까지 기존 데이터로 운영합니다. 한 묶음으로 검산할 수 있지만 정상인 99건도 기다립니다.
2. **99건을 먼저 반영한다.** 정상 데이터는 바로 사용할 수 있습니다. 담당자는 보류한 한 건을 나중에 재처리하고 누락 여부를 대조해야 합니다.

### 깊이와 재량 지정

```text
$decision-interview 이 계획에서 결과를 바꿀 중요한 선택만 물어봐줘.
UI 세부사항은 맡길게. 답을 모르면 보류할 수 있게 해줘.
```

### 결정 변경 — 진행 중인 인터뷰에서

```text
아까 오프라인 전용으로 정한 결정을 바꾸고 싶어. 온라인 연결을 허용할게.
그 결정에 의존하던 저장 방식은 다시 보고, CSV 내보내기 조건은 유지해줘.
```

### 시간 제한과 종료 — 진행 중인 인터뷰에서

```text
인터뷰가 너무 길어. 질문은 여기서 마치고 핵심 결정과 미해결 사항만 정리해줘.
미해결 사항 때문에 어떤 다음 작업이 막히는지도 알려줘.
```

Claude Code에서는 시작 명령의 `$decision-interview`를 설치 방법에 맞게 바꿉니다. 스킬 폴더를 복사했다면 `/decision-interview`, 플러그인으로 설치했다면 `/decision-interview:decision-interview`를 씁니다.
claude.ai 채팅에서는 `/`를 입력하거나 **+** 버튼을 눌러 메뉴에서 스킬을 고른 뒤, 시작 명령을 뺀 나머지 내용을 입력합니다.
명령어 없는 “질문으로 내 계획을 검토해줘”는 **자연어 선택을 허용한 호스트 설정**에서 사용할 수 있습니다.
설치만으로 모든 호스트가 이 요청에 스킬을 선택한다고 가정하지 않습니다.

## 설치

설치할 단위는 [skills/decision-interview](skills/decision-interview) 폴더 전체입니다.
스킬 본체는 [SKILL.md](skills/decision-interview/SKILL.md)이며,
`references/timed-replies.md`에는 시간 제한 진행 절차가,
`agents/openai.yaml`에는 Codex의 표시 정보와 호출 정책이 들어 있습니다.
사용할 때 실행 스크립트나 개발용 패키지를 설치할 필요는 없습니다.

| 환경 | 프로젝트 범위 | 사용자 범위 | 직접 호출 |
|---|---|---|---|
| Codex CLI / IDE | `.agents/skills/decision-interview/` | `~/.agents/skills/decision-interview/` | `$decision-interview` |
| Claude Code | `.claude/skills/decision-interview/` | `~/.claude/skills/decision-interview/` | `/decision-interview` |

저장소를 내려받은 뒤 다음 새 설치 명령 중 하나를 실행합니다. 아래 예시는 저장소 루트 기준이며,
다른 위치에서는 스크립트의 절대 경로를 사용합니다. 설치 원본은 현재 작업 폴더가 아닌 스크립트 위치를 기준으로 찾으므로 Git이 없는 ZIP 다운로드본에서도 사용할 수 있습니다.
기본 목적지는 사용자 범위의 Codex 폴더입니다. Windows 네이티브와 WSL을 함께 사용한다면 도구를 실행하는 쪽에 설치합니다.

### Bash — macOS / Linux / WSL

[설치 스크립트](scripts/install.sh)를 Bash로 실행합니다. `source`로 불러오지 않습니다.

```bash
bash scripts/install.sh
```

Claude Code는 대신 `bash scripts/install.sh "$HOME/.claude/skills/decision-interview"`를 실행합니다.
프로젝트 범위에 설치하려면 인자로 해당 프로젝트의 `.agents/skills/decision-interview` 또는 `.claude/skills/decision-interview` 경로를 전달합니다.
상대 목적지는 명령을 실행한 작업 폴더를 기준으로 해석합니다.

### PowerShell — Windows PowerShell 5.1 / PowerShell 7

[설치 스크립트](scripts/install.ps1)를 호출 연산자 `&`로 실행합니다. 점 소싱으로 불러오지 않습니다.

```powershell
& .\scripts\install.ps1
```

Claude Code는 대신 `& .\scripts\install.ps1 -Destination (Join-Path $HOME ".claude/skills/decision-interview")`를 실행합니다.
프로젝트 설치도 `-Destination`으로 경로를 지정하며, 상대 목적지는 현재 PowerShell 작업 폴더를 기준으로 합니다.

두 스크립트는 기존 목적지가 파일·폴더·심볼릭 링크인 경우 중단하며 끊어진 링크도 덮어쓰지 않습니다.
설치 전에 `SKILL.md`, `agents/openai.yaml`, `references/timed-replies.md`가 모두 있는지 확인하고, 복사된 세 파일의 내용이 각각 원본과 일치해야 성공을 보고합니다.
복사·검증 실패 시 이번 실행이 만든 미완성 설치 또는 임시 복사본만 정리합니다. 이미 존재했거나 다른 설치 프로세스가 먼저 만든 목적지는 삭제하지 않습니다.
정리에 실패했거나 프로세스가 강제 종료되었다면 남은 경로를 확인한 뒤 재시도합니다. 부모 폴더는 정리 대상에 포함하지 않습니다.
호스트 설정과 호출자의 변수·현재 작업 폴더는 변경하지 않습니다.

### 플러그인 — claude.ai / Claude Code

저장소 자체가 플러그인 하나를 담은 마켓플레이스입니다. 폴더 복사 대신 이 방법을 쓰면 `main`의 변경을 받을 수 있습니다.

- **claude.ai**: [플러그인 페이지](https://claude.ai/customize/plugins)의 **Add → Add marketplace**에 `22nsuk/decision-interview`를 입력하고 플러그인을 추가합니다. 마켓플레이스의 **Sync automatically**를 켜면 변경이 자동으로 반영됩니다. 끄고 쓸 때는 **Check for updates**로 받습니다. 이 플러그인은 같은 계정으로 로그인한 Claude Code에도 동기화됩니다. 터미널에서는 [v2.1.273 이상](https://code.claude.com/docs/en/plugins/loading)이 필요하며, 추가한 뒤 Claude Code를 새로 시작할 때 동기화됩니다.
- **Claude Code에만 설치**: 아래 명령을 실행합니다. 이 설치는 해당 컴퓨터에만 적용되고 claude.ai 계정에는 추가되지 않습니다. 두 곳에서 모두 쓰려면 claude.ai에 추가합니다.

```text
/plugin marketplace add 22nsuk/decision-interview
/plugin install decision-interview@decision-interview
```

Claude Code에 직접 추가한 마켓플레이스는 자동 갱신이 기본으로 꺼져 있습니다. `/plugin`의 **Marketplaces** 탭에서 이 마켓플레이스의 자동 갱신을 켜거나, 셸에서 다음 명령으로 갱신합니다.

```bash
claude plugin update decision-interview@decision-interview
```

어느 방법이든 열려 있는 세션에서는 `/reload-plugins`를 실행해야 새 내용이 적용됩니다. 새 세션에는 바로 적용됩니다.
플러그인 선언에는 `version`이 없어 새 커밋이 곧 새 버전으로 인식됩니다. 스킬 본문의 개정은 `metadata.version`으로 확인합니다.

새로 설치한 플러그인이 동작하는지는 환경에 맞는 방법으로 확인합니다.

- **Claude Code**: `/decision-interview:decision-interview`로 직접 호출합니다. 폴더로 복사한 기존 스킬이 남아 있으면 `/decision-interview`는 플러그인이 아닌 그 사본을 실행하므로, 새 설치를 확인할 때는 쓰지 않습니다. 자세한 규칙은 [공식 호출 규칙](https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name)에 있습니다.
- **claude.ai**: 채팅에서 `/`를 입력하거나 **+** 버튼을 눌러 [플러그인의 스킬](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)을 고릅니다. 이전에 올린 스킬도 이름이 같으므로, `/` 메뉴에 [함께 표시되는 플러그인 이름](https://claude.com/docs/plugins/overview#use-a-plugin)으로 이 플러그인의 항목인지 확인합니다. `decision-interview:decision-interview`를 입력하면 목록을 좁힐 수 있습니다.

확인을 마친 뒤 **같은 환경의** 중복본만 제거합니다. Claude Code에만 설치했다면 claude.ai에 올린 스킬은 지우지 않습니다. 지우면 claude.ai에서 이 스킬을 쓸 수 없습니다.

### 복사 후 확인과 업데이트

- 목적지를 기준으로 `SKILL.md`, `agents/openai.yaml`, `references/timed-replies.md`가 각각 해당 상대 경로에 있으며 스킬 폴더가 이중으로 중첩되지 않았는지 확인합니다.
- 호스트의 스킬 목록에서 이름과 경로를 확인하고, 같은 이름의 다른 설치본이 선택되지 않는지 살핍니다.
- 아래 호출 정책을 확인한 뒤 직접 호출해 사용합니다. 목록에 보이는 것과 실제 선택·동작은 별도로 확인합니다.
- 업데이트 전 설치본 `SKILL.md`의 `metadata.version` 전체를 [CHANGELOG.md](CHANGELOG.md)의 최신 버전과 비교합니다. 버전은 한국 시간 기준 `YYYY.MM.DD.N` 형식으로 날짜마다 `N=1`에서 시작하고 같은 날 후속 스킬 개정을 배포할 때마다 증가시킵니다. 표시가 없는 설치본은 버전 표시 도입 이전 사본입니다.
- 버전 표시는 스킬 본문의 개정을 식별할 뿐 설치본 전체의 무결성을 보장하지 않습니다. 의도적으로 변경한 로컬 설정을 고려해 해당 버전의 원본과 설치 폴더 전체를 비교하고, 업데이트할 때는 스킬 폴더 전체를 복사합니다.
- 설치본을 직접 수정했다면 호출 정책처럼 보존할 내용을 정한 뒤 백업하고 교체합니다. 새 설치 명령은 업데이트 시 덮어쓰기를 수행하지 않습니다.

## 호출 정책

| 환경·설정 | 명령어 없는 요청으로 선택 | 직접 호출 |
|---|---|---|
| Codex 배포 기본값: `allow_implicit_invocation: false` | 허용하지 않습니다 | 허용합니다 |
| Codex에서 설치본을 `true`로 변경한 경우 | description에 따른 선택을 허용합니다 | 허용합니다 |
| Claude Code 개인·프로젝트 스킬: `on` 또는 override 없음 | description에 따른 선택을 허용합니다 | 허용합니다 |
| Claude Code: `user-invocable-only` | 허용하지 않습니다 | 허용합니다 |

Codex의 설정은 [agents/openai.yaml](skills/decision-interview/agents/openai.yaml)에 있습니다.
자연어 선택을 원하면 **설치한 사본에서** 해당 값을 `true`로 바꿀 수 있습니다.
설치본을 교체하는 업데이트 뒤에는 이 값을 다시 바꿔야 합니다.
배포 기본값은 명시적 호출을 유지합니다.

Claude Code의 `/skills` 메뉴에서는 직접 호출 전용 상태를 **`user-only`**로 표시합니다.
실제로 `.claude/settings.local.json`에 저장되는 값은 다음과 같습니다.
기존 설정이 있다면 해당 항목을 병합하며 파일 전체를 덮어쓰지 않습니다.

```json
{
  "skillOverrides": {
    "decision-interview": "user-invocable-only"
  }
}
```

`name-only`는 이름만 노출하므로 description 선택 평가에 적합하지 않고, `off`는 스킬을 숨깁니다.
이 override 안내는 개인·프로젝트 스킬에 해당하며 플러그인 스킬에는 적용되지 않습니다.
설치 명령은 호스트 설정 파일을 변경하지 않습니다.

공식 참고: [Agent Skills 형식](https://agentskills.io/specification),
[Codex 스킬·호출 정책](https://learn.chatgpt.com/docs/build-skills),
[Claude Code 호출 제어](https://code.claude.com/docs/en/skills#override-skill-visibility-from-settings).
안내 기준일은 2026-11-22입니다.

## 인계와 다음 행동

인터뷰 결과는 기본적으로 대화에 남는 인계문입니다.
목표·범위, 결정과 이유, 사실과 제안, 정확한 제약, 미해결 사항과 해결 조건, 다음 행동과 기존 승인 범위를 담습니다.
API 키나 비밀번호는 제외하고, 개인정보는 다음 작업에 필요한 범위로 제한합니다.
파일 반영이 이미 요청됐다면 기존 명세에 반영할 수 있습니다.

다른 대화나 스킬로 넘길 때는 인계문과 접근 가능한 근거를 함께 제공하고 후속 작업의 범위를 적습니다.

```text
아래 인계문을 기준으로 계획을 작성해줘.
확정한 조건은 유지하고 미해결 항목은 가정으로 확정하지 마.
이번 단계는 계획 작성까지이며 구현이나 외부 게시 승인은 포함하지 않아.
[인계문]
```

이미 구현까지 승인한 작업이라면 필요한 결정이 갖춰진 범위에서 이어갑니다.
인계문을 받았다는 사실만으로 새로운 실행 권한이 생기지는 않습니다.
별도 스킬 이름이나 파일 저장을 필수로 요구하지 않습니다.

## 검증

개발용 검증에는 Python 3.11 이상과 Git이 필요합니다.
격리된 Python 환경에서 저장소 루트를 기준으로 실행합니다.

```text
python -m pip install -r requirements-dev.txt
skills-ref validate skills/decision-interview
python -X warn_default_encoding -W error::EncodingWarning scripts/validate.py
python -X warn_default_encoding -W error::EncodingWarning -m unittest discover -s tests
```

[GitHub Actions](.github/workflows/validate.yml)는 Ubuntu와 Windows에서 스킬 형식·Codex 메타데이터·평가 JSON 스키마와 검사 도구의 회귀 테스트를 실행합니다.
Python의 UTF-8 모드를 끄고 실제 로캘 인코딩을 기록하며, 저장소 검증과 테스트에서는 기본 인코딩 사용 경고를 오류로 처리합니다.
Ubuntu에서는 [Bash 테스트](tests/test_install.sh)를, Windows에서는 [PowerShell 테스트](tests/test_install.ps1)를 PowerShell 7과 Windows PowerShell 5.1에서 각각 실행합니다.
테스트는 실제 설치 스크립트의 복사 결과·기존 경로와 경쟁 상황에서의 보존·필수 파일 누락·복사 실패 정리와 재시도·호출자 상태를 확인합니다.
로컬에서는 `bash tests/test_install.sh`, `pwsh -NoProfile -File tests/test_install.ps1` 또는 `powershell -NoProfile -File tests/test_install.ps1`로 해당 검사를 재실행할 수 있습니다.
macOS의 네이티브 실행은 이 CI에 포함하지 않습니다.

push와 pull request에서는 로컬 문서 링크를 검사합니다.
외부 링크 검사는 Actions의 **Run workflow**(`workflow_dispatch`)로 수동 실행할 때만 수행하므로, 외부 서비스의 장애나 요청 한도가 일반 커밋의 CI를 실패시키지 않습니다.
수동 실행한 외부 링크 검사는 잘못된 링크를 실패로 보고합니다.

[평가 안내](evals/README.md), [35개 사례](evals/cases.json),
[JSON Schema](evals/cases.schema.json)는 스킬 폴더 밖에 있습니다.
CI는 모델과 대화하거나 자연어 발동을 시험하지 않습니다.
실제 발동·조건 보존·질문 품질은 호스트별 대화 시험과 기록이 필요하며, 구조 검증만으로 성능 향상이나 권한 격리를 보장하지 않습니다.

## 설계 참고

질문 절차는 이 저장소의 범위에 맞게 새로 작성했습니다.
아래 프로젝트의 원칙을 참고했으며, 해당 프로젝트를 설치하거나 실행할 필요는 없습니다.

| 참고 자료 | 반영한 관점 |
|---|---|
| [Ouroboros interview](https://github.com/Q00/ouroboros/blob/efedf17ec1f8a12c95e2f44e74001a785917b17a/skills/interview/SKILL.md) · [Seed Closer](https://github.com/Q00/ouroboros/blob/efedf17ec1f8a12c95e2f44e74001a785917b17a/src/ouroboros/agents/seed-closer.md) | 사실과 선택의 구분, 중요한 미결정 사항, 실질적인 종료 판단 |
| [Symposium](https://github.com/Q00/Symposium/tree/60037854824e369b004703de30877a6c88530f60) | 단어의 의미와 범위, 해석 차이, 목표 재진술 |
| [Matt Pocock grilling](https://github.com/mattpocock/skills/blob/abeeaf95660ba9e8b7c753eb38f441ca707a8823/skills/productivity/grilling/SKILL.md) | 선행 결정에 따른 질문 순서 |
| [Superpowers brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) | 목적 발견과 선택 지원의 구분, 위임한 판단 존중 |
| [Spec Kit clarify](https://github.com/github/spec-kit/blob/a4d571229e164e440f8950cac034607bae7b7518/templates/commands/clarify.md) | 중요한 질문의 선별, 답변과 요구사항의 연결 |

참고 문서는 설계 출처이며 스킬 실행 중 읽어야 할 의존 파일이 아닙니다.
