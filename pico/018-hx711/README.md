# 18 · 로드셀의 작은 변화를 무게 숫자로 읽기

RP2040 Raspberry Pi Pico, SparkFun HX711 SEN-13879, TAL220B 5 kg(SEN-14729)로 무게를 읽어 봅니다. 로드셀을 누르면 내부 저항과 신호선 사이의 작은 전압 차이가 바뀝니다. HX711은 이 신호를 키우고 24비트 디지털 값으로 바꿉니다. Pico가 원시값을 읽어 빈 판의 값을 빼고 기준 추로 구한 비율을 적용하면 g로 표시할 수 있습니다.

## 준비물과 로드셀 고정

Pico와 MicroPython, Thonny, USB 데이터 케이블, 위의 HX711과 로드셀, 안정화된 별도 DC 5 V 전원, 점퍼선과 절연재, 고정 받침·받침판·간격재·제품 치수에 맞는 나사, 질량을 아는 기준 추를 준비하세요. 헤더는 미리 장착하고, 전선을 연결하기 전 두 전원을 끄세요.

로드셀 한쪽 끝은 아래 받침에, 반대쪽 끝은 위 받침판에 고정하세요. 하중 방향 표시와 치수도를 확인하고 중앙부가 살짝 휘어도 받침에 닿지 않게 간격을 두세요. 받침판·나사·추가 로드셀에 가하는 총하중은 5 kg 이내로 유지합니다. 물체를 떨어뜨리거나 판을 비틀지 마세요. 코드 입력 검사는 물리적 과부하를 막을 수 없습니다.

## Pico와 HX711 배선

| 연결할 곳 | SEN-13879 | 역할 |
| --- | --- | --- |
| Pico 3V3 OUT · 물리 36번 | VDD | 디지털 신호 기준 3.3 V |
| 외부 안정화 +5 V | VCC | 아날로그·로드셀 전원 |
| Pico GP16 · 물리 21번 | DAT | HX711 DOUT → SPI0 MISO |
| Pico GP19 · 물리 25번 | CLK | SPI0 MOSI → HX711 PD_SCK |
| Pico GND · 물리 23번 및 외부 전원 GND | GND | 공통 접지 |

![Pico와 SEN-13879 전원·신호 기능 배선도](circuit.png)

Pico는 USB로 공급합니다. 외부 5 V는 **HX711 VCC에만** 연결하세요. Pico나 HX711의 VDD에 외부 5 V를 넣지 말고 VCC와 VDD도 서로 잇지 마세요. 이 배선은 VCC와 VDD를 따로 연결할 수 있는 SparkFun SEN-13879 전용입니다. 그림은 연결 관계를 나타냅니다. 커넥터에 실제로 꽂을 때에는 Pico 물리 번호와 모듈 인쇄를 대조하세요. 여러 접지선을 꽂을 때에는 브레드보드의 공통 접지 줄을 쓰세요.

### 로드셀 네 선

| TAL220B 선 | SEN-13879 인쇄 | 역할 |
| --- | --- | --- |
| 빨강 | RED | E+ |
| 검정 | BLK | E− |
| 초록 | GRN | S+ / A+ |
| 흰색 | WHT | S− / A− |
| 비워 둠 | YLW·B+·B− | 미사용 |

![TAL220B 네 선과 HX711 단자 기능 배선도](hx711_loadcell.png)

SparkFun의 일반 안내에는 다른 로드셀 색상 조합도 나옵니다. 위 표는 TAL220B 데이터시트와 SEN-13879의 공식 회로에 표시된 단자를 대조했습니다. 다른 로드셀의 배선은 제조사 자료에서 다시 확인하세요.

### GP18을 코드에만 쓰는 이유

HX711은 DAT가 LOW가 되면 읽을 값이 준비된 상태입니다. 이 예제는 Pico 하드웨어 SPI0의 MOSI(GP19)에서 반복되는 비트 패턴을 보내 HX711 CLK에 읽기 펄스를 만듭니다. MISO(GP16)는 DAT의 비트를 받습니다. 24비트 값 뒤의 한 펄스로 다음 변환도 채널 A, 128배로 설정합니다. SPI의 SCK 핀인 GP18(물리 24번)은 초기화에만 쓰므로 선을 꽂지 마세요. I²C 주소를 찾을 필요는 없으며 다른 SPI 장치를 이 버스에 함께 연결하지 마세요.

1 MHz는 코드로 지정한 SPI 비트 전송 속도입니다. HX711 변환 횟수와는 별개입니다. HX711의 CLK가 약 60 µs를 넘겨 HIGH로 유지되면 절전으로 들어갈 수 있습니다. 드라이버가 한 번에 펄스를 만드는 이유입니다. 펄스 구간에는 대기나 출력을 삽입하지 마세요. 실제 펄스 폭은 측정하지 않았습니다.

## Thonny에서 실행하기

1. [Pico 기본 세팅](../001-basic-setup/README.md)으로 RP2040 Pico용 MicroPython과 Thonny를 준비하세요. SPI 사용법은 MicroPython 1.29.0 RP2 문서를 참고했습니다.
2. 두 전원이 꺼진 상태에서 배선을 대조하세요. Pico를 USB로 연결하고 외부 5 V를 켜세요. Thonny의 **도구 → 옵션 → 인터프리터**에서 **MicroPython (Raspberry Pi Pico)**와 실제 Pico 포트를 고르세요. 메뉴 이름은 버전과 언어에 따라 달라질 수 있습니다.
3. [지정 버전 hx711_spi.py](https://raw.githubusercontent.com/robert-hh/hx711/a5502c9400b72cc79c4343eb082a153f1ae2f3a5/hx711_spi.py)를 내려받아 여세요. **파일 → 다른 이름으로 저장 → MicroPython 장치**를 골라 Pico 최상위 폴더에 `hx711_spi.py`로 저장합니다. MIT 라이선스 고지를 보존하세요.
4. [main.py](main.py)를 열거나 아래 코드를 복사하고 **F5**를 누르세요. 하단 **Shell**에서 실행 안내를 확인합니다.
5. 빈 받침판이 흔들리지 않을 때 `Press Enter to tare`에서 Enter를 누르세요. `ZERO_OK raw=` 뒤에 빈 판 원시값 10개의 평균이 나옵니다.
6. `Known mass in grams`에 실제 가지고 있는 기준 추의 확인된 질량을 g로 입력하세요. 그 추를 올리고 안정되면 `Press Enter to calibrate`에서 Enter를 누르세요. `CAL_OK counts_per_g=` 다음에 `raw=`와 `mass_g=`가 이어집니다. 코드가 추의 질량이나 안정 상태를 자동으로 확인해 주지는 않습니다.
7. Ctrl+C로 멈추세요. 재실행하거나 받침판을 바꾸면 영점과 보정을 다시 진행하세요.

![Thonny 공식 화면 참고](thonny-official-screen.png)

이 그림은 Thonny의 공식 일반 화면입니다. Pico 설정이나 이 예제의 실제 실행 결과는 포함되어 있지 않습니다.

## 복사해 실행할 전체 코드

```python
from machine import Pin, SPI
from time import sleep_ms
from math import isfinite
from hx711_spi import HX711

SAMPLES = 10


def average_raw(sensor):
    total = 0
    for _ in range(SAMPLES):
        value = sensor.read()
        if value <= -8388608 or value >= 8388607:
            raise ValueError("ADC_SATURATED")
        total += value
    return total / SAMPLES


def calibrate(zero_raw, loaded_raw, known_g):
    if not isfinite(known_g) or not 0 < known_g <= 5000:
        raise ValueError("KNOWN_MASS_G_INVALID")
    counts_per_g = (loaded_raw - zero_raw) / known_g
    if not isfinite(counts_per_g) or abs(counts_per_g) < 1:
        raise ValueError("CALIBRATION_TOO_SMALL")
    return counts_per_g


def run():
    # HX711 SCK is driven by SPI MOSI; GP18 stays disconnected.
    clock = Pin(19, Pin.OUT, value=0)
    data = Pin(16, Pin.IN)
    spi = SPI(0, baudrate=1000000, polarity=0, phase=0,
              sck=Pin(18), mosi=clock, miso=data)
    try:
        sensor = HX711(clock, data, spi, gain=128)
        print("Remove load; wait until the empty platform is stable.")
        input("Press Enter to tare: ")
        zero_raw = average_raw(sensor)
        print("ZERO_OK raw=", zero_raw)
        known_g = float(input("Known mass in grams: "))
        if not isfinite(known_g) or not 0 < known_g <= 5000:
            raise ValueError("KNOWN_MASS_G_INVALID")
        print("Place that known mass; wait until stable.")
        input("Press Enter to calibrate: ")
        loaded_raw = average_raw(sensor)
        counts_per_g = calibrate(zero_raw, loaded_raw, known_g)
        print("CAL_OK counts_per_g=", counts_per_g)
        while True:
            raw = average_raw(sensor)
            mass_g = (raw - zero_raw) / counts_per_g
            print("raw=", raw, "mass_g=", round(mass_g, 1))
            sleep_ms(300)
    finally:
        spi.deinit()
        clock.init(Pin.OUT, value=0)


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as error:
        print("STOP:", error)
        print("Power off both supplies before checking wiring/load.")
```

## 코드가 하는 일

| 코드 | 역할 |
| --- | --- |
| `Pin`, `SPI`, `sleep_ms`, `isfinite`, `HX711` | 핀 설정, SPI 통신, 밀리초 대기, 유한수 확인과 센서 드라이버를 불러옵니다. |
| `SAMPLES`, `average_raw()`, `for` | 원시값을 10번 읽어 더한 뒤 10으로 나눕니다. 부호 있는 24비트 값의 끝에 닿으면 포화 의심으로 중단합니다. |
| `calibrate()`와 `known_g` 판정 | 유한한 양수이면서 5000 이하인 기준 질량을 받습니다. 받침판을 포함한 총하중 제한도 별도로 지키세요. |
| `counts_per_g` | 기준 추를 올렸을 때 값에서 빈 판의 값을 빼고, 기준 질량으로 나눕니다. 장착·신호 방향에 따라 음수가 될 수 있습니다. 절댓값이 1 미만이면 이 예제는 보정을 중단합니다. |
| `Pin(19)`, `Pin(16)`, `SPI(0)` | GP19의 MOSI가 읽기 펄스를 내고, GP16의 MISO가 DAT를 받습니다. 하드웨어 SPI0을 1 MHz, mode 0으로 설정합니다. GP18에는 선을 연결하지 않습니다. |
| `HX711(..., gain=128)` | 드라이버가 센서를 초기화하며 읽기를 수행하고 채널 A의 증폭 배율을 지정합니다. |
| `input()`, `float()`, `zero_raw`, `loaded_raw` | 사용자의 Enter와 기준 질량을 받아 빈 판 및 기준 추의 평균값을 저장합니다. |
| `(raw - zero_raw) / counts_per_g` | 원시값에서 영점을 빼고 1 g당 변화량으로 나눠 질량을 구합니다. |
| `print()`, `round(..., 1)`, `sleep_ms(300)` | raw와 소수 한 자리 g를 표시합니다. 출력 뒤 300 ms 쉬며, 실제 간격에는 센서가 10번 값을 변환하는 시간이 더해집니다. |
| `finally`, `deinit()`, `clock.init(...)` | 중지하거나 오류가 발생해도 SPI를 해제하고 GP19를 LOW로 둡니다. |
| `if __name__ == "__main__"`, `except` | 파일을 직접 실행하면 실습을 시작합니다. 통신·입력 문제가 발생하면 `STOP`과 오류를 표시합니다. |

## 직접 비교하고 점검하기

추를 내린 뒤 0 근처로 돌아오는지, 같은 위치에 추를 다시 올리면 비슷한 숫자가 나오는지 기록하세요. 질량을 아는 다른 추로도 반복하세요. 같은 질량에서도 고정 상태·하중 위치·온도·영점 변화에 따라 숫자가 달라질 수 있습니다. 24비트는 변환값의 표현 범위를 나타내며 소수 한 자리의 출력이 0.1 g 정확도를 보장하지 않습니다.

- `Sensor does not respond`는 드라이버가 1 ms씩 최대 1000번 기다리는 동안 DAT가 LOW로 바뀌지 않은 경우입니다. 실제 경과 시간에는 실행 오버헤드가 더해집니다.
- `ADC_SATURATED`가 나오면 두 전원을 끄고 총하중·고정 상태·신호선을 확인하세요. `CALIBRATION_TOO_SMALL`이면 기준 추를 올린 상태와 원시값 변화를 확인하세요.
- `KNOWN_MASS_G_INVALID`이면 확인된 양수의 질량을 g로 입력하세요. 드라이버를 찾지 못하면 `hx711_spi.py` 파일 이름과 장치 내 위치를 확인하세요.

## 검증과 출처

`verify.py`는 합성 입력에서 10회 평균, ADC 범위, 시간 초과 전파, 양·음 보정계수, 입력 제한, 영점부터 g 출력까지의 흐름과 중지·오류 뒤 정리를 검사합니다. 합성 값은 실측 기록이 아닙니다. 카드 10장(1080×1350)과 모바일 배치·편집기 저장·전체 ZIP 순서도 점검했습니다. 실제 Pico 펌웨어, 센서, SPI 파형, 고정과 실물 측정 정확도는 미시험입니다.

- [SparkFun HX711 설치·전원 안내](https://learn.sparkfun.com/tutorials/load-cell-amplifier-hx711-breakout-hookup-guide/all) 및 [SEN-13879 회로도](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/SparkFun_HX711_Load_Cell_v11.pdf)
- [Avia HX711 데이터시트](https://cdn.sparkfun.com/assets/b/f/5/a/e/hx711F_EN.pdf) 및 [TAL220B 정격·핀 데이터시트](https://cdn.sparkfun.com/assets/e/5/f/5/6/TAL220B.pdf)
- [Raspberry Pi Pico 공식 핀 배치도](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf) 및 [MicroPython 1.29.0 하드웨어 SPI](https://docs.micropython.org/en/v1.29.0/rp2/quickref.html#hardware-spi-bus)
- [robert-hh HX711 드라이버 고정 커밋 · MIT](https://github.com/robert-hh/hx711/tree/a5502c9400b72cc79c4343eb082a153f1ae2f3a5)
- [Pico 공식 배포 사진](https://micropython.org/download/RPI_PICO/), [SparkFun SEN-13879 사진](https://www.sparkfun.com/sparkfun-load-cell-amplifier-hx711.html), [SparkFun TAL220B 사진](https://www.sparkfun.com/load-cell-5kg-straight-bar-tal220b.html), [Thonny 공식 참고 화면](https://thonny.org/img/screenshot.png)
- [CODEPLANT 유튜브](https://www.youtube.com/@codeplant2024)는 이번 조회에서 본문을 확인하지 못했습니다.

제품 사진은 표시 크기를 조절하고 SparkFun 사진 두 장을 나란히 배치했습니다. 제품 사진과 Thonny 화면에는 별도 재배포 라이선스 표기를 확인하지 못했으며 원권리자의 사용 조건을 따릅니다. 배선 그림은 공식 연결을 바탕으로 직접 그린 기능 배선도입니다. 편집 가능한 SVG는 각각의 HTML 안에 있습니다.
