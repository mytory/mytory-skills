# 스킬 최신화 최근 수행

- 마지막 처리일: 2026-12-06
- 결과: 성공. 외부 출처 9곳을 확인했고 5곳에서 스킬 경로가 바뀌어 반영했습니다.
  - `mattpocock/skills` (`4ae2317` → `c31e169`): 8개 스킬(`code-review`, `domain-modeling`, `improve-codebase-architecture`, `prototype`, `setup-matt-pocock-skills`, `to-tickets`, `grilling`, `handoff`)의 변경 문장을 번역 반영했습니다.
  - `vercel-labs/agent-browser` (`edc992b` → `f5457ea`): 특수 스킬 목록에 `modern-web-guidance` 추가, `protected-vercel-deployments` → `vercel` 변경을 반영했습니다.
  - `vercel-labs/agent-skills` (`1a2c79d` → `5a37a63`): `web-design-guidelines`를 v1.1.0으로 갱신하고 번들 지침 `references/command.md`를 한국어 번역본으로 추가했습니다.
  - `alibaba/open-code-review` (`04deca6` → `22cfc24`): `open-code-review`, `open-code-review-delegate`에 `--from` 기본 `HEAD`, `--analysis` 동작·영향 분석, GitHub PR 스냅샷 리뷰 모드(`scripts/review_pr.py` 추가), `OCR_HOME` 제약, 검증·보고 절차 변경을 반영했습니다.
  - `deusyu/translate-book` (`cf3862d` → `65d2cc6`): `translate-long-text`의 `SKILL.md`, 기존 스크립트·템플릿 11개 수정과 신규 `calibre_runner.py`, `figure_text.py` 추가를 반영하고 한국어 번역을 갱신했습니다.
  - `leonxlnx/taste-skill`, `Leonxlnx/imagegen-skills`, `anthropics/skills`, `ctxrs/ctx` 4곳은 스킬 경로에 변경이 없었습니다. `README.md` 출처 커밋을 갱신했습니다.
- 로컬 조정: `translate-long-text`의 네이티브 `.txt` 입력 처리, `translate-long-text` 식별자 표기, 한국어 서명·강조 표기 및 번역자 표기 안내를 보존했습니다. 원본의 `tests/`와 `assets/poster/style.md`는 가져오지 않았습니다.
- 검증: 스킬 42개 `SKILL.md` frontmatter 파싱 및 `name`·폴더명 일치, `agents/openai.yaml` 16개 파싱, 변경 Python 스크립트 12개(`review_pr.py` + `translate-long-text/scripts/*.py`) `py_compile`, 변경 문서 상대 링크, `git diff --check`를 확인했습니다. `translate-long-text`는 원본 테스트 스위트 603개 중 600 통과, 2 건너뜀, 1 실패(로컬 `pandoc 2.19.2`의 Pandoc 3 `Figure` AST 미지원으로 수정 없는 원본 `65d2cc6`에서도 동일 실패 확인)였고, TXT 변환 스모크 테스트 4건은 모두 통과했습니다.
- 공개 파일 점검: 변경 파일 33개에서 인증 정보·개인 홈 경로·사설 IP 후보를 검색해 해당 없음을 확인했습니다. 파일 내용과 별개로 Git 작성자 메타데이터는 기존 설정을 그대로 썼고 수정하지 않았습니다.

## 확인한 원본 기준

| 원본 | 커밋 |
| --- | --- |
| mattpocock/skills | `c31e1691f9d22911b0819d8bf8e4624fdf190a9f` |
| leonxlnx/taste-skill | `952435f63acece7d2fcb4b4d3c1786c1c43603e0` |
| Leonxlnx/imagegen-skills | `beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e` |
| vercel-labs/agent-browser | `f5457eab66a1f086deb6a0052bad0df7003a9b96` |
| vercel-labs/agent-skills | `5a37a6329fbad3666c3207392a6a7c0110e92efb` |
| anthropics/skills | `c82f95bc9d46711013adb11f692bcd915f559ce0` |
| ctxrs/ctx | `af8d823917e9227871e47b3ed15a04e253b78463` |
| alibaba/open-code-review | `22cfc246eec3436e19716c3f2af8a3d7a4bbbf38` |
| deusyu/translate-book | `65d2cc69c4ee799254d36504b5c657c151e88c41` |
