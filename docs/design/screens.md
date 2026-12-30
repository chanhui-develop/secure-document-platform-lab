# 화면별 개발 위치 · 상세 조회만 구현

|쪽|ID|화면|백엔드 위치|DB 참조|
|---|---|---|---|---|
|7|SD-C01|로그인 및 기기 확인|web/accounts/|app_user, device, audit_log|
|8|SD-C02|내 문서 업무 현황|web/documents/|document, doc_version, scan, export_request|
|9|SD-C03|문서함|web/documents/|document, doc_version, export_request, scan|
|10|SD-C04|문서 등록과 수정|web/documents/|document, doc_version, scan, audit_log|
|11|SD-C05|상세 및 버전 관리|web/documents/|document, doc_version, audit_log|
|12|SD-C06|OCR 검사와 마스킹|web/documents/|doc_version, scan, finding|
|13|SD-C07|반출 신청|web/documents/|export_request, scan, app_user, audit_log|
|14|SD-C08|반출 승인 및 반려|web/documents/|export_request, approval, audit_log|
|15|SD-C09|계정과 권한 관리|web/accounts/|app_user, role_grant|
|16|SD-C10|다운로드 제한 검토|web/controls/|security_event|
|17|SD-S01|보안 관제 현황|web/monitoring/|v_event|
|18|SD-S02|연동 상태 현황|web/monitoring/|v_health|
|19|SD-S03|이상행위 목록|web/monitoring/|v_event|
|20|SD-S04|경보 상세와 AI 분석|web/monitoring/|v_event|
|21|SD-S05|자동 대응 이력|web/monitoring/|v_response, v_event|
|22|SD-S06|감사 로그 조회|web/monitoring/|v_audit|
|23|SD-S07|OCR 검사 통계|web/monitoring/|v_scan|
|25|SD-C05-P01|버전 복구 요청|web/documents/|document, doc_version, approval, audit_log|
|26|SD-C06-P01|마스킹 미리보기|web/documents/|doc_version, scan, finding, audit_log|
|27|SD-C08-P01|반출 반려|web/documents/|export_request, approval, audit_log|
|28|SD-C09-P01|권한 변경 요청|web/accounts/|app_user, role_grant, approval, audit_log|
|29|SD-C10-P01|다운로드 제한 해제|web/controls/|security_event, response_log, audit_log|
|30|SD-S03-P01|경보 요약|web/monitoring/|v_event|
