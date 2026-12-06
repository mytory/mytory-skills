---
name: open-code-review
description: >
  OCR의 네이티브 리뷰 파이프라인과 별도 설정된 모델 제공자로 워크스페이스 변경사항, PR,
  커밋, 브랜치 비교를 리뷰합니다. 라인 단위 지적을 생성하며 커밋된 변경사항의 동작과
  영향을 기본으로 설명합니다. 코드 수정은 요청 시에만 수행합니다. 네이티브 모드를 원하거나
  OCR 제공자가 설정된 경우 사용하세요. 별도 OCR 자격 증명 없이 호스트 에이전트 모델로
  리뷰하려면 open-code-review-delegate를 선택하세요.
license: Apache-2.0
compatibility: >
  `ocr` CLI 설치 필요(`npm install -g @alibaba-group/open-code-review` 또는 GitHub
  릴리스 바이너리). 첫 실행 전에 지원되는 LLM 제공자 설정이 필요합니다
  (프로토콜: Anthropic, OpenAI Chat Completions, OpenAI Responses, AWS Bedrock).
metadata:
  author: alibaba
  homepage: https://github.com/alibaba/open-code-review
  version: "1.0.0"
---

# Open Code Review

## 워크플로우

### 1단계: 비즈니스 컨텍스트 수집

리뷰 대상(커밋, 브랜치 또는 변경사항)을 분석하여 간결한 비즈니스 컨텍스트를 추출합니다.
이 컨텍스트를 `--background`로 전달하면 리뷰 품질이 향상됩니다.

### 2단계: 코드 리뷰 실행

**GitHub PR 모드:** 양의 정수만 주면(예: `42`) 이 체크아웃에서 GitHub CLI 기본 저장소(포크의 경우 upstream일 수 있음)의 PR을 선택합니다. `pr` 접두사는 생략할 수 있습니다. PR 번호나 GitHub PR URL을 받으면 설치된 스킬 경로를 `SKILL_DIR`로 해석해 `python3 "$SKILL_DIR/scripts/review_pr.py" <id-or-url>`을 한 번 실행하세요. 명시된 `--repo OWNER/REPO`나 `--background`는 그대로 전달합니다. 출력된 `run.json`과 그 결과 파일을 읽고, 3단계 보고 시 해석된 PR URL, 리뷰한 리비전, 최신 여부(`freshness`), 산출물 경로를 함께 알립니다. 실패 시 브랜치 리뷰로 우회하지 말고 실패한 단계를 보고하세요. Python 3와 인증된 `gh`는 PR 모드에서만 필요합니다.

GitHub PR 도우미는 `OCR_HOME`이 설정되지 않았거나 비어 있어야 합니다. 사용자 지정 또는 마운트된 저장소를 쓸 때는 네이티브 `ocr review` 명령을 직접 실행하세요.

PR 모드는 PR 내부 규칙이 아니라 내장 규칙과 사용자 리뷰 규칙만 사용합니다. MCP 서버가 설정되어 있거나 PR이 Git 필터링 메타데이터를 변경하면 중지하며, 이 정책 중지를 우회하지 마세요.

**그 밖의 경우 `ocr review`를 바로 실행하세요.** `command -v ocr`이나 `ocr --version`으로 먼저 확인하지 마세요. 정상 경로에서 불필요한 도구 호출만 늘어납니다.

워크스페이스 리뷰에서는 리비전 플래그와 `--analysis`를 생략합니다. **가능하면 `--background`로 비즈니스 컨텍스트를 전달**하세요:

```bash
ocr review --audience agent --background "비즈니스 컨텍스트"
```

**인자 처리:**

- **배경 컨텍스트** (권장): `--background "컨텍스트"` 또는 `-b "컨텍스트"`로 비즈니스 컨텍스트를 제공하여 리뷰 품질 향상
- **기본값** (사용자 인자 없음): 스테이징, 언스테이징, 추적되지 않은 변경사항 모두 리뷰 (워크스페이스 모드)
- **특정 커밋**: `--commit` 또는 `-c`로 특정 커밋을 부모와 비교하여 리뷰
- **브랜치 비교**: `--from <ref>`와 `--to <ref>`로 두 ref 간 diff 리뷰
- **기준 브랜치 대비 현재 브랜치**: `--from <ref>`만 주면 대상이 `HEAD`로 기본 설정되며 `--from <ref> --to HEAD`와 같습니다. merge-base부터 HEAD까지 커밋된 변경사항을 리뷰하며 스테이징·언스테이징·추적되지 않은 변경사항은 제외합니다. 워크스페이스 변경사항을 리뷰하려면 두 ref를 모두 생략하세요.
- **타임아웃**: 리뷰 그룹당 실효 타임아웃 = `--timeout` × 리뷰 라운드. 기본 `--timeout 15`에 기본 effort `medium`(2라운드)이면 30분, `low`/`high`는 각각 15/45분입니다.
- **동시성**: 기본 동시성은 8개 파일 워커; rate limit에 걸리면 `--concurrency <n>`으로 감소
- **미리보기 모드**: `--preview` 또는 `-p`로 LLM 실행 없이 리뷰할 파일 목록 미리보기
- **출력 파일**: `--output <path>`로 전체 결과를 stdout 대신 파일에 기록합니다.

**자주 사용되는 호출 패턴:**

| 사용자 요청 | 실행할 명령어 |
|------------|--------------|
| "내 변경사항 리뷰해줘" / "작업 중인 코드 리뷰" | `ocr review --audience agent -b "컨텍스트"` |
| "feature 브랜치 리뷰" | `ocr review --audience agent -b "컨텍스트" --from <base> --to <브랜치> --analysis --format json` |
| "main 대비 현재 브랜치 리뷰" | `ocr review --audience agent -b "컨텍스트" --from main --analysis --format json` |
| "커밋 abc123 리뷰해줘" | `ocr review --audience agent -b "컨텍스트" --commit abc123 --analysis --format json` |
| "뭐가 리뷰될지 미리보기" (dry-run) | `ocr review --preview` |

**동작 및 영향 분석:**

새 커밋이나 범위 리뷰(`--commit` 또는 `--from`)에서는 기본적으로 `--analysis`를 함께 넣어 리뷰와 분석을 동시에 실행합니다. 호출자가 다른 형식을 요청하지 않았다면 JSON을 사용하고, 호출자의 저장소·리비전·배경·출력 경로는 그대로 유지합니다.

워크스페이스 리뷰, `--preview`, `--resume`, `--format sarif`, 또는 사용자가 명시적으로 분석 생략을 요청한 경우에는 `--analysis`를 뺍니다. 사용자가 지원되지 않는 모드에서 명시적으로 분석을 요청하면 대상이나 형식을 임의로 바꾸지 말고 충돌을 설명하세요.

**출력 모드:**

- 항상 `--audience agent`를 사용하여 진행 UI를 숨기고 최종 요약만 출력
- **출력 잘림 방지**: 대규모 리뷰나 도구 환경이 제한적인 경우 `--output /tmp/ocr_out.txt`를 전달하고 파일 읽기 도구로 전체를 확인하세요. `tail`이나 `head`로 stdout을 파이프하면 앞부분의 리뷰 코멘트가 유실됩니다.

**실패 시:** `ocr review`가 0이 아닌 코드로 종료되면(예: LLM 연결 오류) 무작정 재시도하지 말고, 아래 문제 해결(Troubleshooting) 섹션에서 해당하는 해결책을 확인한 후 다시 실행하세요.

### 3단계: 검증 및 보고

low 심각도를 포함해 OCR 리뷰의 모든 코멘트를 호스트 에이전트가 리뷰 대상 워크스페이스나 정확한 리비전과 대조해 검증해야 할 주장으로 다루세요. 제시된 트리거에서 주장된 결과까지 추적합니다. 일반적인 기능 버그는 해당 경로를 실행하는 가장 작고 안전하며 비파괴적인 확인을 시도하고, 회귀 주장이라면 기준(base)과 비교합니다. PR 모드에서는 현재 브랜치가 아니라 `run.json`에 유지된 `worktree`에서 기록된 SHA의 블롭을 확인하세요. PR이 제공한 코드·테스트·빌드를 실행하거나 정책 중지를 우회하거나 의심되는 취약점을 악용하려 하지 마세요.

PR 결과를 보고하고 요청된 수정을 마친 뒤에는 스냅샷 경로를 알려 주고, 미커밋 수정과 로컬 전용 커밋을 포함해 스냅샷을 삭제할지 물으세요. 답이 없으면 유지합니다. 정리(cleanup)를 해도 보고서, 매니페스트, PR에 이미 푸시된 변경사항은 보존됩니다.

명시적 동의를 받은 뒤에만 해당 실행에 대해 `python3 "$SKILL_DIR/scripts/review_pr.py" --cleanup <run.json>`을 실행하세요. 사용자가 푸시를 요청했다면 먼저 `gh pr view <pr-url> --json headRefOid` 등으로 의도한 커밋이 PR의 원격 head 브랜치에 올라갔는지 확인합니다. 푸시가 실패하거나 확인되지 않으면 스냅샷을 유지하고 이유를 설명하세요. 정리 중 경고나 거부가 나오면 그대로 보고하고 우회하지 마세요.

텍스트와 JSON 모두 발견 사항을 두 그룹으로 나누어 보고하고, 각 그룹 안에서는 OCR 순서를 유지합니다. OCR의 주장·심각도·카테고리·위치·제안은 호스트의 검증 근거와 구분해 적으세요:

- **재현됨(Reproduced):** 트리거, 수행한 확인, 관찰된 결과를 적습니다. 소스 코드 확인은 직접 관찰 가능한 사실을 입증할 수 있지만, 예측된 런타임 동작의 재현은 아닙니다.
- **불확실(Uncertain):** 무엇을 확인했는지, 왜 주장을 확정하지 못했는지, 어떤 근거 또는 메인테이너 판단이 있으면 확정되는지 적습니다. 안전하게 또는 주어진 시간 안에 확인하지 못한 주장도 포함합니다. 관련 없는 테스트의 통과나 한 번의 실패한 시도는 주장을 반박하지 못합니다.

구체적인 반박 근거가 있을 때만 기본 발견 목록에서 해당 주장을 제외합니다. 원본 OCR 결과는 수정하지 않고 보관하며 저장된 경우 경로를 제공합니다. 사용자가 전체 OCR 보고서를 요청하면 `thinking` 같은 내부 필드를 제외하고 원래 코멘트를 별도로 포함합니다. 두 그룹에 발견 사항이 없더라도 가능하면 `review_status`와 `manifest.coverage`에서 리뷰 커버리지와 누락을 보고하세요.

**분석(통합 실행):** `analysis_raw`나 의역 대신 `analysis` Markdown을 그대로 렌더링하고 제목·표 행·목록·주의사항을 모두 보존합니다. 분석 내용과 PR 스냅샷 정보는 호스트 검증과 구분합니다. `analysis_meta.execution_status`와 `analysis_meta.declared_completion`을 구분하고, 분석이 건너뛰어졌거나 실패·미검증 상태라도 리뷰 결과를 버리지 말고 그대로 보고합니다. 보고서가 길어 다 담기지 않으면 생략한 부분과 전체 산출물 경로를 알리세요.

### 4단계: 수정

수정을 적용하기 전에 사용자가 자동 수정을 요청했는지 확인하세요:

- 사용자가 명시적으로 "리뷰하고 수정해줘" 등으로 요청한 경우 자동 수정 진행
- 사용자가 수정 의도 없이 "리뷰"만 요청한 경우 변경 적용 전에 허가 요청

이슈 및 제안 수정 시:

- critical, high, medium 심각도 항목에 집중
- 안전하고 명확하게 정의된 **검증된 이슈**에만 직접 수정 적용; 불확실한 항목은 대신 판단을 요청
- 수동 개입이 필요한 복잡한 수정사항은 수행할 작업을 명확히 설명
- 항상 사용자에게 수정사항을 확인한 후 커밋

**위치 미지정 코멘트 처리:**

`start_line`과 `end_line`이 모두 `0`이면 파일 내 정확한 위치를 찾지 못한 것입니다.
이 경우:

1. 코멘트 내용을 읽어 이슈 파악
2. 코멘트에 언급된 대상 파일 검토
3. 코멘트 컨텍스트를 기반으로 관련 코드 섹션 식별
4. 위치를 검증하고 발견 사항 보고; 정확한 위치가 여전히 불확실하면 파일 수준으로 보고
5. 4단계에 따라 사용자가 편집을 허가한 경우에만 수정 또는 제안 적용

## 사용자 정의 리뷰 규칙

프로젝트별 규칙이 필요한 경우, OCR은 다음 우선순위로 규칙을 적용합니다:

1. `--rule <path>` 플래그 (최우선)
2. `<repo>/.opencodereview/rule.json`
3. `~/.opencodereview/rule.json`
4. 내장 시스템 기본값 (최하위)

기본적으로 첫 번째로 일치하는 사용자 규칙이 내장 시스템 규칙을 대체합니다.
규칙 항목에 `merge_system_rule: true`를 설정하면 일치하는 시스템 규칙과 사용자 규칙이 모두 포함됩니다.

규칙 파일 형식:

```json
{
  "rules": [
    {
      "path": "**/*.java",
      "rule": "모든 새 메서드는 필수 파라미터에 대해 null 검증을 수행해야 합니다",
      "merge_system_rule": true
    },
    {
      "path": "**/*mapper*.xml",
      "rule": "SQL 인젝션 위험 및 누락된 닫는 태그 확인"
    }
  ]
}
```

리뷰 전에 파일에 적용되는 규칙을 미리 확인하려면:

```bash
ocr rules check src/main/java/com/example/Foo.java
```

## 고급 리뷰 옵션

위의 일반적인 플래그 외에도 `ocr review`는 몇 가지 제어 그룹을 제공합니다. 전체 목록은 `ocr review --help`로 확인하세요.

**범위 지정(Scoping)**

- `--exclude '<patterns>'` — 콤마로 구분된 gitignore 스타일 패턴(예: `--exclude '**/generated/*,**/testdata/*'`). `rule.json`의 exclude와 병합됩니다.
- `--background-file <path>` — Markdown 파일에서 리뷰 컨텍스트를 읽습니다. `--background`보다 우선합니다.

**출력(Output)**

- `--format text|json|sarif` — `text`(기본값)는 사람이 읽기용, `json`은 기계 판독 가능한 결과, `sarif`는 GitHub Code Scanning 같은 코드 스캐닝 연동용입니다.

**모델(Model)**

- `--provider <name>` / `--model <name>` — 이번 실행에 한해 설정된 제공자/모델을 재정의합니다(예: 다른 모델로 diff를 재검토; 사용자가 모델명을 지정하며, `ocr llm providers`가 내장 목록을 출력합니다).

**예산(Budget)**

- `--max-tokens <n>` — 그룹당 프롬프트 상한. 설정값 또는 템플릿 기본값(`200000`)이 기본입니다.
- `--max-tokens-budget <n>` — 리뷰 실행 전체의 입력 + 출력 토큰을 제한합니다. 매 LLM 라운드 전에 예산을 확인합니다. 예산을 초과한 그룹에는 결과를 제출할 마지막 라운드가 한 번 허용되고, 이후 그룹은 더 이상 디스패치하지 않습니다. 부분 결과는 그대로 게시되며, 건너뛴 파일은 `failed(budget)`으로 보고됩니다.
- `--analysis-max-tokens-budget <n>` — 분석(Analysis) 전용 별도 소프트 토큰 상한(기본 `0`, 무제한). 사용량은 리뷰 요약이 아니라 `analysis_meta.usage`에 보고됩니다.
- `--no-filter` — 모든 리뷰 코멘트를 유지하고 LLM 사후 필터링 호출을 건너뜁니다.

## 주의사항

- **LLM을 먼저 설정해야 함** — 연결 가능한 LLM이 없으면 `ocr review`는 명확히 실패합니다. 이 경우 아래 문제 해결 섹션을 참고하세요.
- **작업 디렉토리가 중요** — `ocr review`는 현재 디렉토리의 Git 저장소에서 작동합니다. 다른 위치에서 실행하려면 `--repo /path/to/repo`를 사용하세요.
- **워크스페이스 모드에서 추적되지 않은 파일도 리뷰** — 기본 `ocr review`는 스테이징, 언스테이징, *그리고* 추적되지 않은 변경사항을 모두 포함합니다. 범위를 좁히려면 선택적으로 스테이징하세요.
- **큰 diff는 토큰 제한에 걸릴 수 있음** — `MAX_TOKENS`가 프롬프트 예산을 설정합니다(리뷰 템플릿은 `200000`, `ocr scan`은 `58888`). 대화 컨텍스트는 이 프롬프트 예산 안에 머물도록 압축됩니다. 모델 출력은 `MAX_COMPLETION_TOKENS`(`16384`)로 별도 제한됩니다. diff 자체가 `MAX_TOKENS`의 약 80%를 초과하는 파일은 LLM 호출 전에 건너뜁니다.
- **계획 단계(plan phase)는 두 임계값 중 하나로 트리거됨** — 그룹 내 가장 큰 변경 파일이 `PLAN_MODE_LINE_THRESHOLD`(기본 `50`)에 도달하거나, 결합 변경 라인 수가 `PLAN_MODE_GROUP_LINE_THRESHOLD`(기본 `100`)에 도달하는 파일을 2개 이상 보유하면, 본 리뷰 전에 추가 위험 분석 단계를 실행합니다. 지연 시간이 추가되지만 품질이 향상됩니다.
- **`--audience human`을 사용하지 마세요** — 진행 UI가 스트리밍되어 출력을 오염시킵니다. 항상 `--audience agent`를 사용하세요.
- **코멘트 언어는 설정을 따름** — `language` 설정이 리뷰 코멘트 언어를 제어하며 기본값은 `English`이고, 임의의 언어 이름(예: `English`, `中文`)을 사용할 수 있습니다.
- **출력 잘림 방지** — 대규모 리뷰는 출력이 장황합니다. 명령 출력을 `tail`이나 `head`로 파이프하지 마세요. 앞부분의 리뷰 코멘트가 유실됩니다. `--output <path>`를 사용해 전체를 읽으세요.
- **중단된 리뷰 재개** — 실패하거나 중단된 range/commit 리뷰는 동일한 `--from`/`--to` 또는 `--commit` 대상으로 `ocr review --resume <id>`를 사용해 이어갈 수 있습니다(실패 시 `retry with: --resume <id>`로 id가 출력되며, `ocr session list`로 찾을 수도 있습니다). 워크스페이스 재개는 지원되지 않습니다.

## 검증

종료 코드, 출력, stderr에서 실패나 커버리지 누락이 있는지 확인하세요. 종료 코드는 분석이 아니라 리뷰를 반영하므로 통합 실행에서는 3단계의 개별 결과를 함께 확인합니다.

## 문제 해결

**CLI가 없거나 플래그를 인식하지 못함**

- `ocr`을 찾을 수 없으면 `npm i -g @alibaba-group/open-code-review@latest`로 최신 CLI를 설치하세요.
- 이 스킬이 사용하는 옵션에서 OCR이 `unknown flag`를 보고하면 같은 명령으로 업그레이드를 제안하고 승인을 기다리세요. 사용자가 직접 넣은 옵션이라면 철자와 하위 명령부터 확인합니다. 플래그를 임의로 빼지 마세요.
- 설치 또는 승인된 업그레이드가 성공하면 원래 명령을 한 번 다시 실행합니다. 그래도 실패하면 재시도하거나 요청을 바꾸지 말고 오류를 보고하세요.

**`ocr review`가 LLM 연결 오류로 실패**

OCR 자격 증명이 없으면 새 키를 요구하기보다 `open-code-review-delegate`를 제안하세요. 해당 스킬이 없다면 `npx skills add alibaba/open-code-review --skill open-code-review-delegate`를 안내합니다. 사용자 동의 없이 모드를 바꾸지 마세요. 네이티브 모드를 계속하려면 아래 방법으로 제공자 연결을 진단하거나 설정하세요. 호스트 에이전트 로그인은 OCR 자격 증명이 아닙니다.

대화형 설정(권장):

```bash
ocr config provider
```

수동 설정(대안):

```bash
ocr config set llm.url https://api.anthropic.com/v1/messages
ocr config set llm.auth_token <api-key>
ocr config set llm.model claude-opus-4-6
ocr config set llm.use_anthropic true
```

`ocr llm test`로 연결을 확인하세요. 네이티브 모드에 자격 증명이 필요하면 대화에 비밀 키를 붙여 넣게 하지 말고 로컬에서 직접 설정하도록 요청하세요. 절대 API 키를 임의로 생성하거나 하드코딩하지 마세요.

## 참고 자료

- 전체 문서: https://github.com/alibaba/open-code-review
- NPM 패키지: https://www.npmjs.com/package/@alibaba-group/open-code-review
- 이슈 트래커: https://github.com/alibaba/open-code-review/issues
