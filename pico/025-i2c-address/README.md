# Pico 25편 · I2C 주소 확인하기

Raspberry Pi Pico에서 BMP280 모듈 하나를 연결하고, MicroPython으로 응답한 I2C 주소를 읽습니다. 주소는 같은 통신선에서 장치에 말을 걸 때 쓰는 번호입니다.

## 준비물과 배선

- Raspberry Pi Pico 1(RP2040), Adafruit BMP280 #2651 STEMMA QT 모듈의 핀 헤더, 점퍼선 4개, USB 데이터 케이블, Thonny
- Pico용 MicroPython이 설치되어 있어야 합니다. 이 예제에서는 별도 센서 라이브러리 없이 내장 `machine` 모듈을 사용합니다. 펌웨어가 없다면 [Pico 1용 UF2](https://micropython.org/download/RPI_PICO/)를 사용합니다.
- USB를 뺀 상태에서 연결합니다. 실습 전원은 Pico의 USB 한 곳에서 공급합니다. 모듈 VIN에는 Pico의 3V3(OUT)을 연결하고, Pico의 GPIO나 I2C 신호선에는 5 V를 연결하지 마세요.

| Pico 핀 | 물리 번호 | Adafruit BMP280 #2651 | 역할 |
| --- | ---: | --- | --- |
| 3V3(OUT) | 36 | VIN | 모듈 3.3 V 전원 |
| GND | 8 | GND | 공통 GND |
| GP4 | 6 | SDI | SDA 데이터 |
| GP5 | 7 | SCK | SCL 클록 |

모듈의 3Vo, SDO, CS는 미연결 상태로 둡니다. 이 실습은 #2651 보드 내장 회로를 사용합니다. 다른 모듈의 핀 배치, 전압, 풀업과 주소 설정은 해당 제조사 자료를 따르세요.

![Pico 물리 핀과 BMP280 모듈 핀의 기능 배선도](circuit.png)

## 실행 방법

1. 배선을 확인한 뒤 Pico를 USB로 연결합니다.
2. Thonny에서 인터프리터를 **MicroPython (Raspberry Pi Pico)**로 선택합니다.
3. [main.py](main.py)를 열고 **F5**로 실행합니다.
4. 하단 셸에서 `I2C:` 뒤의 목록을 읽습니다. `0x`가 붙은 값은 16진수입니다. `0x77`과 10진수 119는 같은 주소입니다.

```python
from machine import I2C, Pin

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
addresses = i2c.scan()
print("I2C:", [hex(address) for address in addresses])
```

![Pico가 주소를 보내고 응답을 목록에 담는 흐름](scan-flow.png)

## 셸 출력 예시

| 출력 예시 | 읽는 방법 |
| --- | --- |
| `I2C: ['0x77']` | 기본 설정의 #2651에서 예상하는 주소입니다. |
| `I2C: ['0x76']` | 주소 설정이 달라진 BMP280에서 가능한 주소입니다. 이번 실습에선 보드 설정을 바꾸지 않습니다. |
| `I2C: []` | 응답한 주소가 없습니다. 전원을 빼고 VIN/GND, SDI/SCK 연결과 점퍼 접촉을 확인한 뒤 다시 실행합니다. |

다른 주소가 나오면 I2C에 연결한 장치와 모듈의 모델을 먼저 확인하세요. 오류 메시지가 나오면 셸의 오류 내용을 읽고, 보드·인터프리터·포트와 배선을 확인합니다. 예를 들어 `OSError`가 나면 USB를 뺀 뒤 SDA/SCL의 오배선, 단락, 풀업 조건을 확인할 수 있습니다.

`scan()`은 7비트 주소 `0x08`~`0x77`을 조회하고 응답한 주소를 반환합니다. 주소만으로는 장치 모델, 측정값, 같은 주소에 응답한 장치 수를 판별할 수 없습니다. 정상 인식 뒤에 해당 센서용 코드로 값을 읽어 확인합니다.

## 검증 범위

핀과 전원 조건은 공식 핀 배치와 모듈 문서로 대조했습니다. [verify.py](verify.py)는 PC Python에서 `main.py`의 I2C 초기화 인수와 합성 응답 네 가지의 셸 출력 형식을 검사합니다. 실제 Pico·BMP280에 배선한 전기 신호와 실물 실행은 확인하지 않았습니다.

문서와 사진의 자세한 출처는 [sources.md](sources.md)에 있습니다. Pico 사진은 Raspberry Pi Ltd의 공식 문서 Figure 1에서 잘라 사용했습니다([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)). BMP280 사진은 Kattni Rembor의 [Adafruit Learning System 사진](https://learn.adafruit.com/assets/93022)입니다([CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)).
