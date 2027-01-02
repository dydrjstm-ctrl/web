# 🖥️ sysmon-web

macOS 시스템 상태(CPU 온도, 디스크 사용률, 실행 중인 앱)를 보여주는 간단한 웹 대시보드.

## 구조
- `collect.py` — 시스템 정보를 수집해 `data.json` 생성
- `index.html` — `data.json`을 읽어 대시보드 표시
- `data.json` — 스냅샷 데이터

## 실행 방법
1. 데이터 수집:
   ```bash
   python3 collect.py
   ```
2. 로컬 서버 실행:
   ```bash
   python3 -m http.server 8000
   ```
3. 브라우저에서 http://localhost:8000 접속

## 요구사항
- `osx-cpu-temp` (CPU 온도 조회용, `brew install osx-cpu-temp`)
