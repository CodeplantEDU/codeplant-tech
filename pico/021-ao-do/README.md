# 21 · AO와 DO의 차이

Raspberry Pi Pico(RP2040)로 SunFounder ST0250 조도 모듈의 두 출력을 읽고 비교합니다.

## 준비물과 배선

Pico(RP2040), 헤더가 있는 SunFounder ST0250 4핀 조도 모듈, 점퍼선 4개, 브레드보드, Micro-USB 데이터 케이블, Thonny를 준비하세요. Pico에 헤더가 없다면 전원을 연결하기 전에 호환 헤더를 장착하세요.

USB를 뺀 채 Pico의 부품 면을 위로 두고 USB 단자가 위쪽을 향하게 놓으세요. 오른쪽 위에서 시작해 아래로 세면 36번이 다섯 번째, 33번이 여덟 번째, 31번이 열 번째, 21번이 맨 아래입니다.

| ST0250 단자 | Pico 물리 핀 | 역할 |
| --- | --- | --- |
| VCC | 36 · 3V3(OUT) | 3.3 V 전원 |
| GND | 33 · AGND | 공통 접지 |
| AO (A0) | 31 · GP26/ADC0 | 아날로그 전압 읽기 |
| DO (D0) | 21 · GP16 | 디지털 상태 읽기 |

![Pico와 SunFounder ST0250 연결도](circuit.png)

실제 모듈의 단자 순서는 그림과 다릅니다. 기판에 인쇄된 VCC, GND, AO(A0), DO(D0)를 찾아 이름대로 연결하세요. ST0250의 공급 전압은 3.3~5 V입니다. 이 실습은 Pico의 3.3 V를 사용합니다. VBUS나 외부 5 V를 GP26·GP16에 연결하면 Pico가 손상될 수 있습니다.

## 두 출력이 달라지는 이유

- AO(Analog Output)는 빛에 따라 변하는 전압입니다. 이 모듈은 밝을수록 AO 전압이 낮습니다. Pico의 ADC가 전압을 숫자로 바꿉니다. 12비트 ADC의 결과를 `read_u16()`은 0~65535 범위로 환산합니다. 이 숫자는 lux나 16비트 측정 정밀도를 뜻하지 않습니다.
- DO(Digital Output)는 모듈 안의 비교기가 정한 결과입니다. ST0250은 빛이 설정 기준보다 강하면 0(LOW), 그 외에는 1(HIGH)를 출력합니다. 조절 나사는 DO가 바뀌는 기준을 옮깁니다. 다른 모델은 밝기에 따른 AO 변화 방향이나 DO의 0·1 조건이 다를 수 있습니다.

## Thonny에서 읽기

1. [Pico 기본 세팅](https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/001-basic-setup)에서 MicroPython 펌웨어와 Thonny 설정을 완료하세요.
2. 배선을 확인한 뒤 USB를 연결하세요. Thonny에서 `MicroPython (Raspberry Pi Pico)`와 연결된 포트를 선택하세요.
3. [main.py](main.py)를 열고 F5로 실행하세요. Shell에 `AO:`와 숫자, `DO:`와 0 또는 1이 약 0.5초 간격으로 한 줄씩 표시됩니다. 읽기와 출력 시간은 대기 시간에 더해집니다.
4. 손전등을 가깝게 두었다가 조금씩 멀리 옮기세요. 위치별로 AO와 DO를 세 줄씩 기록하고 DO가 바뀐 두 조건을 찾으세요. DO가 계속 같으면 밝기 범위를 넓혀 보세요.
5. 광원을 고정하고 조절 나사를 조금씩 돌리세요. DO가 바뀌기 전후의 AO와 DO를 비교하세요. 기록을 마치면 Thonny의 정지 버튼을 누르세요.

```python
from machine import ADC, Pin
from time import sleep_ms

ao = ADC(Pin(26))
do = Pin(16, Pin.IN)

while True:
    print("AO:", ao.read_u16(),
          "DO:", do.value())
    sleep_ms(500)
```

`ADC(Pin(26))`은 GP26을 전압 입력으로, `Pin(16, Pin.IN)`은 GP16을 디지털 입력으로 설정합니다. 두 값을 같은 줄에 출력합니다. 추가 라이브러리는 필요하지 않습니다.

## 검증과 출처

`python -B verify.py`는 PC에서 합성 입력 두 개를 넣고 핀 설정, 출력, 500 ms 대기와 diagram.json에 적힌 핀 번호 및 연결을 확인합니다. 실물 배선과 전압, 빛과 조절 나사에 따른 출력 변화는 실험하지 않았습니다.

- [SunFounder ST0250 데이터시트](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6649/ST0250%20datasheet.pdf)
- [SunFounder 조도 모듈 사양과 출력](https://docs.sunfounder.com/projects/umsk/en/latest/01_components_basic/11-component_photoresistor.html)
- [Raspberry Pi Pico 공식 핀 배치](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)
- [MicroPython RP2 ADC 및 입력 핀](https://docs.micropython.org/en/latest/rp2/quickref.html)
- [MicroPython RPI_PICO 펌웨어](https://micropython.org/download/RPI_PICO/)
- [Pico 사진 · Raspberry Pi Ltd](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico)
- [Raspberry Pi 문서 사용 조건](https://www.raspberrypi.com/licensing/)
- [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Pico 사진은 Raspberry Pi Ltd 문서의 1세대 Pico 부분을 발췌했습니다(CC BY-SA 4.0). 표지의 두 출력 그림은 CODEPLANT가 제작한 개념도입니다. ST0250의 실물 사진은 제조사 데이터시트에서 볼 수 있습니다.
