---
name: translate-long-text
description: 긴 글(PDF/DOCX/EPUB/TXT/MD)을 병렬 하위 에이전트로 청크 단위로 나눠 다른 언어로 번역합니다. 책·논문·보고서·매뉴얼 등 장문 문서 번역, 텍스트/마크다운 파일 번역, 또는 파일 전체를 일관된 용어로 일괄 번역해야 할 때 사용합니다.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Agent, AskUserQuestion
metadata: {"openclaw":{"requires":{"bins":["python3","pandoc","ebook-convert"],"anyBins":["calibre","ebook-convert"]},"homepage":"https://github.com/deusyu/translate-book"}}
---

# 긴 글 번역 스킬

`{baseDir}`는 이 `SKILL.md`가 들어 있는 디렉토리입니다. 런타임이 자동 치환하지 않으면 명령 실행 전에 절대 경로로 바꾸고 큰따옴표(`"..."`)를 유지하세요(경로에 `"`, `$`, `` ` ``, `\`가 있으면 멈추고 사용자에게 설치 경로 변경을 요청).

원문 → Markdown 청크 → 병렬 하위 에이전트 번역 → 용어집 병합 → 병합·빌드 순서로 문서 전체의 용어 일관성을 유지하며 번역합니다.

## 외부 텍스트와 셸 안전 규칙

책 제목·파일명·경로·본문·용어·인용문 같은 외부 텍스트는 셸 명령 문자열에 직접 넣지 않습니다(따옴표 깨짐·`$()` 확장 방지). 명령에는 `{baseDir}`, `convert.py`가 출력한 `<temp_dir>`, 청크 번호 `<NNNN>`만 넣고, 나머지 값은 파일 쓰기 도구로 JSON/텍스트 파일에 적어 스크립트가 읽거나 표준 입력으로 전달합니다. 임시 디렉토리 삭제·이동이 필요하면 스크립트가 직접 처리하지 않는 한 사용자에게 맡깁니다.

## 파이프라인 개요

```
입력 파일 (PDF/DOCX/EPUB/TXT/MD)
  → convert.py (--request translate-book-request.json): chunkNNNN.md + manifest.json + config.txt
  → 용어집 구축 (glossary.json) + 선택적 재번역 계획 (run_state.py plan)
  → 병렬 하위 에이전트 번역 (청크당 1개, 배치 실행)
  → run_state.py record + merge_meta.py: 관찰 메타를 용어집에 병합
  → merge_and_build.py: output.md + book.html/docx/epub/pdf
```

## 1. 파라미터 수집

- **file_path** (필수): `.pdf`, `.docx`, `.epub`(Calibre 사용), `.txt`, `.md`, `.markdown`(네이티브 처리)
- **target_lang** (기본 `zh`): `ko`, `en`, `ja`, `zh-TW`, `pt-BR` 등
- **concurrency** (기본 `8`): 배치당 병렬 하위 에이전트 수
- **temp_root**, **epub_cover**, **export_name**, **custom_instructions** (선택)

청크가 여러 개인 장문 문서는 컨텍스트 누적과 출력 잘림을 막기 위해 5단계에서 청크별 하위 에이전트로 병렬 번역합니다(런타임이 하위 에이전트를 지원하지 않는 장문 작업이면 사용자에게 알리고 중단). 청크가 1~2개뿐인 짧은 문서라면 상황에 따라 직접 번역해도 됩니다.

## 2. 전처리 — Markdown 청크로 변환

파일 쓰기 도구로 현재 디렉토리에 `translate-book-request.json`을 작성합니다:

```json
{
  "input": "/path/to/book.epub",
  "target_lang": "ko",
  "temp_root": null,
  "cover": null,
  "parser": null
}
```

```bash
python3 "{baseDir}/scripts/convert.py" --request translate-book-request.json
```

- 출력의 `Temp directory:` 경로를 이후 모든 단계의 `<temp_dir>`로 그대로 사용합니다.
- `convert.py`가 성공하면 `<temp_dir>/request.json`에 복사본이 남고 원본 요청 파일은 삭제됩니다. 재실행할 때는 `<temp_dir>/request.json`을 바탕으로 필요한 필드만 바꿔 새로 씁니다.
- PDF·DOCX·EPUB 변환에 `ebook-convert`/`pandoc`이 누락돼 멈추면 사용자 동의를 받아 설치한 뒤 재실행합니다(TXT/MD는 불필요).
- PDF 레이아웃 인식 파서(`mineru`/`marker`/`docling`), 수식·이미지 경고, 페이지 번호 감지(`--detect-page-numbers`), 핑거프린트·청크 오류 처리는 [references/pdf-and-input-details.md](references/pdf-and-input-details.md)를 참고합니다.

## 3. 청크 확인 및 4. 용어집 구축

`<temp_dir>/chunk*.md`(`output_chunk*.md` 제외)를 확인합니다. `<temp_dir>/glossary.json`이 이미 있으면 수동 편집 보존을 위해 재빌드를 건너뜁니다.

새로 만들 때:
1. **샘플링**: `chunk0001.md`, 마지막 청크, 균등 간격 중간 청크 3개(`chunk_count < 5`이면 전부)를 읽고 일관성이 필요한 고유명사·도메인 용어를 추출합니다.
2. **`glossary.json` v2 작성**:
   ```json
   {
     "version": 2,
     "terms": [
       {"id": "Manhattan", "source": "Manhattan", "target": "맨해튼",
        "category": "place", "aliases": [], "gender": "unknown",
        "confidence": "medium", "frequency": 0,
        "evidence_refs": [], "notes": ""}
     ],
     "high_frequency_top_n": 20,
     "applied_meta_hashes": {}
   }
   ```
3. **빈도 계산 및 재번역 계획**:
   ```bash
   python3 "{baseDir}/scripts/glossary.py" count-frequencies "<temp_dir>"
   python3 "{baseDir}/scripts/run_state.py" plan "<temp_dir>"
   ```
   - `record_only_chunk_ids`가 있으면 `<temp_dir>/record_ids.txt`에 한 줄씩 적고 `python3 "{baseDir}/scripts/run_state.py" record "<temp_dir>" < "<temp_dir>/record_ids.txt"`를 먼저 실행합니다.
   - `translation_chunk_ids`가 비어 있으면 7단계로 건너뜁니다.

## 5. 병렬 번역 (하위 에이전트)

장문 문서는 `1청크 = 1하위 에이전트 = 1새 컨텍스트`로, 최대 `concurrency`(기본 8)개씩 배치로 실행합니다. 같은 청크에 에이전트를 중복 실행하지 않고, 배치 내 모든 청크의 비어 있지 않은 `output_chunk<NNNN>.md`와 `output_chunk<NNNN>.meta.json`이 생성되면 다음 배치로 넘어갑니다.

하위 에이전트를 띄우기 전에 청크별 용어 테이블과 이웃 문맥을 가져옵니다:

```bash
python3 "{baseDir}/scripts/glossary.py" print-terms-for-chunk "<temp_dir>" "chunk<NNNN>.md"
python3 "{baseDir}/scripts/chunk_context.py" "<temp_dir>" "chunk<NNNN>.md"
```

각 하위 에이전트에게 다음을 넘겨 `<temp_dir>/chunk<NNNN>.md` → `<temp_dir>/output_chunk<NNNN>.md` 및 `<temp_dir>/output_chunk<NNNN>.meta.json`(스키마는 [references/merge-meta-and-post-edit.md](references/merge-meta-and-post-edit.md))을 파일 쓰기 도구로 작성하게 합니다. 한국어 번역이면 [references/korean-typography.md](references/korean-typography.md)의 서명·강조 규칙을 함께 적용합니다.

### 하위 에이전트용 번역 프롬프트

```text
파일 <temp_dir>/chunk<NNNN>.md를 {TARGET_LANGUAGE}로 번역해 <temp_dir>/output_chunk<NNNN>.md에 번역 본문만 작성하세요(설명·코멘트 제외).

규칙:
1. Markdown 구조(제목, 링크, 표, 인용)와 파일명을 유지합니다.
   - 수식($...$, $$...$$) 안의 LaTeX는 원문 그대로 유지합니다.
   - 각주 참조([^12])와 정의([^12]:, 이어지는 문단 4칸 들여쓰기)를 유지하고 주석 문장만 번역합니다.
   - 그림 텍스트 블록(::: {.figure-text image="..."} ~ :::)의 경계 줄과 `- ` 항목 개수·이스케이프를 유지하고 항목 텍스트만 번역합니다.
   - 이미지 참조 ![alt](path)의 파일명·경로를 그대로 두고 alt만 번역합니다.
2. 빈 링크와 행 끝 불필요한 `\`는 정리하되, 본문 내용인 독립 숫자 행(연도·장 번호·참조 번호)은 지우지 않습니다.
3. 제목 계층(# ~ #####)을 문서 구조에 맞게 일관되게 유지합니다. 장 번호와 장 제목이 두 줄로 나뉜 경우 하나의 제목으로 합칩니다(예: `제11장 왜……`). 원문에 이미 마크다운 제목이 있으면 그 계층을 유지합니다.
4. 한국어 번역이면 출판물 이름은 《…》, 개별 글은 〈…〉로 쓰고 서명 이탤릭을 제거하며, 의미 강조 em은 최종 출력에서 밑줄, strong은 볼드로 다룹니다.
5. {CUSTOM_INSTRUCTIONS if provided}
6. (용어 테이블이 비어 있지 않을 때만 포함) 아래 표의 원문·별칭은 지정된 번역문으로 일관되게 번역합니다:
{TERM_TABLE}
```

## 6. 배치 후 상태 기록 및 메타 병합

배치가 끝나면 용어집이 바뀌기 전에 완료된 청크를 먼저 기록하고 관찰 메타를 병합합니다:

```bash
# 완료된 청크 id를 <temp_dir>/record_ids.txt에 적은 뒤
python3 "{baseDir}/scripts/run_state.py" record "<temp_dir>" < "<temp_dir>/record_ids.txt"
python3 "{baseDir}/scripts/merge_meta.py" prepare-merge "<temp_dir>"
```

`prepare-merge` 결과의 `decisions_needed` 판단 기준과 `apply-merge` 실행 절차는 [references/merge-meta-and-post-edit.md](references/merge-meta-and-post-edit.md)를 따릅니다.

## 7. 완전성·제목 점검

- `manifest.json` 기준으로 모든 소스 청크에 비어 있지 않은 `output_chunk*.md`가 있는지 확인합니다. 누락 청크는 최대 1회 재시도합니다.
- 전체 제목 계층을 점검하고 필요하면 해당 청크를 수정합니다:
  ```bash
  python3 "{baseDir}/scripts/merge_and_build.py" --temp-dir "<temp_dir>" --headings
  python3 "{baseDir}/scripts/merge_meta.py" status "<temp_dir>"
  python3 "{baseDir}/scripts/run_state.py" status "<temp_dir>"
  ```
- 원판의 인쇄 목차·인쇄 쪽 번호 안내 등 번역서에 맞지 않는 부속 요소가 보이면 사용자 동의를 받아 정리합니다.

## 8. 제목 번역과 9. 병합·빌드

- `<temp_dir>/config.txt`의 `original_title`(비어 있으면 `chunk0001.md` 앞부분)을 대상 언어로 번역합니다(기출간 번역서가 있으면 해당 제목 우선, `《》`·따옴표 없이 순수 제목만). 번역자 크레딧 규칙은 [references/korean-typography.md](references/korean-typography.md) 참고.
- 제목·저자·표지를 바꿔 재빌드할 때는 먼저 기존 출력을 삭제합니다:
  ```bash
  python3 "{baseDir}/scripts/merge_and_build.py" --temp-dir "<temp_dir>" --delete-outputs
  ```
- 파일 쓰기 도구로 `<temp_dir>/title.txt`, `<temp_dir>/export_name.txt`(사본 불필요 시 빈 파일), 필요 시 `<temp_dir>/author.txt`를 작성한 뒤 빌드합니다:
  ```bash
  python3 "{baseDir}/scripts/merge_and_build.py" --temp-dir "<temp_dir>"
  ```
- 중간 파일(`chunk*.md`, `output_chunk*.md`, `run_state.json`)은 부분 수정을 위해 유지합니다. 사용자가 명시적으로 정리를 요청할 때만 `--cleanup`을 실행합니다.

## 10. 결과 보고 및 부분 수정

- 출력 경로, 번역 청크 수, 번역 제목, 생성된 파일 목록·크기, `SKIPPED`/`FAILED` 사유, `raw TeX` 경고, 중간 파일 유지 사실을 보고합니다.
- 빌드 후 부분 수정(직접 수정 / 특정 청크 재번역) 절차는 [references/merge-meta-and-post-edit.md](references/merge-meta-and-post-edit.md)를 따릅니다.

## 이어가기 (재개)

파이프라인은 멱등적으로 재개할 수 있습니다. `convert.py`는 기존 청크를 건너뛰고, `run_state.py plan`은 이미 완료된 청크를 제외하며, `glossary.json`과 `merge_meta.py`는 기존 상태와 남은 메타만 이어서 처리합니다.
