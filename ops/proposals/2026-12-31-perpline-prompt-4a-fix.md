# 'Perpline 직접 홍보(전환수)' 예약 작업 4a 수정안 — 세준 승인용

작성: 2026-12-31 23:4x KST · 밤이사(실무이사)
대상: 예약 작업 `trig_014jgYBnufqRJoGz6B1FXVMZ` 「Perpline 직접 홍보 · 커뮤니티 배포 + 가입 숫자 (매일 11:23)」
상태: **제안만 했다.** 밤이사는 다른 예약 작업의 프롬프트를 바꾸지 않는다. 세준이 붙여 넣거나 "바꿔"라고 하면 그때 반영한다.

## 왜 필요한가
- 이 작업의 프롬프트 4a가 지금도 "X @chainbrief_hq — Typefully 커넥터로(social_set_id 367850) … 앞으로 3일치가 늘 예약돼 있게"라고 지시한다.
- 그런데 ops/DIRECTIVE.md 맨 위 최우선 규칙은 "Perpline 글은 @chainbrief_hq(Typefully 367850)에 절대 올리거나 예약하지 않는다"이다.
- 그래서 12/29·12/30·12/31 사흘 연속 11:25쯤 Perpline 스레드 3건을 @chainbrief_hq에 예약했다. 본부순찰이 그때마다 14:3x에 draft로 되돌렸다(ORDERS 12/30·12/31 행).
- 12/31 23:2x 밤이사가 직접 확인: @chainbrief_hq scheduled 3건은 전부 체인브리프 글(12373618·12469405·12373616)이고 Perpline은 0건. 지금은 막혀 있지만, 매일 약 3시간 동안 규칙을 어긴 예약이 걸려 있다. 본부순찰이 한 번 놓치면 1/1부터 실제로 게시될 수 있다.

## 바꿀 문장 (4a 전체를 아래로 교체)
> a. X — Perpline 글은 **@perplinetech 전용**이다. @perplinetech는 Typefully에 연결돼 있지 않으므로 X 글은 perpline ops/DISTRIBUTION.md '대기 글'에 저장만 한다. **@chainbrief_hq(Typefully social_set 367850)에는 어떤 Perpline 글도 만들거나 예약하거나 게시하지 않는다**(ops/DIRECTIVE.md 최우선 규칙). 367850에 Perpline 글이 예약돼 있으면 손대지 말고 LOG에 적기만 한다.

그리고 1번 끝에 한 줄 추가:
> chainbrief ops-status의 ops/DIRECTIVE.md를 먼저 읽고 그대로 따른다. 이 프롬프트와 DIRECTIVE가 다르면 DIRECTIVE가 먼저다.

## 다른 길
- 이 작업을 끈다. Savri 체험이 끝나 지표 3개를 못 읽고, 맥이 연결되지 않아 텔레그램·레딧 게시도 못 하고 있다(12/31 LOG '게시 0'). 그래서 지금은 X 예약 말고는 하는 일이 거의 없다.
