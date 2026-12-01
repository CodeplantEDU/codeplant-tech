# 20 · 마른 흙과 젖은 흙을 비교하는 토양 수분 센서

Raspberry Pi Pico (RP2040) · MicroPython · DFRobot SEN0193

SEN0193 주변 흙에 물이 늘어나면 전기적 특성인 정전용량이 달라집니다. 센서는 그 변화를 출력 전압으로 바꿉니다. Pico는 GP26에 들어온 전압을 ADC(아날로그-디지털 변환기)로 숫자로 읽습니다.

## 준비물과 배선

1세대 Raspberry Pi Pico, DFRobot SEN0193, 센서의 Gravity 3핀 케이블, 점퍼선, USB 데이터 케이블, 작은 용기 두 개, 같은 종류의 흙과 물을 준비합니다. Pico에 핀 헤더가 없다면 헤더가 장착된 보드가 필요합니다.

Pico의 USB를 빼고 연결하세요. 보드는 부품이 보이고 USB 단자가 위로 오도록 놓습니다. 아래 세 핀은 모두 오른쪽 줄에 있습니다. 센서의 단자와 케이블 표기를 먼저 확인하세요.

| SEN0193 케이블 | Pico | 역할 |
|---|---|---|
| 빨강 VCC | 3V3(OUT) · 36번 | 3.3 V 전원 |
| 검정 GND | AGND · 33번 | 센서와 ADC의 공통 기준점 |
| 노랑 Signal | GP26(ADC0) · 31번 | 센서 출력 전압 입력 |

![USB가 위인 Pico와 SEN0193의 세 선 연결](circuit.png)

제조사 사양에서 SEN0193 전원은 3.3~5.5 V, 출력은 0~3.0 V입니다. 이 실습은 Pico의 3V3(OUT)으로 센서를 구동합니다. VBUS는 USB의 5 V 핀입니다. VBUS를 GP26에 연결하면 보드를 손상시킬 수 있습니다. GP26은 최대 3.3 V 범위에서 사용하세요.

## Thonny에서 실행

1. 1세대 Pico용 MicroPython이 설치된 보드를 USB로 연결합니다. 처음 설치한다면 [Pico용 UF2](https://micropython.org/download/RPI_PICO/)와 [Raspberry Pi 시작 안내](https://projects.raspberrypi.org/en/projects/getting-started-with-the-pico)를 따릅니다.
2. Thonny의 오른쪽 아래 인터프리터 메뉴에서 MicroPython (Raspberry Pi Pico)를 선택합니다. 목록에 포트가 여러 개면 Pico가 연결된 포트를 고릅니다.
3. 파일 → 열기에서 이 컴퓨터에 내려받은 `main.py`를 열고 F5를 누릅니다. 화면 하단 Shell에 `raw:` 뒤 숫자가 약 0.5초마다 표시됩니다.

인터프리터 메뉴 위치는 Raspberry Pi 공식 Python SDK의 [그림 5 화면](https://datasheets.raspberrypi.com/pico/sdk/pico_python_sdk.pdf#page=32)에서 볼 수 있습니다.

```python
from machine import ADC, Pin
from time import sleep_ms

sensor = ADC(Pin(26))

while True:
    raw = sensor.read_u16()
    print("raw:", raw)
    sleep_ms(500)
```

`Pin(26)`에는 물리 핀 번호 31이 아니라 GPIO 이름 GP26의 번호 26을 씁니다. `read_u16()`은 입력을 0~65535 범위의 정수로 돌려줍니다. 센서 전압 범위가 ADC의 전체 입력 범위보다 좁으므로 양 끝 값이 실험에서 나올 필요는 없습니다.

## 두 조건의 입력값 비교

1. 같은 흙을 두 용기에 나눠 담고 한쪽에만 물을 섞습니다. [제조사 삽입 그림](https://wiki.dfrobot.com/sen0193/docs/18037)의 붉은 경고선 아래에 흙 표면이 오도록 프로브를 꽂습니다. 상단 회로와 커넥터는 마른 상태로 둡니다.
2. 센서를 같은 깊이로 넣고 흙의 다짐 정도를 비슷하게 맞춥니다. 센서를 옮길 때 프로브에 붙은 흙을 털어냅니다. 각 조건에서 값이 안정되면 세 번 이상 적으세요.
3. 어느 쪽이 더 큰지, 반복 값의 차이가 얼마나 되는지 비교한 뒤 Thonny의 정지 버튼을 누릅니다. 제조사 자료에서는 수분이 늘면 센서 출력이 낮아지는 경향을 설명합니다. `raw`는 현재 조건에서 비교하는 ADC 원시값입니다. 토양 수분 함량(%)을 구하려면 해당 흙에 대한 별도 보정이 필요합니다.

값이 거의 바뀌지 않으면 31번 GP26, 33번 AGND, 36번 3V3(OUT)과 센서 표시, 삽입 깊이부터 확인하세요. Shell 출력이 없으면 Thonny 인터프리터와 USB 데이터 연결을 먼저 봅니다.

## 검증 범위

`python -B verify.py`는 PC에서 합성 입력으로 ADC 선택, 읽기·출력·대기 순서와 연결 자료를 확인합니다. 실물 Pico와 SEN0193의 구동, 전압, 토양 수분은 측정하지 않았습니다. 배선 HTML은 편집 가능한 설명 그림입니다.

[기술 근거와 사진 출처](sources.md)
