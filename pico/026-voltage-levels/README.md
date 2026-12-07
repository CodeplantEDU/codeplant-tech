# Pico 26 · 3.3V와 5V를 구분하기

USB로 연결한 Pico 1에서 VBUS와 3V3(OUT)의 역할을 구분합니다. VBUS의 전압을 저항 두 개로 낮춰 GP26에서 읽고, MicroPython으로 원래 USB 전압을 추정합니다.

## 전원과 신호 핀

| Pico 물리 핀 | 보드 표기 | 역할 |
|---|---|---|
| 40 | VBUS | USB가 연결됐을 때의 USB 전원, 약 5 V |
| 36 | 3V3(OUT) | 보드의 3.3 V 전원 출력 |
| 35 | ADC_VREF | ADC 기준 전압. 이 실습에서는 멀티미터로만 확인 |
| 33 | AGND | ADC 측정의 기준 접지 |
| 31 | GP26 / ADC0 | 분압점 전압을 읽는 입력 |

**Pico의 GPIO와 ADC에 5 V를 직접 연결하지 마세요.** 3V3(OUT)은 이번 회로에서 비워 둡니다. USB에서만 전원을 공급합니다. 전원 입력을 VBUS, VSYS, 3V3(OUT)에 추가로 연결하지 않습니다.

## 준비와 배선

- Raspberry Pi Pico 1(RP2040, 핀 헤더 장착), USB 데이터 케이블, PC와 Thonny
- 브레드보드, 점퍼선, 10 kΩ 및 15 kΩ 저항 각 1개(오차 1%), DC 전압을 읽을 수 있는 멀티미터

![Pico 40번 VBUS—10 kΩ—분압점—15 kΩ—33번 AGND. 분압점에서 31번 GP26으로 연결](circuit.png)

1. USB를 뺀 상태에서 40번 VBUS와 분압점 사이에 10 kΩ 저항을 연결합니다. 분압점과 33번 AGND 사이에는 15 kΩ 저항을 연결합니다. 31번 GP26은 아직 연결하지 않습니다.
2. 멀티미터를 DC V 모드로 두고 검은 탐침을 AGND, 빨간 탐침을 분압점에 댑니다. USB를 꽂고 전압을 읽습니다. 검은 탐침은 AGND에 둔 채 VBUS와 ADC_VREF도 확인할 수 있습니다. 인접 핀을 탐침으로 동시에 건드리지 마세요.
3. 이 실습은 VBUS 4.75~5.25 V, 분압점 2.8~3.2 V이며 분압점이 ADC_VREF보다 낮을 때 진행합니다. 하나라도 벗어나면 USB를 빼고 저항 값·순서, 접지와 전원 핀 번호부터 확인합니다.
4. USB를 다시 빼고 분압점과 31번 GP26을 연결합니다. 배선을 확인한 뒤 USB를 연결합니다.

## Thonny에서 실행

1. 펌웨어가 없다면 [Pico 1 전용 MicroPython UF2](https://micropython.org/download/RPI_PICO/)를 받습니다. 회로 전원을 분리한 상태에서 BOOTSEL을 누른 채 USB에 연결하고, 드라이브 `RPI-RP2`에 UF2를 복사합니다.
2. Thonny에서 **Run → Select interpreter**를 열어 **MicroPython (Raspberry Pi Pico)**를 고르고 Pico의 포트를 선택합니다. [Thonny 공식 안내](https://github.com/thonny/thonny/wiki/MicroPython)
3. [main.py](main.py)를 열고 F5를 누릅니다. **Shell**에서 약 1초마다 중간점과 추정 VBUS 전압을 확인합니다. 중지하려면 Ctrl+C를 누릅니다.
4. 아래 값은 5.0 V를 가정한 계산 예시입니다. 실제 멀티미터 값과 셸 숫자를 각각 기록하고 차이를 비교하세요.

```text
ADC 3.00 V | VBUS est. 5.00 V
```

![VBUS에서 분압점으로 낮춘 전압을 GP26 ADC 값으로 읽는 흐름](voltage-flow.png)

`ADC(Pin(26))`은 GP26을 아날로그 입력으로 준비합니다. `read_u16()` 16회의 평균을 0~65535 스케일에서 전압으로 바꿉니다. 3.3 V는 기준 전압의 근삿값입니다. 분압 비율은 15 ÷ (10 + 15) = 0.60이며, 계산한 중간점 전압을 이 비율로 나눠 VBUS를 추정합니다. USB 전압, 저항 오차, ADC 기준 전압과 측정 노이즈에 따라 셸 값과 멀티미터 값은 달라질 수 있습니다.

## 검증 범위와 출처

공식 자료에서 보드 핀 배치와 ADC 입력 조건을 대조했습니다. `python verify.py`는 PC에서 고정 입력 3건과 교번 입력 1건으로 평균·전압 환산을 검사합니다. Pico 실물 실행, 멀티미터 실측과 Wokwi 시뮬레이션은 미실시입니다. 이 분압 회로는 USB 직류 전압 측정 예제입니다.

[기술 자료 및 표지 사진 출처](sources.md)
