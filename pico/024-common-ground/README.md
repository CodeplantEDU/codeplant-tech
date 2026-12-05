# Pico 24편 · 공통 GND가 필요한 이유

Pico가 푸시버튼 입력을 1 또는 0으로 읽는 조건을 비교합니다. GND는 Pico가 입력 전압을 판단하는 기준이자, 버튼을 눌렀을 때 전류가 돌아오는 경로의 일부입니다.

## 준비물

- Raspberry Pi Pico 1 (RP2040), 데이터 전송이 되는 Micro-USB 케이블
- 상시 열림형 2단자 푸시버튼, 점퍼선 2개, 필요한 경우 브레드보드
- Thonny와 Pico 1용 MicroPython. [공식 펌웨어와 설치 방법](https://micropython.org/download/RPI_PICO/) · [Thonny 설치](https://thonny.org/)

핀 헤더가 없는 Pico 보드는 배선할 수 있도록 호환 핀 헤더를 먼저 장착하세요. 이 예제에는 별도 저항이나 라이브러리가 필요 없습니다.

## 배선

USB를 분리하고 Pico의 부품 면이 보이게 두세요. USB 단자가 위쪽일 때 18번과 19번은 왼쪽 핀 줄 아래쪽에 있습니다.

| Pico 물리 핀 | 버튼 쪽 | 역할 |
| --- | --- | --- |
| 18번 · GND | B | 전류가 Pico GND로 돌아오는 선 |
| 19번 · GP14 | A | 버튼 입력을 읽는 선 |

A와 B는 그림에서 두 단자를 구분하는 이름입니다. 두 단자 사이가 평소에는 떨어져 있고 누를 때 이어지는 스위치를 사용하세요. Pico의 전원은 USB만 사용합니다. GP14에 5 V를 연결하지 마세요.

![Pico 왼쪽 핀 줄의 18번 GND와 19번 GP14를 푸시버튼 두 단자에 연결](circuit.png)

## Thonny에서 실행

1. 배선을 마친 뒤 Pico를 USB로 연결하세요.
2. Thonny의 **Run → Select interpreter**에서 **MicroPython (Raspberry Pi Pico)**와 연결 포트를 선택하세요.
3. **File → Open**으로 [main.py](main.py)를 컴퓨터에서 열고 **F5**를 누르세요. **View → Shell**에서 0.25초마다 한 줄씩 출력되는 값을 확인하세요.
4. 버튼을 뗀 상태에서 `1`, 약 1초 동안 눌렀을 때 `0`이 여러 줄 보이는지 확인하세요.

[Thonny 공식 실행·셸 안내](https://github.com/thonny/thonny/wiki/MicroPython)

```python
from machine import Pin
from time import sleep_ms

button = Pin(14, Pin.IN, Pin.PULL_UP)

while True:
    print(button.value())
    sleep_ms(250)
```

`Pin.IN`은 GP14를 입력으로 설정합니다. `Pin.PULL_UP`을 켜면 Pico 내부 저항이 GP14를 3.3 V 쪽에 둡니다. 버튼을 누르면 GP14가 버튼을 거쳐 GND에 가까워집니다. `value()`가 읽는 것은 전압의 숫자 자체가 아니라 입력 상태 1 또는 0이에요.

![버튼 뗌·누름에 따른 내부 풀업 회로와 입력 상태](pull-up-flow.png)

## GND 선 비교

1. 두 선을 연결하고 버튼을 뗐을 때와 눌렀을 때의 값을 기록하세요.
2. USB를 먼저 빼고 **버튼의 GND 선 한쪽 끝**만 분리하세요. 분리한 끝이 다른 핀에 닿지 않게 둡니다. USB를 다시 연결하고 F5를 눌러 버튼의 누름 값을 확인하세요.
3. USB를 다시 뺀 뒤 GND 선을 원위치에 연결하세요. USB를 연결하고 다시 실행해 누름 값이 돌아오는지 확인하세요.

| 배선 | 버튼 | 예상 출력 |
| --- | --- | --- |
| GND 연결 | 뗌 | `1` |
| GND 연결 | 누름 | `0` |
| GND 선 한쪽 분리 | 누름 | `1` 유지 |
| GND 다시 연결 | 누름 | `0` |

GND 선이 끊기면 버튼을 눌러도 GP14에서 GND로 이어지는 경로가 닫히지 않습니다. 이 회로에서는 내부 풀업이 입력을 3.3 V 쪽에 두므로 `1`이 예상됩니다.

![버튼을 누른 상태에서 GND 연결과 GND 선 분리를 비교](ground-comparison.png)

## 값이 달라지지 않을 때

- Thonny 셸에 아무 값도 나오지 않으면 인터프리터와 USB 데이터 케이블을 확인하고 F5를 누르세요.
- 버튼을 눌러도 계속 `1`이면 USB를 뺀 뒤 GND 선과 GP14 선이 지정된 18번·19번에 꽂혔는지 확인하세요.
- 손을 떼도 계속 `0`이면 USB를 뺀 뒤 버튼 두 단자나 브레드보드 구멍이 이미 이어져 있는지 확인하세요.

GND를 기준으로 신호를 주고받는 두 저전압 장치를 연결할 때도 받는 쪽의 GND 기준과 허용 입력 전압을 함께 확인하세요.

## 검증과 출처

Raspberry Pi 공식 핀 배치와 MicroPython 문서를 대조했습니다. [verify.py](verify.py)는 PC에서 코드에 합성 입력 `1, 0, 1, 0`을 넣어 출력과 읽기 간격을 점검합니다. 표의 값은 예상값이며 실제 Pico와 버튼으로 배선하거나 실행한 측정값은 없습니다.

- [Raspberry Pi Pico 공식 핀 배치](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)
- [MicroPython RP2 GPIO 문서](https://docs.micropython.org/en/latest/rp2/quickref.html#pins-and-gpio)
- [Texas Instruments의 GND 기준과 로직 신호 설명](https://www.ti.com/document-viewer/lit/html/SBAA822/GUID-195F4C10-9C64-49C3-8486-E4260C9F0BD5)
- 표지 사진 © Raspberry Pi Ltd. [공식 문서 Figure 1](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico)에서 Pico 1만 잘라 사용했습니다. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [전체 출처](sources.md)
