# mytory-skills

> 개인적으로 모은 AI 코딩 에이전트용 스킬 모음입니다.
>
> 원본 스킬들을 한국어로 번역하여 개인 용도로 사용하고 있습니다.

## 설치

Node.js와 npm(`npx`), Git이 필요합니다. [skills CLI](https://github.com/vercel-labs/skills)를 실행하면 설치할 스킬과 사용할 에이전트를 대화형으로 선택할 수 있습니다.

```bash
npx skills add mytory/mytory-skills
```

설치하지 않고 사용 가능한 스킬 목록만 확인하려면:

```bash
npx skills add mytory/mytory-skills --list
```

특정 스킬만 설치하려면 `--skill`을 지정합니다.

```bash
npx skills add mytory/mytory-skills --skill diagnosing-bugs
```

기본 설치 범위는 현재 프로젝트입니다. 모든 프로젝트에서 사용할 수 있도록 사용자 홈에 설치하려면 `-g`를 추가합니다. 다음은 `diagnosing-bugs`를 Codex용으로 전역 설치하는 예시입니다.

```bash
npx skills add mytory/mytory-skills --skill diagnosing-bugs -a codex -g
```

스킬 폴더의 스크립트와 참고 자료도 함께 설치됩니다. 스킬에서 사용하는 외부 도구와 API 인증은 각 `SKILL.md`의 안내에 따라 별도로 준비해야 합니다.

## 📂 스킬 목록 (총 43개)

<details>
<summary><strong>🛠️ 개발 워크플로우</strong></summary>

| 스킬 | 설명 |
|------|------|
| [open-code-review](open-code-review/) | `ocr` CLI로 Git 변경사항 AI 기반 코드 리뷰 수행 |
| [open-code-review-delegate](open-code-review-delegate/) | OCR은 파일 선택·규칙 해석만, 리뷰는 호스트 에이전트가 직접 수행 |
| [code-review](code-review/) | 코드 변경을 단계별로 검토 |
| [mr-risk](mr-risk/) | MR·PR 위험도를 HIGH/LOW로 분류 — diff에서 근거를 먼저 뽑고, 사람이 볼 것과 에이전트 검증으로 넘길 것을 가름 (자작) |
| [diagnosing-bugs](diagnosing-bugs/) | 버그와 성능 저하를 위한 재현 중심 진단 루프 |
| [tdd](tdd/) | Red-Green-Refactor 루프를 통한 테스트 주도 개발 |
| [prototype](prototype/) | 디자인 커밋 전 구체화를 위한 일회용 프로토타입 |
| [laravel-admin-account](laravel-admin-account/) | Laravel 앱에 로그인 가능한 관리자·역할 계정을 만들고 실제 로그인 확인 후 되돌리기 (자작) |
| [dsh-subagent](dsh-subagent/) | DeepSeek Harness(dsh)를 저비용 서브에이전트로 돌려 메인 에이전트 토큰 절약 — 명세 작성, 백그라운드 실행, 결과 직접 확인 (자작) |

</details>

<details>
<summary><strong>🎨 디자인 / UI</strong></summary>

| 스킬 | 설명 |
|------|------|
| [design-taste-frontend](design-taste-frontend/) | 회사·제품 웹사이트 제작 — 문구·사진·모먼트·효과 키트와 실제 브라우저 검사기·마무리 게이트 (tasteskill 2.5.1) |
| [frontend-design](frontend-design/) | 새 UI 구축/재구성 시 독특한 시각 디자인 가이드 |
| [image-to-code](image-to-code/) | 이미지 → 코드 변환 |
| [codebase-design](codebase-design/) | 코드베이스의 설계 선택지를 비교하고 구체화 |
| [web-design-guidelines](web-design-guidelines/) | 최신 Web Interface Guidelines로 UI 코드의 접근성·UX 규칙 준수 검토 |
| [form-ux](form-ux/) | 폼 화면(form·input·검증·에러 표시·모바일 가상 키보드) 사용성 기준 안내 (자작) |
| [ux-review-gate](ux-review-gate/) | 프론트엔드 작업에서 UX·접근성 기준을 설계·구현에 반영하고 코드 리뷰 전에 완성본을 UX 관점으로 검수하는 절차 (자작) |

</details>

<details>
<summary><strong>📝 문서 / 글쓰기</strong></summary>

| 스킬 | 설명 |
|------|------|
| [edit-article](edit-article/) | 글 편집 — 명확성, 간결성, 섹션 구조 개선 |
| [report-notice-writing](report-notice-writing/) | 보고·공지·다른 팀 공유 문서를 쉬운 말로 — 참조 대신 풀어 쓰기, 요청은 평서문, 용어 풀기, 전후 예시 (자작) |
| [to-spec](to-spec/) | 대화 컨텍스트를 구현 명세로 정리 |
| [to-tickets](to-tickets/) | 계획/명세를 작업 가능한 티켓으로 분해 등록 |
| [request-refactor-plan](request-refactor-plan/) | 리팩터링 계획 수립 및 GitHub 이슈 등록 |
| [improve-codebase-architecture](improve-codebase-architecture/) | 코드베이스 아키텍처 개선 기회 탐색 |
| [writing-for-agents](writing-for-agents/) | 에이전트가 따르기 쉬운 스킬과 지침 작성 |
| [update-skills](update-skills/) | 월간 점검 시 외부 출처 스킬 최신화와 한국어 번역을 수행하고 최근 결과만 기록 (자작) |
| [html-work-report](html-work-report/) | 작업 시작 시 보고서 작성 여부와 변경 유형별 증거를 정하고, 완료 기준·증거·위험도·검수 전용 AI 결과를 담은 HTML 완료 보고서 작성 (자작) |
| [supertonic-tts](supertonic-tts/) | Supertonic으로 한국어 WAV 합성, 음성용 대본 준비와 설치·로컬 API 사용 안내 (자작) |

</details>

<details>
<summary><strong>🤔 기획 / 의사결정</strong></summary>

| 스킬 | 설명 |
|------|------|
| [grill-me](grill-me/) | 계획/디자인을 집요하게 인터뷰하여 의사결정 트리 해결 |
| [grill-with-docs](grill-with-docs/) | 도메인 모델 기반 계획 검증 및 문서 업데이트 |
| [grilling](grilling/) | 질문을 통해 계획의 미결정 사항을 구체화 |
| [domain-modeling](domain-modeling/) | 도메인 언어와 설계 결정을 문서화 |
| [handoff](handoff/) | 대화를 핸드오프 문서로 압축하여 다른 에이전트에 인계 |
| [zoom-out](zoom-out/) | 한 단계 물러나 넓은 맥락/상위 관점 제공 |
| [triage](triage/) | 상태 머신 기반 이슈 분류 |
| [setup-matt-pocock-skills](setup-matt-pocock-skills/) | 이슈 트래커와 문서 경로 등 스킬 사용 환경 설정 |

</details>

<details>
<summary><strong>🔍 검색 / 컨텍스트</strong></summary>

| 스킬 | 설명 |
|------|------|
| [ctx-agent-history-search](ctx-agent-history-search/) | ctx로 로컬 코딩 에이전트 기록 검색 |
| [obsidian-vault](obsidian-vault/) | Obsidian 볼트 노트 검색/생성/관리 |
| [paper-search](paper-search/) | 학술 논문 찾기 — 범위·용도와 선정 기준을 먼저 정하고, 주제어 검색·반박 논문·원문 확인을 거쳐 기준과 확인 범위를 밝힌 목록으로 정리 (자작) |

</details>

<details>
<summary><strong>🌐 브라우저 / 웹</strong></summary>

| 스킬 | 설명 |
|------|------|
| [agent-browser](agent-browser/) | AI 에이전트용 브라우저 자동화 CLI |
| [browser-repro-video](browser-repro-video/) | 전후 비교·작동 시연 영상을 캡션·강조·커서가 보이는 mp4로 녹화(자막·내레이션 지원)하고 정지 화면 검수, 보고서 프레젠테이션 영상 제작 (자작) |

</details>

<details>
<summary><strong>📖 번역 / 전자책 / 문서 변환</strong></summary>

| 스킬 | 설명 |
|------|------|
| [translate-long-text](translate-long-text/) | 병렬 하위 에이전트로 긴 글(PDF/DOCX/EPUB/TXT/MD) 번역 |
| [epub-build](epub-build/) | Pandoc·Calibre 기반 EPUB 생성·검증·보정 — 목차(NCX), 제목 위계, 한국어 강조·따옴표, 리디북스·국내 뷰어 호환 (자작) |
| [md-to-docx](md-to-docx/) | 한국어 md를 pandoc으로 docx 변환 — 뒤집힌 여는 따옴표 바로잡기, 목록 불릿·간격 정리, 기준 서식 파일, 그림·따옴표 점검 (자작) |

</details>

<details>
<summary><strong>⚡ 기타</strong></summary>

| 스킬 | 설명 |
|------|------|
| [caveman](caveman/) | 초압축 커뮤니케이션 모드 (토큰 75% 절감) |

</details>

최신 mattpocock 스킬에서 호출 이름이 변경되었습니다: `design-an-interface` → `codebase-design`, `diagnose` → `diagnosing-bugs`, `review` → `code-review`, `to-issues` → `to-tickets`, `to-prd` → `to-spec`, `write-a-skill` → `writing-for-agents`.

## 📋 출처

각 스킬의 원본 저장소와 저자입니다.

| 출처 | 스킬 |
|------|------|
| [mattpocock/skills](https://github.com/mattpocock/skills) (21개, 원본 `c31e169`) | caveman, code-review, codebase-design, diagnosing-bugs, domain-modeling, edit-article, grill-me, grill-with-docs, grilling, handoff, improve-codebase-architecture, obsidian-vault, prototype, request-refactor-plan, setup-matt-pocock-skills, tdd, to-spec, to-tickets, triage, writing-for-agents, zoom-out. 원본에서 사라진 기존 5개(caveman, edit-article, obsidian-vault, request-refactor-plan, zoom-out)는 이전 번역을 유지 |
| [leonxlnx/taste-skill](https://github.com/leonxlnx/taste-skill) (원본 `952435f`) | design-taste-frontend |
| [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills) (원본 `beb16b0`) | image-to-code (taste-skill에서 이동, 본문 변경 없음) |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) (원본 `f5457ea`) | agent-browser |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (원본 `5a37a63`) | web-design-guidelines |
| [anthropics/skills](https://github.com/anthropics/skills) (원본 `c82f95b`) | frontend-design |
| [ctxrs/ctx](https://github.com/ctxrs/ctx) (원본 `af8d8239`) | ctx-agent-history-search (사용 목적에 맞춘 재구성) |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) (2개, 원본 `22cfc24`) | open-code-review, open-code-review-delegate |
| [deusyu/translate-book](https://github.com/deusyu/translate-book) (원본 `65d2cc6`) | translate-long-text (TXT 처리 등 로컬 확장 유지) |

`image-to-code`의 원본은 `taste-skill`에서 `Leonxlnx/imagegen-skills`로 이동했습니다. `design-taste-frontend`는 원본 2.5.0부터 회사·제품 웹사이트 중심으로 다시 만들어져 v2의 앱 화면(대시보드·관리 화면) 경로와 방향 추첨 스크립트가 빠졌습니다.

## 🔗 관련 링크

- GitHub: https://github.com/mytory/mytory-skills
- pi coding agent: Agent용 스킬 시스템
