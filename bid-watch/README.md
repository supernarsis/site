# IT 입찰공고 감시 (scheduled task state)

- 소스: sankun.com 업종·지역별 목록 (나라장터 원문 집계). g2b.go.kr / apis.data.go.kr 는 이 실행 환경 네트워크 정책상 직접 접근 차단됨.
  - 소프트웨어사업자(컴퓨터관련서비스사업)/서울특별시, /경기도, 지역 페이지 등
- `seen.tsv`: 이미 알린 공고 목록. 다음 실행 시 sankun_id 기준으로 신규만 알림.
- 상세 링크: https://www.sankun.com/bid-info/<sankun_id>
