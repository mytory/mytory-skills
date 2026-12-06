---
name: web-design-guidelines
description: UI 코드가 Web Interface Guidelines를 지키는지 검토합니다. "UI 리뷰해줘", "접근성 확인해줘", "디자인 감사해줘", "UX 검토해줘", "사이트가 모범 사례를 따르는지 봐줘"라고 할 때 사용합니다.
metadata:
  author: vercel
  version: "1.1.0"
  argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

파일이 Web Interface Guidelines를 지키는지 검토합니다.

## 작동 방식

1. 이 스킬에 포함된 [references/command.md](references/command.md)의 지침을 읽습니다.
2. 지정된 파일을 읽습니다. 지정되지 않았다면 사용자에게 파일이나 패턴을 묻습니다.
3. 지침의 모든 규칙과 대조합니다.
4. 결과를 간결한 `file:line` 형식으로 출력합니다.

## 지침 원본

규칙은 이 스킬의 [references/command.md](references/command.md) 파일에 함께 포함되어 있습니다. 검토할 때마다 해당 파일을 읽으며, 네트워크에서 규칙을 내려받지 마세요.

이 스냅샷은 특정 원본 커밋에 고정되어 있습니다(한국어 번역본):

- Source: https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md
- 원문 SHA-256: `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`

이 파일에 모든 규칙과 출력 형식 지시가 들어 있습니다. `$ARGUMENTS` 자리에는 사용자가 검토를 요청한 파일이나 패턴을 적용합니다.

## 지침 업데이트

스냅샷을 최신 원본 버전으로 갱신하려면:

1. 최신 커밋 SHA 확인: `gh api repos/vercel-labs/web-interface-guidelines/commits/main --jq .sha`
2. 원문 내려받기: `curl -fsSL https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/<SHA>/command.md -o references/command.md`
3. 변경 사항을 검토·번역한 뒤 위 Source URL과 원문 SHA-256(`shasum -a 256`)을 갱신합니다.

## 사용법

사용자가 파일이나 패턴 인수를 주면:
1. [references/command.md](references/command.md)를 읽습니다.
2. 지정된 파일을 읽습니다.
3. 지침의 모든 규칙을 적용합니다.
4. 지침에 지정된 형식으로 결과를 출력합니다.

파일을 지정하지 않았다면 어떤 파일을 검토할지 사용자에게 묻습니다.
