# 6인 첫 병합 실습 · SD-S04 (화면정의서 20쪽)
바로 확인하려면 완성본만 사용한다. 병합 연습은 대표자가 00_공통시작 **안의 내용만** 빈 실습 저장소 루트에 넣어 main 기준으로 공유한다. 기존 저장소는 덮어쓰지 말고 별도 실습 브랜치에서 경로 충돌을 먼저 검토한다. 완성본·역할별 배포 폴더·ZIP은 커밋하지 않는다.
초기 상태는 접근을 거부하며 전체 테스트가 실패하도록 구성했다. 개인 테스트만 먼저 돌린다. 담당 번호는 예시로 이름을 지정하지 않았다.

## 각자 실행 (Windows PowerShell, Python 3.11~3.13)
저장소 루트에서 아래 명령을 실행한다. 가상환경 활성화가 막히면 python 대신 .\.venv\Scripts\python.exe를 쓴다.
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r web/requirements.txt
```

## 01 프론트엔드 · 가명, 위험도, 분석 대기를 화면에 표시
1. git switch main 후 git pull --ff-only origin main 실행
2. git switch -c feature/01-ui
3. 이 역할 폴더 안의 아래 파일만 저장소 루트 기준 같은 경로에 복사한다. 안내문은 복사하지 않는다.
```
web/templates/monitoring/detail.html web/static/detail.css
```
4. 다음 명령을 차례로 실행한다.
```
python web/manage.py test monitoring.tests.Lab.test_ui
git add -- web/templates/monitoring/detail.html web/static/detail.css
git diff --cached
git commit -m "SD-S04 ui"
git push -u origin feature/01-ui
```
5. GitHub에서 base main, compare feature/01-ui로 PR 생성 → 다른 팀원이 변경 파일 확인 → 병합. 별도 실습 브랜치 사용 시 main을 해당 브랜치로 바꾼다.

## 02 백엔드 A · 로그인·관제 그룹·고객 배정 검사
1. git switch main 후 git pull --ff-only origin main 실행
2. git switch -c feature/02-auth
3. 이 역할 폴더 안의 아래 파일만 저장소 루트 기준 같은 경로에 복사한다. 안내문은 복사하지 않는다.
```
web/accounts/permissions.py
```
4. 다음 명령을 차례로 실행한다.
```
python web/manage.py test monitoring.tests.Lab.test_auth
git add -- web/accounts/permissions.py
git diff --cached
git commit -m "SD-S04 auth"
git push -u origin feature/02-auth
```
5. GitHub에서 base main, compare feature/02-auth로 PR 생성 → 다른 팀원이 변경 파일 확인 → 병합. 별도 실습 브랜치 사용 시 main을 해당 브랜치로 바꾼다.

## 03 백엔드 B · v_event에서 사건 번호와 고객을 함께 조회
1. git switch main 후 git pull --ff-only origin main 실행
2. git switch -c feature/03-query
3. 이 역할 폴더 안의 아래 파일만 저장소 루트 기준 같은 경로에 복사한다. 안내문은 복사하지 않는다.
```
web/monitoring/queries.py
```
4. 다음 명령을 차례로 실행한다.
```
python web/manage.py test monitoring.tests.Lab.test_query
git add -- web/monitoring/queries.py
git diff --cached
git commit -m "SD-S04 query"
git push -u origin feature/03-query
```
5. GitHub에서 base main, compare feature/03-query로 PR 생성 → 다른 팀원이 변경 파일 확인 → 병합. 별도 실습 브랜치 사용 시 main을 해당 브랜치로 바꾼다.

## 04 보안 관제 · 모의 경보와 가명 분석 요약 작성
1. git switch main 후 git pull --ff-only origin main 실행
2. git switch -c feature/04-signal
3. 이 역할 폴더 안의 아래 파일만 저장소 루트 기준 같은 경로에 복사한다. 안내문은 복사하지 않는다.
```
security/wazuh/event.json security/ai-agent/summary.json
```
4. 다음 명령을 차례로 실행한다.
```
python web/manage.py test monitoring.tests.Lab.test_signal
git add -- security/wazuh/event.json security/ai-agent/summary.json
git diff --cached
git commit -m "SD-S04 signal"
git push -u origin feature/04-signal
```
5. GitHub에서 base main, compare feature/04-signal로 PR 생성 → 다른 팀원이 변경 파일 확인 → 병합. 별도 실습 브랜치 사용 시 main을 해당 브랜치로 바꾼다.

## 05 자동화·OCR · 10분간 임시 제한된 모의 결과 작성. OCR은 다음 실습
1. git switch main 후 git pull --ff-only origin main 실행
2. git switch -c feature/05-response
3. 이 역할 폴더 안의 아래 파일만 저장소 루트 기준 같은 경로에 복사한다. 안내문은 복사하지 않는다.
```
security/shuffle/result.json
```
4. 다음 명령을 차례로 실행한다.
```
python web/manage.py test monitoring.tests.Lab.test_response
git add -- security/shuffle/result.json
git diff --cached
git commit -m "SD-S04 response"
git push -u origin feature/05-response
```
5. GitHub에서 base main, compare feature/05-response로 PR 생성 → 다른 팀원이 변경 파일 확인 → 병합. 별도 실습 브랜치 사용 시 main을 해당 브랜치로 바꾼다.

## 06 인프라 · 로컬 PostgreSQL 환경 구성. 포트와 비밀값 처리 확인
1. git switch main 후 git pull --ff-only origin main 실행
2. git switch -c feature/06-infra
3. 이 역할 폴더 안의 아래 파일만 저장소 루트 기준 같은 경로에 복사한다. 안내문은 복사하지 않는다.
```
infra/docker/compose.yaml
```
4. 다음 명령을 차례로 실행한다.
```
python web/manage.py test monitoring.tests.Lab.test_infra
git add -- infra/docker/compose.yaml
git diff --cached
git commit -m "SD-S04 infra"
git push -u origin feature/06-infra
```
5. GitHub에서 base main, compare feature/06-infra로 PR 생성 → 다른 팀원이 변경 파일 확인 → 병합. 별도 실습 브랜치 사용 시 main을 해당 브랜치로 바꾼다.

## 병합 후 또는 완성본에서
Git 사용자는 git switch main 과 git pull --ff-only origin main 을 실행한다. 아래 명령은 저장소 루트 기준이다. 기본 SQLite로 먼저 확인 가능하다.
```
python tests/run.py
python web/manage.py migrate
python web/manage.py seed_lab
python web/manage.py runserver 127.0.0.1:8000
```
최초 seed_lab에서만 출력되는 임시 비밀번호를 사용한다. 분실 시 python web/manage.py changepassword lab_soc 실행. 터미널 암호를 공유하거나 캡처하지 않는다.
http://127.0.0.1:8000/soc/events/1002 에서 lab_soc 로그인 → U-02, 대량 다운로드, 높음, 임시 제한, 가상 AI 요약 확인. 조회는 같은 GET을 반복한다. 로그아웃 후 lab_staff는 403. lab_soc로 1003은 타 고객이라 404, 1004는 분석 대기. POST 변경은 거부한다.

## PostgreSQL로 통합 (06 담당, Docker Desktop 사용 시)
새 PowerShell에서 가상환경을 활성화하고 아래를 실행한다. .env.example은 변수 목록이며 자동 로드하지 않는다. 암호는 로컬 암호 관리자에 보관하고 기존 볼륨은 최초 암호를 사용한다.
```
$env:LAB_DB="postgres"
$env:PGUSER="lab_owner"
$env:PGPORT="55432"
$env:PGPASSWORD=[System.Net.NetworkCredential]::new("",(Read-Host "로컬 DB 비밀번호" -AsSecureString)).Password
docker compose -f infra/docker/compose.yaml up -d --wait
```
위의 테스트부터 runserver까지 네 줄을 같은 창에서 다시 실행한다. SQLite 데이터가 복사되지 않으므로 새 암호를 확인한다. DBeaver에 PostgreSQL, 127.0.0.1, 55432, sdp_lab, lab_owner로 접속하여 database/sql/check.sql 실행 → 1002 한 행 확인. 종료는 Ctrl+C 후 docker compose -f infra/docker/compose.yaml down 실행.
이 실습의 DB 계정은 테스트 DB 생성이 가능한 로컬 소유자다. 운영에서는 별도 인증 저장소와 고객별로 제한된 읽기 전용 뷰 계정을 분리한다. DEBUG 및 임시 세션 키를 쓰는 로컬 전용 예제라 재시작하면 다시 로그인한다. Wazuh·AI·Shuffle은 JSON 모의 입력이며 실제 차단이나 알림은 없다. OCR과 Cloudflare는 설계 위치만 포함한다.
