# IT 입찰공고 모니터 (scheduled routine)

- 나라장터(g2b.go.kr)·data.go.kr API는 이 클라우드 환경에서 직접 접근 불가(프록시 차단 / 서비스키 없음).
- 대신 Firecrawl로 bidpro.co.kr 용역 공고목록(나라장터 공고 미러)을 1~3페이지 스크랩.
- 필터: 소프트웨어사/정보통신 업종 또는 공고명에 시스템·정보화·SW·플랫폼·전산·구축·유지관리(IT) 등.
- `seen_ids.txt`에 알림 보낸 공고번호 저장 → 다음 실행 시 신규만 알림.
- 개선: data.go.kr 조달청 입찰공고 API 서비스키를 환경변수(G2B_SERVICE_KEY)로 넣고 네트워크 허용 시 직접 조회 가능.
