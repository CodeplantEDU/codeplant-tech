# Pico 27 · 시리얼 모니터로 오류 찾기

## 준비와 실행

1. Raspberry Pi Pico 1(RP2040)에 Pico용 MicroPython을 설치합니다. 컴퓨터와 Pico의 Micro USB 포트를 USB 데이터 케이블로 연결합니다.
2. Thonny에서 **Run → Select interpreter**를 열고 Pico용 MicroPython과 연결 포트를 지정합니다. 오른쪽 아래의 인터프리터 전환 메뉴로도 선택할 수 있습니다.
3. [main.py](main.py)를 편집기에서 열고 실행(▶)합니다. 아래 Shell에서 출력 순서를 확인합니다.

Pico 1의 GP25 내장 LED를 사용합니다. 외부 GPIO 핀에는 아무것도 연결하지 않습니다. USB에서 전원과 데이터가 함께 전달됩니다.

## 정상 실행

코드는 START 출력, GP25 출력 설정, `led.value(1)` 호출, LOG 출력 순서로 실행합니다. 아래는 Shell 출력 예시입니다.

```text
START
LOG
```

## NameError 재현과 수정

편집기에서 5줄의 `led.value(1)`을 `ledd.value(1)`로 바꿔 실행합니다. 아래는 Shell 출력 예시이며 실행 방법에 따라 파일 이름 표기가 달라질 수 있습니다.

```text
START
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
NameError: name 'ledd' isn't defined
```

마지막 줄에서 정의되지 않은 이름 `ledd`를 확인하고, 위쪽의 `line 5`에서 발생 위치를 찾습니다. 5줄에서 실행이 중단되어 LOG는 출력되지 않습니다. 이 출력으로 LED 상태를 판단할 수 없습니다. `led`로 되돌려 저장하고 다시 실행합니다.

## 연결도와 확인

- [USB 연결도](circuit_preview.html) · [PNG](circuit.png) · [연결 데이터](diagram.json)
- [카드 PNG](cards/) · [캡션](caption.md) · [자료 출처와 사진 라이선스](sources.md)
- `python verify.py`로 CPython 스텁 검사를 실행할 수 있습니다. 정상 코드의 출력·호출 순서와 오타의 예외 종류·발생 줄을 검사합니다. 카드와 이 문서의 Shell 텍스트는 예시입니다.
