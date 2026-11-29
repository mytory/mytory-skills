---
name: md-to-docx
description: 한국어 Markdown(md) 문서를 pandoc으로 Word(docx)로 변환합니다. 한글에서 여는 따옴표가 ’로 뒤집히는 문제, 목록 불릿·간격, 그림 경로를 처리하고 결과를 점검합니다. "md를 docx로", "워드 파일로 만들어 줘", "docx로 변환", "문서를 워드로 뽑아 줘" 요청이나 pandoc으로 docx를 만들 때 사용합니다.
metadata: {"openclaw":{"requires":{"bins":["pandoc","python3"]}}}
---

# md → docx 변환 (pandoc)

한국어 Markdown을 pandoc으로 Word 문서로 만든다. 아래에서 `$SKILL`은 이 스킬 폴더다. 원본 md는 바꾸지 않고 임시 사본으로 작업한다.

## 1. 덮어쓰기 확인

출력할 docx가 이미 있으면 다시 만들기 전에 두 가지를 확인한다. 사용자는 만들어 준 docx를 Word에서 직접 고치기도 하고, 다시 만들면 그 수정이 사라진다.

- 이번 요청이 그 docx를 다시 만들라는 것이 아니면, docx에서 직접 고친 내용이 있는지 사용자에게 묻는다. 있으면 그 내용을 md에 옮긴 뒤 만든다.
- `lsof "<출력>.docx"`로 Word 등에 열려 있는지 본다. 열려 있으면 닫아 달라고 한다.

완료 기준: 덮어써도 된다는 것이 확인됐다(출력 파일이 없으면 바로 다음 단계).

## 2. 변환

```sh
TMP=$(mktemp -d)
python3 -I "$SKILL/scripts/ko_quotes.py" "<원본>.md" "$TMP/quoted.md"
pandoc "$TMP/quoted.md" -f markdown-smart \
  --resource-path="<원본 md가 있는 폴더>" \
  --reference-doc="$SKILL/assets/reference.docx" \
  -o "$TMP/raw.docx"
python3 -I "$SKILL/scripts/fix_lists.py" "$TMP/raw.docx" "<출력>.docx"
```

- `ko_quotes.py`: 곧은 따옴표 쌍을 ‘…’·“…”로 바꾼다. pandoc의 smart 확장은 한글 앞뒤에서 여는 따옴표를 ’로 뒤집으므로, pandoc에서는 smart를 끈다(`-f markdown-smart`). 코드와 링크 주소 안은 건드리지 않는다.
- `--resource-path`: 사본이 임시 폴더에 있으므로 원본 폴더를 넘겨야 상대 경로 그림이 들어간다.
- `-f markdown`은 그림을 캡션 있는 그림으로 만든다(대체 텍스트가 캡션이 된다).
- `--reference-doc`: 사용자가 쓰는 reference.docx를 지정하면 그것을 쓴다.
- `fix_lists.py`: 목록 불릿(1단계 둥근 점, 2단계 줄표)과 들여쓰기를 다듬고, 목록 묶음 앞뒤에 간격을 준다. 본문 스타일의 첫 줄 들여쓰기가 목록 항목에 붙지 않게 한다.

완료 기준: 출력 docx가 생겼다.

## 3. 점검

```sh
python3 -I "$SKILL/scripts/check_docx.py" "<출력>.docx" "<원본>.md"
```

종료 코드 0이면 통과다. 문제가 나오면 원인을 고치고 2단계부터 다시 한다.

- 그림 수가 다름: 그림 경로와 `--resource-path`를 확인한다. 같은 그림 파일을 두 번 쓰면 docx에는 한 장으로 들어간다.
- 여는 자리의 ’·”: 따옴표 짝이 줄을 넘었거나 짝이 맞지 않는 곳이다. md를 고친다.
- 곧은 따옴표가 남음: 코드 블록 안이면 정상이다.

완료 기준: 점검 결과가 통과이고, 사용자에게 출력 경로와 점검 결과(그림 수, 따옴표 짝)를 알렸다.

## 참고: assets/reference.docx

한국어 Word 템플릿을 바탕으로 본문 서식을 다듬은 기준 서식 파일이다. 작성자·템플릿 이름 같은 메타데이터는 지워 두었다. pandoc은 `--reference-doc`을 생략하면 사용자 데이터 폴더(`~/.pandoc/reference.docx` 등)의 파일을 쓰므로, 결과를 일정하게 하려면 이 파일을 명시해 넘긴다.
