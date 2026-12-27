# 명예의 전당 리셋권 — Google Play Billing SKU 설계 (v115)

상태: 설계만. Play Console 등록·실결제 연결 없음. 게임 안 버튼은 관리자 상점의 테스트 지급.

| 항목 | 값 |
|---|---|
| productId | `hof_reset_ticket_3` |
| 유형 | 인앱 상품(소모성) |
| 가격 | KRW 1,900 |
| 이름 | 명예의 전당 리셋권 3장 |
| 설명 | 명예의 전당에 찬 칸을 다른 졸업생으로 바꿀 때 1장씩 써요. |
| 지급 | 리셋권 +3 (`CLUB.hof115.tickets`) |

## 결제 흐름 (TWA · Digital Goods API)
1. `getDigitalGoodsService('https://play.google.com/billing')`
2. `getDetails(['hof_reset_ticket_3'])` — 가격은 이 값으로 표시 (하드코딩 금지)
3. `PaymentRequest` 로 결제 → `purchaseToken`
4. 지급한 토큰을 저장에 기록(중복 지급 방지) → 리셋권 +3 → `consume(purchaseToken)`
5. 앱 시작 때 `listPurchases()` 로 미처리 구매 복구

## 출시 전에 정해야 할 것
- 72시간 안에 acknowledge/consume 하지 않으면 자동 환불됩니다. 서버 확인이 없으므로 서버리스 함수 또는 네이티브 브리지 중 결정 필요.
- 리셋권은 기기 저장에만 남습니다. 저장을 지우면 사라집니다.
- Bubblewrap 1.25.0+ / billing 1.2.0+, `playBilling.enabled = true`.
- 지금 상점은 관리자 모드 전용이라, 일반 판매에는 별도 구매 화면이 필요합니다.
