# 슬롯 타워 디펜스 (웹 버전)

플레이: https://winterer-code.github.io/slot-tower-defense-web/

## 구성
- `index.html`: Unity 기본 템플릿 대신 쓰는 모바일용 페이지 (전체 화면 캔버스, "터치해서 시작" 시 전체 화면 + 가로 고정, 폰을 세로로 들어도 화면을 90도 돌려 항상 가로로 표시, 터치 좌표도 보정).
- `Build/game.*`: Unity 빌드 파일. Brotli(.br) 압축을 풀어서 넣어 둠 (GitHub Pages는 .br에 필요한 헤더를 안 붙여 줌).

## 새 빌드 올리는 법
1. Unity에서 WebGL 빌드 후 폴더를 zip으로 압축
2. 압축을 푼 폴더로 `python3 -I update-build.py <빌드 폴더>` 실행
3. 커밋 후 push. **index.html은 새 빌드의 것으로 덮어쓰지 않습니다.**
