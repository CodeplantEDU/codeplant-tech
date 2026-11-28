# 17 · 빛의 왕복으로 거리를 읽는 VL53L0X

RP2040 Raspberry Pi Pico와 Adafruit VL53L0X #3317 STEMMA QT로 물체까지의 거리를 읽어 봅니다. ToF(Time of Flight)는 센서가 보낸 적외선이 물체에서 반사되어 돌아오는 시간을 쓰는 방식입니다. 센서가 만든 거리 결과를 Pico가 I²C로 읽습니다.

![적외선의 왕복과 I²C 표시 흐름](tof-flow.png)

## 준비물과 배선

Raspberry Pi Pico(RP2040), Adafruit #3317(STEMMA QT가 있는 모델), 점퍼선 4개, 데이터 USB 케이블, Thonny, 자, 큰 평평한 물체를 준비하세요. 헤더가 장착된 보드를 사용하세요. 다른 VL53L0X 모듈은 VIN 허용 전압과 핀 이름을 먼저 확인하세요.

| Pico 핀 · 물리 번호 | #3317 | 역할 |
| --- | --- | --- |
| 3V3 OUT · 36번 | VIN | 3.3 V 전원 |
| GND · 8번 | GND | 공통 접지 |
| GP4 · 6번 | SDA | I²C 데이터 |
| GP5 · 7번 | SCL | I²C 클록 |

![Pico와 Adafruit #3317의 기능 배선도](circuit.png)

USB를 빼고 연결하세요. 그림은 연결망을 나타냅니다. 실제 핀 위치는 [Pico 핀 배치도](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)와 모듈에 인쇄된 이름을 확인하세요. VBUS·VSYS는 사용하지 않습니다. GPIO·SHDN(XSHUT)·QT 커넥터는 비워 두고 Pico의 신호 핀에 5 V를 넣지 마세요. 센서 광학 창을 가리거나 분해·개조하지 마세요.

## Thonny에서 실행하기

1. [Pico 기본 세팅](../001-basic-setup/README.md)에 따라 RP2040 Pico용 MicroPython을 준비하세요. 핀 설정은 [MicroPython 1.29.0 RP2 문서](https://docs.micropython.org/en/v1.29.0/rp2/quickref.html#hardware-i2c-bus)를 참고했습니다.
2. 센서와 Pico를 연결한 뒤 USB를 꽂으세요. Thonny에서 **도구 → 옵션 → 인터프리터**를 열고 **MicroPython (Raspberry Pi Pico)**와 실제 Pico 포트를 고르세요. 메뉴 이름은 Thonny 버전과 언어에 따라 달라질 수 있습니다.
3. [지정 버전의 vl53l0x.py](https://raw.githubusercontent.com/kapetan/MicroPython_VL53L0X/1cb1518e44f92c4b4b7942239018b1a8f304063c/vl53l0x.py)를 내려받아 Thonny에서 여세요. **파일 → 다른 이름으로 저장**을 누르고 **MicroPython 장치**를 골라 장치의 최상위 폴더에 `vl53l0x.py`로 저장하세요. Tony DiCola/Adafruit의 MIT 고지를 보존하세요.
4. 아래 전체 코드를 새 파일에 붙여 넣거나 [main.py](main.py)를 여세요. 파일을 `main.py`로 저장하고 **F5**를 누르세요. Shell(실행 결과를 보는 아래 창)에 `I2C` 목록이 뜨면 `0x29`를 찾으세요. 자동 실행이 필요할 때만 Pico의 장치 루트에 `main.py`를 저장하세요.
5. `distance_mm=` 뒤의 숫자를 읽으세요. 중지하려면 **Ctrl+C**나 Thonny의 정지 버튼을 사용하세요.

![Thonny 공식 화면 참고](thonny-official-screen.png)

Thonny 공식 일반 화면입니다. 이 센서의 실측 결과나 Pico 포트 선택 화면은 아닙니다.

## 복사해서 실행할 전체 코드

```python
from machine import I2C, Pin
from time import sleep_ms
from vl53l0x import VL53L0X

ADDRESS = 0x29
MIN_MM = 50
MAX_MM = 1000


def sample(sensor):
    distance_mm = sensor.range
    if MIN_MM <= distance_mm <= MAX_MM:
        return distance_mm
    return None


def open_sensor():
    i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
    sleep_ms(100)
    addresses = i2c.scan()
    print("I2C:", [hex(address) for address in addresses])
    if ADDRESS not in addresses:
        raise OSError("VL53L0X address 0x29 not found")

    sensor = VL53L0X(i2c, address=ADDRESS, io_timeout_ms=1000)
    sensor.measurement_timing_budget = 33_000
    return sensor


def run():
    sensor = open_sensor()
    while True:
        distance_mm = sample(sensor)
        if distance_mm is None:
            print("CHECK_TARGET")
        else:
            print("distance_mm=", distance_mm)
        sleep_ms(200)


if __name__ == "__main__":
    run()
```

## 코드가 하는 일

| 코드 | 역할 |
| --- | --- |
| `I2C`, `Pin`, `sleep_ms`, `VL53L0X` | Pico의 통신·핀 설정 기능, 밀리초 대기 함수, 센서 드라이버를 불러옵니다. |
| `ADDRESS`, `MIN_MM`, `MAX_MM` | 센서 기본 주소와 이번 실습의 50~1000 mm 비교 범위를 정합니다. |
| `sample()` | `sensor.range`로 단일 측정을 요청하고, 비교 범위 안이면 mm 값을, 범위 밖이면 `None`을 돌려줍니다. |
| `open_sensor()`의 `I2C()`, `sleep_ms(100)`, `scan()` | I²C0에 GP4(SDA)·GP5(SCL)를 잡고 100 kHz로 시작합니다. 100 ms 대기 후 응답한 주소를 찾습니다. |
| `print()`, `raise OSError()` | 주소 목록을 16진수로 표시합니다. 0x29가 없으면 센서 초기화 전에 실행을 멈춥니다. |
| `VL53L0X(..., io_timeout_ms=1000)` | 주소 0x29에 있는 센서를 초기화합니다. 드라이버의 대기 제한을 1000 ms로 둡니다. |
| `measurement_timing_budget = 33_000` | 한 번의 측정에 쓰는 시간 예산을 33,000 µs(33 ms)로 설정합니다. |
| `run()` 안의 반복, `print()`, `sleep_ms(200)` | 범위 안이면 거리, 밖이면 `CHECK_TARGET`을 표시합니다. 출력 뒤 200 ms 쉬므로 실제 출력 간격에는 측정·통신 시간도 더해집니다. |
| `if __name__ == "__main__"` | 이 파일을 직접 실행할 때 반복 측정을 시작합니다. |

## 관찰과 점검

센서 앞면부터 물체까지 자로 100·300·500 mm를 재고, 각 위치에서 Shell 출력 여러 줄을 적어 보세요. 같은 위치의 변동 폭을 먼저 보고 자로 잰 거리와 얼마나 다른지 비교하세요. 큰 평평한 물체를 정면에 놓고, 물체의 색·크기·기울기와 주변 빛 중 하나만 바꿔 다시 비교해 보세요.

`CHECK_TARGET`은 드라이버가 돌려준 숫자가 이 코드의 50~1000 mm 범위를 벗어났다는 뜻입니다. 이 드라이버의 `range`는 거리 레지스터를 사용하며 ST API의 전체 측정 상태 코드를 검사하지 않습니다. 범위 안에도 이상값이 있을 수 있고 mm 정수 출력은 1 mm 정확도를 보장하지 않습니다. 이 실습은 실제 모듈의 거리 오프셋이나 크로스토크를 따로 보정하지 않습니다.

- `0x29`가 보이지 않거나 `OSError`가 나오면 USB를 뺀 뒤 VIN·GND·SDA·SCL을 다시 대조하세요.
- 드라이버 파일을 찾지 못하면 Pico의 루트에 `vl53l0x.py`가 있는지 확인하세요.
- 시간이 초과되면 정지하고 전원과 배선을 먼저 확인하세요. 기본 주소 0x29를 쓰는 다른 센서는 분리하세요.

## 검증과 출처

CPython에서 합성 I²C 및 드라이버 응답으로 GP4·GP5, 주소 확인, 범위 경계, 시간 초과 전파를 확인합니다. 실제 Pico 펌웨어와 센서는 미시험이며 관찰 절차에 실측값을 사용하지 않았습니다.

- [STMicroelectronics VL53L0X 데이터시트](https://www.st.com/resource/datasheet/vl53l0x.pdf)
- [Adafruit #3317 제품과 사진](https://www.adafruit.com/product/3317), [Adafruit 핀 안내](https://learn.adafruit.com/adafruit-vl53l0x-micro-lidar-distance-sensor-breakout/pinouts)
- [Raspberry Pi Pico 공식 핀 배치도](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf), [MicroPython 1.29.0 RP2 I²C](https://docs.micropython.org/en/v1.29.0/rp2/quickref.html#hardware-i2c-bus)
- [MicroPython Pico 배포 및 보드 사진](https://micropython.org/download/RPI_PICO/), [Thonny 공식 참고 화면](https://thonny.org/img/screenshot.png)
- [kapetan/MicroPython_VL53L0X 고정 커밋](https://github.com/kapetan/MicroPython_VL53L0X/tree/1cb1518e44f92c4b4b7942239018b1a8f304063c). MIT 고지를 포함하는 파일을 링크했습니다.
- [CODEPLANT 유튜브](https://www.youtube.com/@codeplant2024)는 본문을 가져오지 못해 이 편의 기술 근거로 사용하지 않았습니다.

제품 사진과 Thonny 참고 화면은 표시 크기를 조정했습니다. 별도 재배포 라이선스 표기는 확인되지 않아 원권리자의 사용 조건을 따릅니다. 배선과 ToF 흐름은 직접 그린 설명용 도식입니다. HTML에 편집 가능한 SVG를 보존했습니다.
