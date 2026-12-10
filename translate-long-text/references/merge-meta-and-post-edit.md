# 메타 병합 스키마와 빌드 후 부분 수정

6단계(`merge_meta.py`), 7단계(`status`), 11단계(빌드 후 부분 수정)의 세부 스키마와 절차를 담습니다.

## 1. 하위 에이전트 메타 스키마 (`output_chunk<NNNN>.meta.json`)

하위 에이전트는 관찰 내용을 아래 스키마로 작성합니다(확실하지 않으면 빈 배열, `chunk_id` 필드는 포함하지 않음 — 파일명에서 파생됨). 관찰이 없어도 빈 메타 파일을 항상 작성해야 해시 추적이 작동합니다.

```json
{
  "schema_version": 1,
  "new_entities": [
    {"source": "Taig", "target_proposal": "타이그", "category": "person",
     "evidence": "<청크에서 가져온 ≤200자 인용문>"}
  ],
  "alias_hypotheses": [
    {"variant": "Taig", "may_be_alias_of_source": "Tai",
     "evidence": "<≤200자 인용문>"}
  ],
  "attribute_hypotheses": [
    {"entity_source": "Tai", "attribute": "gender", "value": "male",
     "confidence": "high", "evidence": "<≤200자 인용문>"}
  ],
  "used_term_sources": ["Tai", "Manhattan"],
  "conflicts": [
    {"entity_source": "Tai", "field": "target", "injected": "타이",
     "observed_better": "타이_원", "evidence": "<≤200자 인용문>"}
  ]
}
```

## 2. `merge_meta.py prepare-merge` / `apply-merge`

`prepare-merge` stdout JSON은 `auto_apply`, `decisions_needed`, `consumed_chunk_ids`, `malformed_meta_chunk_ids` 4개 배열을 반환합니다.

- `consumed_chunk_ids`가 비어 있으면 건너뜁니다.
- `auto_apply`와 `decisions_needed`가 모두 비어 있어도 `consumed_chunk_ids`가 있으면 `apply-merge`를 실행해 해시를 기록해야 같은 메타가 반복 스캔되지 않습니다.
- `decisions_needed`의 `kind`별 선택지:
  - `alias`: `yes_alias` / `no_separate_entity` / `skip`
  - `conflict`: `keep_current` / `accept_proposed` / `record_in_notes`
  - `new_entity_existing_alias`: `use_variant_N` / `keep_as_alias` / `skip`
  - `existing_entity_conflict`: `keep_current` / `use_variant_N` / `record_in_notes`
  - `alias_or_new_entity`: `use_alias_N` / `use_standalone_N` / `skip`
  - `conflicting_new_entity_proposals`: `use_variant_N` / `skip` (원래 `variants` 배열 유지 필요)

각 결정에 `choice`를 붙인 JSON(`{"auto_apply": [...], "decisions": [...], "consumed_chunk_ids": [...]}`)을 `<temp_dir>/merge_decisions.json`에 쓰고 실행합니다:

```bash
python3 "{baseDir}/scripts/merge_meta.py" apply-merge "<temp_dir>" < "<temp_dir>/merge_decisions.json"
```

- `apply-merge`는 트랜잭션이므로 결정 형식 오류 시 전체 롤백됩니다. 오류를 고쳐 재실행하면 됩니다.
- 엔터티 생성 → 별칭 연결 순서 및 별칭 체인 고정점은 내부에서 자동 처리하므로 입력 순서는 무관합니다.

## 3. 상태 스냅샷 심각도 규칙 (`merge_meta.py status`)

메타는 비차단이며 다음만 보고합니다:
- `unmerged_meta_files > 0` (6단계 후): 눈에 띄게 표시
- `malformed_meta_files > 0`: 해당 `chunk_id`와 수동 수정 후 재실행 안내
- `meta_files_found < translated_chunks`: 메타 누락 `chunk_id` 표시

## 4. 빌드 후 부분 수정

빌드 뒤 일부 구절을 고칠 때는 `output.md`가 아니라 해당 `output_chunk<NNNN>.md`를 고쳐야 재빌드 시 덮어써지지 않습니다.

1. **청크 찾기**: 파일 검색 도구로 `<temp_dir>/output_chunk*.md`에서 검색합니다(`grep`을 써야 하면 `<temp_dir>/search.txt`에 검색어를 적고 `grep -F -f` 사용).
2. **직접 수정 경로**:
   - 먼저 `python3 "{baseDir}/scripts/run_state.py" plan "<temp_dir>"`로 해당 청크가 `translate` 대기열에 있는지 확인합니다.
   - `glossary_term_hash_changed` / `glossary_term_selection_changed`면 `print-terms-for-chunk` 출력 용어 테이블과 맞춥니다.
   - `manifest_source_hash_changed`면 2단계를 `--detect-page-numbers` 없이 재실행해 `manifest.json` 해시를 갱신합니다.
   - `source_hash_changed_since_record` 등은 직접 수정 대신 다시 번역합니다.
   - 수정이 끝나면 `<temp_dir>/record_ids.txt`에 청크 ID를 적고 `run_state.py record "<temp_dir>" < "<temp_dir>/record_ids.txt"`로 기록합니다.
3. **다시 번역 경로**:
   - `output_chunk<NNNN>.md`를 빈 파일로 덮어쓴 뒤 4단계 `run_state.py plan` ~ 6단계를 실행합니다.
   - 용어집 변경으로 사용자가 언급하지 않은 다른 청크가 계획에 포함되면 사용자에게 먼저 확인받고 요청된 청크만 번역합니다.
4. **재빌드**: 9단계 빌드 명령을 다시 실행합니다.
