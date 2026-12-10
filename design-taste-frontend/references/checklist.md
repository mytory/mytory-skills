# tasteskill 2.5 검사 체크리스트

각 항목에 해당하는 검사 ID를 적는다. `consistency.mjs` id는 대괄호, `check.mjs` 발견은 중괄호, `perf.mjs` 행은 그대로 표기한다. 마지막 항목은 육안으로 확인한다.

- **첫 화면:** 무엇을 파는지, 누구에게 또는 어디서 파는지를 확실한 사실 하나와 함께 말합니다 [copy-headline, copy-fact]. 히어로가 모든 너비에서 첫 화면을 혼자 채우고 주요 버튼이 그 안에 있습니다 [hero-screen, hero-fill, fold-action, fold-cut] {hero-fold}.
- **화면당 섹션 하나:** 모든 섹션이 1화면 또는 2화면이고, h2가 먼저이며 위쪽에 정렬되고, 이웃 섹션의 제목이나 사진이 자기 타일에 들어오지 않으며, 휑한 곳이 없고, 반쯤 빈 섹션이 없습니다 [section-height, one-section, one-heading, section-air, one-screen, section-gaps, empty-area] {screen-short, screen-height, sparse, neighbour, neighbour-ground}.
- **같은 가장자리:** 모든 블록이 `.wrap` 선이나 그리드 열에 맞고, 한쪽으로 삐져나간 것이 없으며, 가로 스크롤이 없습니다 [container-edges, row-lines, split-pair, off-grid, right-edge, col-edge, spill, off-viewport, stagger, top-stagger] {edge-left, edge-right, spill, bleed-one-side, one-sided, lines}.
- **모든 시각 요소가 그려집니다:** 1440, 1024, 768, 390에서 그렇고, 거부된 효과는 정지 대체 이미지를 보여 줍니다 [visual-empty, empty-visual, gl-fallback, shader-lint, no-visual, photo-weight].
- **캡션이 없습니다:** 사진을 설명하거나 변명하거나 이름 붙이는 캡션이 없고, 크레딧은 푸터 한 줄에 있습니다 [visual-caption, caption, credit-wall, photo-credit]. 자리 표시자, 샘플 안내, 출력된 `.example` 주소가 없습니다 [placeholder, sample-label].
- **업종에 맞는 것들:** tech가 아니면 효과 바탕, 프린트, 장면이 없고 뽑은 사진 중심·글자 중심 모먼트만 있습니다(WebGL은 브리프가 요구한 제품 렌더에만) [effect-kind, effects-fit, photo-print]. 제품은 크게, 통째로, 많아야 세 섹션에서, 매번 새 사진으로 [product-shown, same-object, photo-repeat]. 브리프가 말한 각 자산은 자기 슬롯에 있고, 실제 사진을 쓰며 같은 사진을 두 번 쓰지 않으며 [photo-set, photo-repeat, photo-upscale], 실제 아이콘은 자기 색으로, other에는 단색 바탕 [grounds].
- **모션:** 모든 버튼, 링크, 링크 카드, 링크 사진이 포인터에 눈에 띄게 반응하고 기울어지는 것은 없습니다 [motion-layer, hover, hover-move, tilt]. 히어로는 로드할 때 한 번 등장합니다 [hero-enter]. 뽑은 모먼트는 한두 개입니다 [moment-none]. 카드 루프는 2.5-4초에 한 바퀴 돕니다 [loop-cycle]. 스크롤했다고 움직이는 것은 자기 섹션 안의 뽑은 모먼트와 큰 장면(tech)뿐입니다 [scroll-linked, scroll-reveal, pinned]. 5초를 넘게 움직이는 것에는 일시정지 버튼이 있습니다 [loop-pause]. 동작 줄이기 설정에서는 모두 멈추고 숨겨진 것이 없습니다 [reduced-motion, hidden-content]. 라이브 컨텍스트는 네 개까지입니다 [webgl].
- **연락처:** 도로명·구·동까지만 [street-number, postcode, coordinates, company-number, phone-number]. Get directions는 도로명이 있을 때만, "See the area"는 구·동이 있을 때만 쓰고, 도시만 있으면 지도 링크가 없습니다 [map-link].
- **키보드와 head:** 모든 컨트롤에 이름이 있고, 사진에 alt가 있고, 눈에 보이는 레이블이 있고, 제목은 한 단계씩 내려가고, 0보다 큰 tabindex가 없습니다. Tab은 건너뛰기 링크에 가장 먼저 닿고, 메뉴 버튼이 자기 상태를 말하며 lang, title, description, 공유 태그가 있습니다 [a11y-name, img-alt, field-label, heading-order, tabindex, skip-link, focus-ring, focus-visible, focus-hidden, menu-toggle, lang, page-meta, share-meta].
- **하나의 시스템:** 버튼 한 쌍, 카드 스타일 하나, 반경 스케일 하나, 링크 모양 하나 [button-styles, button-shape, card-family, card-layout, link-styles]. 상자 중첩은 두 겹까지 [nesting]. 제목 스케일 하나와 불러온 서체 [heading-scale, font-load]. 글자 대비 [text-contrast, contrast].
- **문구와 링크:** 제목은 사물의 이름을 말하고, 버튼은 동사와 목적어이며, 히어로 행동은 많아야 둘 [copy-headings, copy-buttons, copy-actions, action-count]. 같은 행동은 한 화면에 많아야 두 번 [action-repeat]. 제목의 회색 뒷부분은 별개의 문장 [run-on]. 사실 하나에 표현 하나 [fact-agree]. 가정한 사실은 표시하고 그것으로 영업 중이라는 줄을 쓰지 않습니다 [assumed, open-now]. 모든 링크가 연결되고 양식 오류는 자기 필드 아래에 있습니다 [links, forms, form-send, form-fields]. 슬롭 단어·상투 문구가 없습니다(copy-lint: copy-residue, copy-slop-word, copy-stock-phrase 등).
- **빠름:** `perf.mjs`에 FAIL 행이 없습니다.
- **820, 768, 390, 320:** 섹션이 자기 화면 수를 지키고 [section-height], 겹침·깔림이 없으며 [collide], 본문 밖 컨트롤 높이가 44px 이상입니다 [tap-size]. 320에서 가로 넘침이 없고 [off-viewport], 첫 화면이 온전히 끝나거나 분명한 블리드로 끝납니다 [fold-card].
- **눈으로 보기:** figma.com과 x.ai 옆에 놓아도 전문 기업 사이트로 읽히며, 기울거나 어긋나거나 잘리거나 겹친 것이 없습니다.
