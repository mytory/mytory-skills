---
name: epub-build
description: Pandoc·Calibre로 EPUB을 생성·검증·보정할 때 사용합니다. 목차(nav/NCX) 누락·중복, CSS 제약, 제목 크기 위계, 왼쪽 정렬, 한국어 따옴표 변형·강조(em→밑줄, strong→볼드)·출판물 이름(《》·〈〉), 스캔 PDF 서식 복원, Calibre DOCX 볼드 유실, 리디북스(RIDI Books)·국내 뷰어 호환성 점검에 적용합니다.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
metadata: {"openclaw":{"requires":{"bins":["python3"]}}}
---

# EPUB 제작·검증

Pandoc·Calibre로 한국어 EPUB을 만들고 검증·보정하는 규칙을 정리한다.
기존 도구와 사용자의 서식 선택을 존중한다. 포함된 리디북스 검증기 규칙(`check_ridi.py`)은 **2018년에 보관 처리된 CP 업로드용 공개 저장소(`ridi/ePub-Validator`)** 기준이지만 일반 EPUB 호환성 점검에도 유용하다. 다만 현재 앱이나 개인 파일 가져오기의 필수 조건으로 단정하지 않고, 로컬 검사 통과와 실제 뷰어 표시를 구분한다.

## 가장 중요한 사실

- **EPUB3 목차(nav)와 EPUB2 호환 목차(NCX)를 구분한다.** 도구·버전별로 `nav`만 생성되어 리디에서 목차가 비어 보일 수 있다. 오래된 리디 검증기는 NCX를 요구한다(EPUB-302). 필요하면 `scripts/fix_epub_for_ridi.py`로 추가하며, 이미 있는 NCX는 보존한다.
- **Calibre 폰트 리스케일링이 제목 위계를 흐트러뜨린다.** 필요하면 `--disable-font-rescaling`을 넣는다. `rem`도 사용자 글꼴 설정의 영향을 받으므로 무조건 금지하지 않고 사용자 지정 단위를 우선한다([references/heading-css.md](references/heading-css.md)).
- **리디 앱에서 헤딩 마진이 표시되지 않으면 패딩을 시도한다.** 예: `margin: 0; padding-top: 2.5rem; padding-bottom: 1rem`.
- **공개 검증기의 우회 함정(CSS-301)**: `CSS-301`은 선택자가 정확히 `html`/`body`일 때만 검사한다. Calibre는 `body` 규칙을 `.calibreN` 클래스로 바꿔 내보내 검증을 통과하므로, 템플릿 단계에서 `body`의 `max-width`·`background-color`를 빼는 편이 안전하다(`check_ridi.py`는 이를 `CSS-301-L` 경고로 알린다).
- **NCX 경로의 `./` 접두 오류(EPUB-301)**: 경로는 NCX 파일 위치 기준으로 계산하며, 파일과 fragment 대상이 실제로 존재하는지 확인한다.

## 워크플로우

### 1. EPUB 생성

**Calibre 예시** (문서 제목 단계와 정렬 요청에 맞게 옵션 조정):

```bash
ebook-convert book_doc.html book.epub \
  --epub-version 3 \
  --disable-font-rescaling \
  --level1-toc '//h:h2' --level2-toc '//h:h3' --level3-toc '//h:h4' \
  --change-justification left \
  --cover cover.jpg
```

**Pandoc 예시** (한국어 곡선 따옴표 보호를 위해 `-smart` 권장):

```bash
pandoc book.md --from=markdown-smart --to=epub3 --toc \
  --toc-depth=3 --metadata=lang:ko --css=epub.css --output=book.epub
```

### 2. 호환성 보정 (NCX·CSS)

```bash
python3 scripts/fix_epub_for_ridi.py book.epub
```

NCX 생성·OPF 연결, `./` 정리, `html`/`body` 크기·배경 속성 제거를 수행한다. 제자리 수정이므로 사본에서 먼저 실행한다(`scripts/` 경로는 이 스킬 폴더 기준).

### 3. 검증

```bash
python3 scripts/check_ridi.py book.epub          # 공개 규칙 일부의 보조 검사
```

EPUB 표준 규격까지 확인하려면 `epubcheck`(`brew install epubcheck` 또는 W3C 릴리스 JAR)를 함께 돌린다. 구조 검사 뒤 실제 리디 앱에서 목차 이동·제목 여백·글꼴 크기 변경·인용 표시를 확인하고, 앱을 확인하지 못했다면 그 한계를 알린다.

## 한국어 강조·서명 표기와 헤딩 CSS

한국어 본문은 의미 강조에 이탤릭을 쓰지 않는다(번역 원칙은 `translate-long-text` 스킬 참고).

- `em`(`*...*`) → **밑줄**, `strong`(`**...**`) → **볼드**.
- 출판물 이름(책·잡지·신문) → `《…》`, 개별 글·조문 → `〈…〉` (`『…』`는 쓰지 않고, 서명을 나타내던 원문 이탤릭은 서명 부호로 바꾸며 제거).
- CSS 기본값: `em, i { font-style: normal; text-decoration: underline; }`, `blockquote { font-style: normal; }`.
- 헤딩 CSS: 공통 패딩만 주고 크기를 생략하면 `h1`과 `h2`가 같아 보일 수 있으므로 단계별 크기를 명시한다(`h1 2em`, `h2 1.6em`, `h3 1.3em`, `h4 1.15em`, `h5 1em`, `h6 0.9em`, `word-break: keep-all`, `page-break-after: avoid`). 전문은 [references/heading-css.md](references/heading-css.md).

## 표지 이미지

공개 검증기 기준은 최소 560×800, 권장 1120×1600이다(기본 비교 모드는 픽셀 면적, 세부 기준은 [references/ridi-rules.md](references/ridi-rules.md)). Calibre `--cover`는 입력 이미지를 축소할 수 있으므로 출력 파일 안의 실제 크기를 확인한다.

## 분기별 참고 문서

작업에 해당 분기가 있을 때만 읽는다.

- **Pandoc 따옴표·목차 중복, Calibre 밑줄·DOCX 볼드 유실, 표지 빈 장, 기존 번역서 재검수**: [references/korean-epub-and-docx-pitfalls.md](references/korean-epub-and-docx-pitfalls.md)
- **스캔 PDF에서 볼드·소제목·블록인용 복원**: [references/scan-format-recovery.md](references/scan-format-recovery.md)
- **헤딩 CSS 전문과 리스케일링 실측표**: [references/heading-css.md](references/heading-css.md)
- **리디 검증기 오류 코드와 세부 기준값**: [references/ridi-rules.md](references/ridi-rules.md)

## 스크립트

- `scripts/check_ridi.py` — 공개 리디 규칙 보조 검사
- `scripts/fix_epub_for_ridi.py` — NCX 생성·OPF 연결·`./` 정리 등 보정
- `scripts/fix_docx_bold.py` — Calibre DOCX 변환 후 볼드·`em` 밑줄 복원
- `scripts/detect_print_format.py` — 스캔 PDF 서식(볼드·소제목·인용) 검출 출발점

## 주의

- 이 스킬은 EPUB·DOCX 제작과 보정을 다룬다. 긴 글 번역 파이프라인은 `translate-long-text` 스킬을 함께 사용한다.
- 검증기 규칙 출처·도구 버전·검증 범위를 기록하고 새 근거가 있을 때 기준을 갱신한다.
