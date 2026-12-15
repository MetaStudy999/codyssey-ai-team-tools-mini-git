# Mini Git 명령 실습

저장소 루트에서 `python -B main.py < examples/basic.txt`를 실행한다. 입력 파일의 명령을 실제 CLI가 한 줄씩 처리한다. 예상 핵심 결과는 `Path: c000002->c000001->c000003`, `Unknown branch: missing`, `[main c000004] Recovery`이다. 실제 결과는 실행 환경에서 확인한다. 변경 이력은 세션 종료 시 메모리에서 사라진다.

알고리즘별 독립 예제는 기존 [13장 실습](../README.md#13-장별-따라하기)을 참고한다.
