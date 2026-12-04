# Pico 23 · 임계값과 히스테리시스

가변저항을 돌리며 단일 임계값과 두 임계값의 판정을 비교합니다. Pico 내장 LED는 두 임계값으로 판단한 상태를 보여 줍니다.

## 준비물

- Raspberry Pi Pico 1(RP2040, 비무선), USB 데이터 케이블
- Bourns 3386P-1-103LF 10 kΩ 가변저항, 브레드보드와 점퍼선, 조절용 드라이버
- Thonny와 [Pico 1용 MicroPython 펌웨어](https://micropython.org/download/RPI_PICO/). 별도 라이브러리는 필요 없습니다.

## 배선

USB 전원을 뺀 상태에서 연결하세요. Pico는 부품 면을 보고 USB 단자가 위쪽인 방향으로 놓습니다. 아래 번호는 Pico의 물리 핀 번호입니다.

| 가변저항 | Pico | 역할 |
| --- | --- | --- |
| 3번 | 36번 · 3V3(OUT) | 3.3 V 전원 |
| 1번 | 33번 · AGND | 가변저항과 ADC가 공유하는 접지 |
| 2번 · 와이퍼 | 31번 · GP26 / ADC0 | 가변저항을 돌릴 때 변하는 전압 |

가변저항의 실제 다리 위치는 [Bourns 데이터시트의 3386P 도면 2쪽](https://bourns.com/docs/product-datasheets/3386.pdf#page=2)과 대조하세요. GP26이나 가변저항 전원에 VBUS(5 V)를 연결하지 마세요. Pico 1의 내장 LED는 GP25에 이미 연결되어 있습니다. Pico W의 내장 LED 연결은 다릅니다.

![Pico와 10 kΩ 가변저항 배선](circuit.png)

[배선도 확대](circuit_preview.html) · [배선 편집용 JSON](diagram.json)

## 실행과 관찰

1. Pico에 MicroPython이 없다면 BOOTSEL을 누른 채 USB로 연결하고, RPI-RP2 드라이브에 Pico 1용 UF2를 복사하세요.
2. Thonny의 인터프리터 선택에서 **MicroPython (Raspberry Pi Pico)**를 고르고 Pico의 USB 포트를 선택하세요.
3. [main.py](main.py)를 열고 F5로 실행하세요. Pico 전원이 켜질 때마다 실행하려면 Raspberry Pi Pico에 `main.py`로 저장하세요.
4. 셸에 `adc,single,hysteresis`가 표시되면 가변저항을 천천히 돌리세요. `adc`는 GP26의 `read_u16()` 반환값(0~65,535)입니다. 다음 두 열의 1은 켜짐, 0은 꺼짐입니다. 내장 LED는 `hysteresis` 열을 따릅니다. Ctrl+C로 실행을 멈출 수 있습니다.
5. 30,000 이하에서 시작해 33,000 근처까지 올리세요. 이어서 36,000 이상까지 올렸다가 다시 33,000 근처로 내리세요. 두 번째 33,000 근처에서 이전 상태가 어떻게 유지되는지 비교하세요.

## 두 판정의 기준

| 판정 | 켜짐 | 꺼짐 | 그 사이 |
| --- | --- | --- | --- |
| 단일 기준 | 33,000 이상 | 33,000 미만 | — |
| 히스테리시스 | 36,000 이상 | 30,000 이하 | 직전 상태 유지 |

프로그램을 시작하면 두 기준 판정 상태는 꺼짐입니다. 두 기준은 입력값 그대로를 읽고 출력 상태를 결정합니다. 간격이 넓으면 그 사이의 흔들림에 상태가 유지되는 범위가 넓어지고, 반대 기준까지 입력이 더 움직여야 상태가 바뀝니다. 임계값은 이 예제에서 지정한 ADC 값이며 전압 단위나 실측값으로 읽지 않습니다.

![같은 합성 입력에서 단일 기준과 두 기준의 결과 비교](comparison.png)

출력이 바뀌지 않으면 Pico 1의 USB 포트, GP26과 가변저항 2번, 3V3(OUT)과 AGND부터 확인하세요. 셸의 ADC 값이 두 기준을 실제로 넘나드는지도 살펴보세요.

## 검증 범위

PC에서 `python -B verify.py`로 경계값, 시작 상태, 상태 유지, 동일 입력에 대한 두 판정을 검사했습니다. 도표에는 합성 ADC 값을 사용했습니다. Pico 실물 배선, Thonny 연결, 실제 ADC와 LED 동작은 시험 범위에 포함되지 않았습니다.

## 출처

- [Raspberry Pi Pico 공식 핀 배치](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)
- [Raspberry Pi Pico 공식 문서와 사진](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico)
- [Raspberry Pi 문서 사용 조건](https://www.raspberrypi.com/licensing/)
- [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [MicroPython RP2 ADC](https://docs.micropython.org/en/latest/rp2/quickref.html#adc-analog-to-digital-conversion)
- [Pico MicroPython 펌웨어](https://micropython.org/download/RPI_PICO/)
- [Bourns 3386 데이터시트](https://bourns.com/docs/product-datasheets/3386.pdf)
- [Texas Instruments 히스테리시스 비교기 개념](https://www.ti.com/tool/TIPD144)

3386P의 부품 형상과 실제 핀 위치는 Bourns 데이터시트 2쪽의 3386P 도면을 확인하세요. TI 자료는 상·하한을 사용하는 원리의 근거입니다. 이 실습의 판정은 MicroPython에서 합니다.

표지 Pico 사진은 Raspberry Pi Ltd 공식 문서 Figure 1의 Pico 부분을 발췌했습니다. 사진을 포함한 표지의 사진 부분은 CC BY-SA 4.0을 따릅니다. 회로와 비교 그래프는 CODEPLANT가 그렸습니다. 그래프의 값은 합성 입력입니다.
