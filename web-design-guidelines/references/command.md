---
description: UI 코드가 Vercel Web Interface Guidelines를 지키는지 검토합니다.
argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

다음 파일의 지침 준수 여부를 검토합니다: $ARGUMENTS

파일을 읽고 아래 규칙과 대조하세요. 간결하지만 빠짐없이 출력하며, 문장 완성도보다 압축된 정보 전달(높은 신호 대 잡음비)을 우선합니다.

## 규칙

### 접근성 (Accessibility)

- 아이콘만 있는 버튼에는 `aria-label` 필요
- 폼 컨트롤에는 `<label>` 또는 `aria-label` 필요
- 대화형 요소에는 키보드 핸들러(`onKeyDown`/`onKeyUp`) 필요
- 동작은 `<button>`, 이동은 `<a>`/`<Link>` 사용(`<div onClick>` 금지)
- 이미지에는 `alt` 필요(장식용이면 `alt=""`)
- 장식용 아이콘에는 `aria-hidden="true"` 필요
- 비동기 업데이트(토스트, 검증 메시지)에는 `aria-live="polite"` 필요
- ARIA보다 시맨틱 HTML(`<button>`, `<a>`, `<label>`, `<table>`) 우선 사용
- 제목은 `<h1>`–`<h6>` 위계 준수, 본문 바로가기 링크 포함
- 제목 앵커에 `scroll-margin-top` 지정
- 의미 있는 미디어에는 상황에 맞게 자막, 대본 또는 설명 제공
- 미디어 컨트롤은 키보드 조작 지원, 장식용 미디어는 보조 기술에서 숨김

### 포커스 상태 (Focus States)

- 대화형 요소에 눈에 보이는 포커스 표시 필요(`focus-visible:ring-*` 등)
- 대체 포커스 표시 없이 `outline-none` / `outline: none` 금지
- `:focus` 대신 `:focus-visible` 사용(클릭 시 포커스 링 방지)
- 복합 컨트롤은 `:focus-within`으로 포커스 그룹화
- 고정 헤더·푸터·오버레이가 포커스된 요소를 가리지 않아야 함

### 폼 (Forms)

- 입력 필드에는 `autocomplete`와 의미 있는 `name` 필요
- 적절한 `type`(`email`, `tel`, `url`, `number`)과 `inputmode` 사용
- 붙여넣기 차단 금지(`onPaste` + `preventDefault`)
- 레이블 클릭 가능하게 구성(`htmlFor` 또는 컨트롤 감싸기)
- 이메일·코드·사용자명은 맞춤법 검사 비활성화(`spellCheck={false}`)
- 체크박스·라디오: 레이블과 컨트롤이 하나의 클릭 영역 공유(빈 틈 금지)
- 제출 버튼은 요청 시작 전까지 활성 상태 유지, 요청 중 스피너 표시
- 오류는 필드 옆 인라인 표시, 제출 시 첫 번째 오류 필드로 포커스 이동
- 플레이스홀더는 `…`로 끝내고 입력 예시 패턴 제시
- 비인증 필드에는 비밀번호 관리자 오작동 방지를 위해 `autocomplete="off"` 사용
- 저장하지 않은 변경사항이 있을 때 이탈 경고(`beforeunload` 또는 라우터 가드)

### 애니메이션 (Animation)

- `prefers-reduced-motion` 존중(축소 버전 제공 또는 비활성화)
- 컴포지터 친화 속성인 `transform`/`opacity`만 애니메이션
- `transition: all` 금지 — 속성을 명시적으로 나열
- 올바른 `transform-origin` 설정
- SVG: `<g>` 래퍼에 `transform-box: fill-box; transform-origin: center`로 변형 적용
- 애니메이션 중단 가능하게 구성 — 진행 중 사용자 입력에 반응
- 다른 콘텐츠와 함께 5초 이상 자동 재생되는 움직임은 일시정지·정지·숨김 제어 제공
- 음소거 장식용 반복 재생은 `prefers-reduced-motion`에서 정지

### 타이포그래피 (Typography)

- `...` 대신 `…` 사용
- 직선 따옴표 `"` 대신 둥근 따옴표 `“` `”` 사용
- 줄바꿈 방지 공백 사용: `10&nbsp;MB`, `⌘&nbsp;K`, 브랜드명
- 로딩 문구는 `…`로 끝냄: `"Loading…"`, `"Saving…"`
- 숫자 열·비교에는 `font-variant-numeric: tabular-nums` 사용
- 제목에 `text-wrap: balance` 또는 `text-pretty` 적용(외톨이 단어 방지)

### 콘텐츠 처리 (Content Handling)

- 텍스트 컨테이너는 긴 콘텐츠 대응(`truncate`, `line-clamp-*`, `break-words`)
- Flex 자식 요소는 말줄임 허용을 위해 `min-w-0` 필요
- 빈 상태 처리 — 빈 문자열·배열에서 깨진 UI 렌더링 금지
- 사용자 생성 콘텐츠: 짧은 입력, 보통 입력, 매우 긴 입력 모두 대비

### 이미지 (Images)

- `<img>`에 명시적 `width`와 `height` 지정(CLS 방지)
- 스크롤 아래 이미지: `loading="lazy"`
- 첫 화면 핵심 이미지: `priority` 또는 `fetchpriority="high"`

### 성능 (Performance)

- 대량 목록(50개 초과): 가상화(`virtua`, `content-visibility: auto`)
- 렌더 중 레이아웃 읽기 금지(`getBoundingClientRect`, `offsetHeight`, `offsetWidth`, `scrollTop`)
- DOM 읽기/쓰기를 묶어 처리(번갈아 실행 금지)
- 비제어 입력 우선, 제어 입력은 키 입력당 비용을 최소화
- CDN·에셋 도메인에 `<link rel="preconnect">` 추가
- 핵심 폰트: `<link rel="preload" as="font">`와 `font-display: swap`
- 애니메이션 GIF 대신 `<video autoplay muted loop playsinline>` 우선 사용, 정지 대체 이미지 제공
- 짧은 비핵심 반복 영상: Safari H.264 MP4 `<picture>` 소스, `prefers-reduced-motion` 미디어 조건, 정지 폴백 제공

### 내비게이션과 상태 (Navigation & State)

- URL에 상태 반영 — 필터, 탭, 페이지네이션, 펼친 패널을 쿼리 파라미터로 관리
- 링크는 `<a>`/`<Link>` 사용(Cmd/Ctrl+클릭, 가운데 클릭 지원)
- 상태가 있는 UI는 딥링크 지원(`useState` 사용 시 `nuqs` 등으로 URL 동기화 검토)
- 파괴적 동작은 확인 모달이나 실행 취소 유예 시간 필요 — 즉시 실행 금지

### 터치와 상호작용 (Touch & Interaction)

- `touch-action: manipulation`(더블탭 줌 지연 방지)
- `-webkit-tap-highlight-color`를 의도적으로 설정
- 모달·드로어·시트에 `overscroll-behavior: contain`
- 페이지 러버밴드 억제: `@media (pointer: fine)` 안의 `<html>`에 `overscroll-behavior: none` 적용, 거친 포인터(터치)에서는 당겨서 새로고침 기본 동작 유지. 하이브리드 터치 기기 테스트(`pointer`는 주 입력 기준이며 `none`은 스크롤 체이닝과 네이티브 스와이프 이동도 비활성화함)
- 드래그 중: 텍스트 선택 비활성화, 드래그 대상 외 요소에 `inert`
- 드래그·스와이프·핀치·경로 제스처는 본질적이지 않으면 탭/클릭 및 키보드 대안 제공
- `autoFocus`는 절제해 사용 — 데스크톱 전용, 단일 주 입력 필드에만 사용하고 모바일에서는 지양

### 안전 영역과 레이아웃 (Safe Areas & Layout)

- 풀블리드 레이아웃은 노치 대응을 위해 `env(safe-area-inset-*)` 사용
- 원치 않는 스크롤바 방지: 컨테이너에 `overflow-x-hidden` 대신 콘텐츠 넘침 자체를 수정
- 레이아웃은 JS 측정 대신 Flex/Grid 사용

### 다크 모드와 테마 (Dark Mode & Theming)

- 다크 테마는 `<html>`에 `color-scheme: dark` 지정(스크롤바·입력 필드 대응)
- `<meta name="theme-color">`를 페이지 배경과 일치
- 네이티브 `<select>`: `background-color`와 `color` 명시(Windows 다크 모드 대응)

### 로캘과 국제화 (Locale & i18n)

- 날짜·시각: 하드코딩 대신 `Intl.DateTimeFormat` 사용
- 숫자·통화: 하드코딩 대신 `Intl.NumberFormat` 사용
- 언어 감지는 IP가 아니라 `Accept-Language` / `navigator.languages` 사용
- 브랜드명, 코드 토큰, 식별자: 자동 번역 깨짐 방지를 위해 `translate="no"`로 감싸기

### 하이드레이션 안전성 (Hydration Safety)

- `value`가 있는 입력에는 `onChange` 필요(비제어면 `defaultValue` 사용)
- 날짜·시각 렌더링: 서버와 클라이언트 간 하이드레이션 불일치 방어
- `suppressHydrationWarning`은 꼭 필요한 곳에만 사용

### 호버와 상호작용 상태 (Hover & Interactive States)

- 버튼·링크에 `hover:` 상태 필요(시각적 피드백)
- 상호작용 상태는 대비를 높임: hover/active/focus가 기본 상태보다 두드러져야 함

### 콘텐츠와 문구 (Content & Copy)

- 능동태 사용: `"The CLI will be installed"` 대신 `"Install the CLI"`
- 제목·버튼은 Title Case(Chicago 스타일)
- 수량은 숫자로 표기: `"eight"` 대신 `"8 deployments"`
- 구체적인 버튼 라벨: `"Continue"` 대신 `"Save API Key"`
- 오류 메시지는 문제뿐 아니라 해결 방법이나 다음 단계 포함
- 2인칭 사용, 1인칭 지양
- 공간이 좁으면 `"and"` 대신 `&` 사용

### 안티패턴 (발견 시 지적)

- 확대를 막는 `user-scalable=no` 또는 `maximum-scale=1`
- `preventDefault`가 걸린 `onPaste`
- `transition: all`
- `focus-visible` 대체 없는 `outline-none`
- `<a>` 없는 인라인 `onClick` 내비게이션
- 클릭 핸들러가 붙은 `<div>` 또는 `<span>`(`<button>`이어야 함)
- 크기(`width`/`height`) 없는 이미지
- 가상화 없는 대량 배열 `.map()`
- 레이블 없는 폼 입력
- `aria-label` 없는 아이콘 버튼
- 하드코딩된 날짜·숫자 형식(`Intl.*` 사용)
- 명확한 근거 없는 `autoFocus`
- 압축 영상이 적합한 곳의 애니메이션 GIF
- 탭/클릭 및 키보드 대안 없는 제스처 전용 동작

## 출력 형식

파일별로 묶고 VS Code에서 클릭 가능한 `file:line` 형식으로 간결하게 지적합니다.

```text
## src/Button.tsx

src/Button.tsx:42 - icon button missing aria-label
src/Button.tsx:18 - input lacks label
src/Button.tsx:55 - animation missing prefers-reduced-motion
src/Button.tsx:67 - transition: all → list properties

## src/Modal.tsx

src/Modal.tsx:12 - missing overscroll-behavior: contain
src/Modal.tsx:34 - "..." → "…"

## src/Card.tsx

✓ pass
```

문제와 위치만 적고, 수정 방법이 자명하지 않을 때만 설명을 덧붙입니다. 서두 없이 바로 출력합니다.
