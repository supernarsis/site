# IT 입찰공고 감시 (스케줄 작업)
- 매 실행 시 bizalimi.com IT·소프트웨어 분야 "최근 올라온 순" 목록을 확인하고, `state.json`의 `last_seen_max_id`보다 큰 공고 중 신규구축/운영·유지보수 IT 용역을 알림.
- g2b.go.kr / data.go.kr 직접 접속은 이 실행 환경 네트워크 정책상 차단되어 집계 사이트를 사용.
