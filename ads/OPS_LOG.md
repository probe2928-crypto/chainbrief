## 2027-01-02 새벽 점검
- Actions 7개 저장소 실패 0건(chainbrief 취소 2건은 동시 실행). 예약 작업 FAILED 0건.
- 라이브 사이트 점검은 네트워크·권한 차단으로 미확인. chainbrief 빌드 마지막 성공 02:06 KST.

## 2027-01-01 새벽 점검
- 체인브리프 빌드 및 배포: 13:45Z 이후 4.5시간 공백 → 수동 실행 1회, 성공
- 회원 서버 깨우기(Supabase) 계속 실패: 서버 주소 DNS 조회 실패 → 세준 확인 필요(Supabase 대시보드 Restore)
- 다른 저장소 Actions 이상 없음 · 예약 작업 실패 0건 · 사이트 라이브 점검은 도구 거부로 확인 불가

## 2026-12-31 새벽 점검
- Actions: 6개 저장소(+chainbrief) 지난 24시간 실패 0 (빌드 및 배포 12/30 18:16Z 스케줄 실행 성공 · 마지막 push 성공 13:45Z)
- 회원 서버 깨우기(Supabase) 12/21·24·28 실패 이후 새 실행 없음 — 계속 세준 Restore 필요
- 라이브 점검: 세션 네트워크 차단·WebFetch 권한 미응답으로 못 함(미확인) · 속보는 깃 커밋 기준 최신 12/30 22:45 KST(4.6시간, 12시간 이내) · lifejunjun·yeobaek 저장소 권한 없음
- 예약 작업: FAILED 0 · CoinW KOL 승인 대기 1

## 2026-12-30 새벽 점검
- Actions: 7개 저장소 지난 24시간 실패 0 (빌드 및 배포 마지막 성공 12/29 17:15Z, 스케줄 간격은 GitHub cron 지연)
- 회원 서버 깨우기(Supabase) 12/21·24·28 연속 실패 — 응답 없음, 세준 Restore 필요
- 라이브 점검: 이번 세션 네트워크 차단으로 못 함(미확인) · lifejunjun·yeobaek 저장소는 권한 없음
- 예약 작업: FAILED 0(확인 범위) · CoinW KOL 승인 대기 1

## 2026-12-29 새벽 점검
- Actions: 빌드 및 배포 정상(마지막 성공 12/28 23:45Z, 00:43Z 실행 중). 실패 2건 — 회원 서버 깨우기(Supabase keep-alive, 12/7부터 반복 실패), 스토어 앱 LUFT iOS 잡 취소(12/27 22:36Z, 재시도도 취소)
- 라이브 점검: 이번 세션 네트워크가 사이트 접속을 막아 못 함(미확인)
- 예약 작업: FAILED 0 · CoinW KOL 승인 대기 1
- 고친 것: 없음(Supabase 복구는 세준 몫, iOS 빌드는 runner 취소로 보여 재실행 보류)

## 2026-12-29 새벽 점검
- Actions: 7개 저장소 지난 24시간 실패 2건 — Supabase keep-alive(12/10부터 연속 실패, 세준 조치: Supabase 대시보드에서 프로젝트 상태 확인·Restore), 스토어 앱 iOS luft·qurator 15분 만에 cancelled(스텝 0개, 러너 미배정 추정 → 재실행 1회)
- 체인브리프 '빌드 및 배포' 마지막 성공 12-28 18:02 UTC(점검 시점 약 20분 전)
- 라이브 사이트·속보 시각: 세션 네트워크 403, WebFetch 무응답으로 미확인
- 예약 작업: FAILED 0 · CoinW KOL 섭외 승인 대기 1
- lifejunjun·yeobaek 저장소는 이 세션 권한 밖

## 2026-12-28 새벽 점검
- Actions: 저장소 7곳 지난 24시간 failure 0 (pages 배포 cancelled는 후속 실행으로 대체됨)
- 라이브 사이트 14곳은 세션 네트워크 제한(403)으로 열람 못 함 → 미확인
- 체인브리프 '빌드 및 배포' 마지막 성공 12-27 16:29 UTC, 실패 기록 없음
- 예약 작업: FAILED 0, CoinW KOL 섭외는 승인 대기로 멈춤
- lifejunjun·yeobaek 저장소는 이 세션에 권한 없음

## 2026-12-27 새벽 점검
- 밤새봄: 7개 저장소 Actions 지난 24시간 실패 0 · 빌드 및 배포 마지막 성공 12/26 15:31Z(약 2.8시간 전, 스케줄 간격이 4~6시간으로 벌어지는 어제와 같은 패턴 — 푸시가 오면 바로 빌드됨)
- Supabase keep-alive 계속 실패(마지막 12/24 07:26Z, 12/10부터 연속) — 세준 조치 필요(Supabase 대시보드 프로젝트 상태 확인)
- 예약 작업 FAILED 0 · 승인 대기 1(CoinW 텔레그램 KOL 섭외, 컴퓨터 권한 응답 대기)
- 라이브 사이트·속보 시각 점검 못 함(호스트 차단 403 · WebFetch 권한 무응답), lifejunjun·yeobaek 저장소는 접근 범위 밖

## 2026-12-26 새벽 점검
- 밤새봄: 빌드 및 배포 마지막 성공 12/25 17:31Z(1시간 이내) · 앱스토어 관리 실패 2건은 05:37Z 재실행 성공으로 해결
- Supabase keep-alive 계속 실패(마지막 12/24 07:26Z, 12/10부터 연속) — 세준 조치 필요(Supabase 대시보드 Restore/프로젝트 상태 확인)
- 예약 작업 FAILED 0 · 속보 KO/EN/ZH 최신 12/25 22:44 KST(야간 휴지, 12시간 이내)
- 라이브 사이트 점검 못 함(호스트 차단), lifejunjun·yeobaek 저장소 접근 권한 없음

## 2026-12-25 새벽 점검
- 밤새봄: 체인브리프 '빌드 및 배포' 스케줄 실행이 12/24 12:10Z 이후 없음(마지막 성공 12:52Z, 점검 18:29Z) — 어제와 같은 증상, GitHub 스케줄 지연 의심
- Supabase keep-alive 11/30부터 연속 실패(서버 응답 없음) — Supabase 대시보드 Restore 필요(세준 몫)
- 다른 저장소 지난 24시간 실패 없음 · 예약 작업 FAILED 0
- 라이브 사이트 점검 못 함(네트워크 차단), lifejunjun·yeobaek 접근 불가

## 2026-12-24 새벽 점검
- 밤새봄: 체인브리프 '빌드 및 배포'가 13:49Z(22:49 KST) 이후 약 4시간 40분 멈춤(15분 스케줄 미실행) → 수동 실행(workflow_dispatch) 1회, 성공 확인
- 다른 저장소(perpline·luft·qurator·firstbrick·oriel·blockkey) 지난 24시간 실패 없음
- 라이브 사이트 점검 못 함(이 세션에서 github.io 접근 차단), lifejunjun·yeobaek 저장소는 이 작업에 접근 권한 없음
- 예약 작업은 첫 페이지만 확인, FAILED 없음

## 2026-12-23 새벽 점검
- Actions 실패 0건(최근 24h). 빌드 및 배포 스케줄 마지막 성공 12/22 13:44Z(4.6h 공백, GitHub cron 지연 추정) → 수동 실행 1회, 성공 확인
- 장애 1: 회원 서버 깨우기(Supabase keep-alive) 12/21 실패 지속 — 세준이 Supabase에서 members 프로젝트 Restore 필요
- 라이브 점검 불가(프록시가 도메인 403). 저장소 기준 속보 KO/EN/ZH 최신 22:44 KST, 12시간 이내
- 예약 작업 FAILED 0건 · device_absent 0건 · lifejunjun·yeobaek 저장소는 권한 없어 점검 불가

## 2026-12-22 새벽 점검
- Actions: 빌드 및 배포 정상(최근 성공 12/21 17:35Z), perpline·luft·qurator·oriel·firstbrick 정상
- 장애 1: 회원 서버 깨우기(Supabase keep-alive) 12/4부터 6회 연속 실패 — members 프로젝트 정지/삭제 의심, 세준이 Supabase에서 Restore 필요
- 라이브 점검 못 함(프록시가 도메인 차단). 속보 마지막 커밋 12/21 22:51 KST로 12시간 이내
- 예약 작업 FAILED 0건 · lifejunjun·yeobaek 저장소는 접근 권한 없어 점검 불가

## 2026-12-21 새벽 점검
- Actions 실패 0건. 빌드 및 배포 스케줄 마지막 성공 12/20 14:52Z(3.6h 공백, GitHub cron 누락 추정) → 수동 실행 1회
- 라이브 사이트 점검은 네트워크 차단으로 못 함, 저장소 기준 속보 KO/EN/ZH 모두 12시간 이내
- 예약 작업 실패 0건

## 2026-12-20 새벽 점검
- Actions 지난 24시간 실패 0건(chainbrief·perpline·luft·qurator·oriel·blockkey), 빌드 및 배포 마지막 성공 17:49Z(UTC)
- 예약 작업 전 페이지 확인: FAILED 0건
- 라이브 사이트는 이 세션 프록시가 막아(403) 못 열어봄 — 저장소 기준 마지막 속보 6.5시간 전(야간 회차 없음, 12시간 미만)
- lifejunjun·yeobaek·firstbrick 저장소는 이 세션에 권한이 없어 점검 못 함

## 2026-12-19 새벽 점검
- 빌드 및 배포가 4시간 넘게 멈춰 있어(마지막 성공 14:26Z) 수동 실행 → 성공
- 15분 cron은 실제로 4~6시간 간격으로만 돎(GitHub 지연) — 푸시 때만 확실히 빌드됨
- 사이트 라이브 점검은 접속 차단으로 못 함(미확인)
- 나머지 저장소 Actions 이상 없음, 예약 작업 FAILED 없음

## 2026-12-18 새벽 점검
- Actions 24시간 실패: Supabase keep-alive 1건(12/04부터 계속 실패) 외 없음, 예약 작업 FAILED 0
- Supabase 회원 서버 응답 없음 → 대시보드 Restore는 세준 몫
- '빌드 및 배포' 크론이 22:40 KST 이후 5시간 가까이 안 돌아 수동 실행 1회(결과는 다음 회차 확인)
- 라이브 사이트·속보 시각은 네트워크 차단으로 못 봄, lifejunjun·yeobaek·firstbrick 접근권 없음

## 2026-12-17 새벽 점검
- Actions 24시간 실패 0, 예약 작업 FAILED 0
- Supabase keep-alive 12/4~12/14 연속 실패, 이후 실행 없음 → Supabase 복원/비밀값 세준 확인 필요
- '빌드 및 배포' 스케줄 13:49Z 이후 4.5시간 공백, 18:17Z 재개·성공(GitHub cron 지연)
- 속보 최신 12/16 22:48 KST(12시간 이내). 라이브 사이트는 프록시 403·열람 권한 미응답으로 못 봄, lifejunjun·yeobaek·firstbrick 접근권 없음

## 2026-12-16 새벽 점검
- Actions 지난 24시간 실패 0 (qurator Pages 1건 cancelled → 후속 성공), 예약 작업 FAILED 0·device_absent 0
- Supabase keep-alive 스케줄 11/30부터 연속 실패(마지막 12/14) → Supabase 복원/비밀값은 세준 확인 필요
- '빌드 및 배포' 스케줄 실행이 8~16시간 간격(15분 주기 아님, 마지막 성공 12/15 15:44Z) — push 빌드는 정상
- 속보 최신 21:39 KST(12시간 이내). 라이브 사이트는 네트워크 차단(403)으로 못 봄, lifejunjun·yeobaek·firstbrick 권한 없음

## 2026-12-15 새벽 점검
- 체인브리프 '빌드 및 배포' 4.5시간 공백(스케줄 누락) → 수동 실행으로 재가동, 성공
- 회원 서버 keep-alive(Supabase) 실패, 재실행도 실패 → Restore 필요 의심, 세준 확인 필요
- 라이브 사이트는 네트워크 차단으로 못 봄, lifejunjun·yeobaek·firstbrick 접근권 없음, 예약 작업은 앞 15개만 확인(FAILED 0)

## 2026-12-14 새벽 점검
- 체인브리프 15분 스케줄 4.5시간 중단 → 수동 재가동(빌드 성공)
- 라이브 사이트 점검 불가(네트워크 차단), lifejunjun·yeobaek 저장소 접근 권한 없음

## 2026-12-13 새벽 점검
- 장애 1건: 체인브리프 빌드 및 배포가 12:37Z 이후 약 5시간 45분 멈춤(15분 스케줄 실행이 GitHub에서 누락됨, 워크플로 코드 오류 아님). 03:25 수동 실행(workflow_dispatch) 1회로 복구, 성공 확인.
- Actions 실패 0건(chainbrief·perpline·luft·qurator·oriel·blockkey). 예약 작업 FAILED 0건.
- 라이브 사이트 14곳은 이 세션 네트워크 허용 목록 때문에 직접 못 열어 못 봄(미확인). 저장소 커밋 시각으로만 간접 확인.
- lifejunjun·yeobaek 저장소는 이번 세션에 GitHub 권한이 없어 점검 못 함.

## 2026-12-12 새벽 점검
- [밤새봄] 빌드 및 배포 스케줄 2시간 공백(마지막 성공 16:23Z) → 수동 실행 1회 성공(고침 1)
- 장애: Supabase keep-alive 연속 실패(11/30~) — 세준이 Supabase 대시보드에서 Restore 필요(일시정지 의심)
- 라이브 사이트·속보 시각은 프록시 403으로 미확인, 예약 작업 FAILED 0, lifejunjun·yeobaek 권한 밖

## 2026-12-11 새벽 점검
- 장애: Supabase keep-alive 5연속 실패(11/30~) — 세준 확인 필요(프로젝트 일시정지 의심)
- 장애: 빌드 및 배포 마지막 성공 22:44 KST, 스케줄 cron 지연 → 수동 재실행 1회(밤새봄)
- 라이브 사이트(체인브리프 속보 시각 포함)는 네트워크 차단으로 미확인
- 예약 작업 FAILED 0, lifejunjun·yeobaek 저장소 접근 불가

## 2026-12-10 새벽 점검
- [밤새봄] Actions: 장애 1 — 빌드 및 배포 스케줄 4.7시간 공백(마지막 성공 13:44Z) → 수동 실행 성공, 15분 스케줄 재개 확인(고침 1). 나머지 저장소 실패 0.
- 라이브 사이트·속보 시각: HTTP 확인 불가(프록시 403). 속보 최신 커밋 22:44 KST로 12시간 이내.
- 예약 작업: FAILED 0 (활성 약 48개).
- 접근 권한 없어 못 본 저장소: lifejunjun, yeobaek, firstbrick

## 2026-12-09 새벽 점검
- Actions: 장애 1 — 빌드 및 배포 마지막 성공 13:44Z 후 4.5시간 공백(스케줄 미작동) → 수동 실행으로 복구(build·deploy·telegram 성공). 나머지 저장소 실패 0.
- 라이브 사이트·속보 시각: 확인 불가(이 환경에서 외부 fetch 차단).
- 예약 작업: FAILED 0.
- 접근 권한 없어 못 본 저장소: lifejunjun, yeobaek, firstbrick

## 2026-12-08 새벽 점검
- [밤새봄] 체인브리프 '빌드 및 배포' 15분 스케줄 4.5시간 공백(마지막 성공 13:44Z) → 수동 실행 성공(고침 1, GitHub 스케줄 누락 재발)
- 회원 서버 깨우기(Supabase) 12/7 실패 지속 — 세준 Restore 필요 · 스토어 앱 iOS qurator 빌드 실패(재실행 1회 요청, 결과 미확인)
- 예약 작업 FAILED 0건 · 라이브 사이트는 WebFetch 권한 거부·프록시 403으로 점검 못 함 · firstbrick API 403, lifejunjun·yeobaek 권한 밖

## 2026-12-07 새벽 점검
- 밤새봄: Actions 24시간 실패 0건(chainbrief 빌드 및 배포 18:08Z 성공). 예약 작업 FAILED 0건.
- 라이브 사이트 접속은 프록시 403으로 점검 못 함(레포 속보 시각만 확인: KO 20:45·EN/ZH 21:33 KST, 12시간 이내).
- 이 세션은 lifejunjun·yeobaek 권한 없음, firstbrick API 403.

## 2026-12-06 새벽 점검
- [밤새봄] 체인브리프 '빌드 및 배포' 15분 스케줄이 5.7시간 멈춰 수동 실행 → 성공(재발: GitHub 스케줄 지연)
- Actions 실패 0 · Supabase keep-alive 12/4 실패 지속(세준 Restore 필요)
- 라이브 사이트·속보 시각은 프록시 403으로 확인 못 함 · firstbrick·lifejunjun·yeobaek 권한 밖

## 2026-12-05 새벽 점검
- 빌드 및 배포 4.5시간 공백 → 수동 실행 성공(고침 1)
- Supabase keep-alive 12/4 실패(회원 서버 응답 없음 의심, 세준 확인 필요)
- 라이브 사이트는 권한 문제로 확인 못 함 · 예약 작업 FAILED 0건(확인 범위)

## 2026-12-04 새벽 점검
- [밤새봄] 체인브리프 '빌드 및 배포'가 4시간 30분 멈춰 있어(마지막 성공 12/03 22:46 KST, GitHub 15분 스케줄이 거의 안 돎) 수동 실행 1회 → 성공, 상장 소식 갱신됨. 텔레그램 자동 게시 부작용 없음
- Actions 실패 0 (chainbrief·perpline·luft·qurator·oriel·blockkey). firstbrick은 프록시가 막아 확인 못 함, lifejunjun·yeobaek은 이 작업에 저장소 권한이 없어 확인 못 함
- 라이브 사이트·속보 시각 확인 불가(프록시 403·WebFetch 권한). 예약 작업은 최근 5쪽 훅 실패 0, 나머지 오래된 쪽은 미확인

