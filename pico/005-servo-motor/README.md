# 05 · 펄스 폭으로 위치를 명령하는 서보모터

Raspberry Pi Pico(RP2040)의 GP18에서 3.3V PWM을 보내 위치 제어형 서보를 움직입니다. 50Hz를 유지한 채 펄스 폭을 바꾸고 혼(축에 끼우는 팔)이 멈추는 위치를 비교합니다.

## 준비물과 서보 선택

- Raspberry Pi Pico(RP2040), USB 데이터 케이블, Thonny, 점퍼선과 전원 연결 단자
- **3.3V PWM 입력, 50Hz(주기 20ms), 펄스 폭 1400~1600µs를 허용하는 위치 제어형 서보**
- 서보의 정격 전압을 공급하고 구동 전류를 감당하는 별도 DC 전원. 서보의 사양과 핀표에서 전압·전류·극성을 확인하세요. 5V 허용이 확인된 모델에는 별도 5V 전원을 쓸 수 있습니다.

연속 회전형은 펄스 폭에 따라 회전 속도와 방향이 바뀝니다. 이 위치 비교 실습에는 위치 제어형을 사용합니다. TowerPro SG90 Digital의 공식 페이지에는 전원 사양과 외부 급전 안내가 있지만 3.3V 입력과 이 실습의 펄스 폭 호환 조건은 명시되어 있지 않습니다. 사용하려는 모델의 해당 조건을 제조사 자료로 확인한 뒤 연결하세요. [TowerPro SG90 Digital](https://towerpro.com.tw/product/sg90-7/)

## 서보 3선 직결

두 전원을 분리한 상태에서 연결하세요. **Pico는 USB로 켜고, 서보에는 별도 DC 전원을 공급합니다.** 외부 전원 +를 Pico의 GPIO·3V3·VSYS·VBUS에 연결하지 마세요.

| 서보 선 | 연결 대상 | 역할 |
| --- | --- | --- |
| SIG (PWM) | Pico GP18(물리 **24번**) | 3.3V PWM 신호 |
| VCC (V+) | 서보 정격에 맞는 외부 DC **+** | 서보 전력 |
| GND | Pico GND(물리 **23번**)와 외부 DC **−** | 세 장치가 공유하는 신호 기준 |

![Pico GP18과 서보 SIG 직결, 서보 VCC만 외부 전원 양극, 서보와 Pico 및 외부 전원 공통 GND](circuit.png)

USB 단자가 위에 오게 Pico를 놓으면 물리 24번과 23번은 오른쪽 줄 아래쪽에서 서로 이웃합니다. 그림의 서보 단자 배치는 기능을 나타냅니다. 선 색과 커넥터 순서는 사용 중인 제품의 핀표를 따르세요. [Raspberry Pi Pico 공식 핀맵](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)

[편집용 배선도 HTML](circuit_preview.html) · [배선 연결 정보 JSON](diagram.json)

## 펄스 폭, 주기, 듀티비

PWM은 높은 전압(HIGH)과 낮은 전압(LOW)을 반복하는 신호입니다. 이 실습에서는 20ms마다 신호를 반복하며 HIGH 시간만 바꿉니다. 50Hz는 펄스의 초당 반복 횟수입니다.

![20ms 주기와 1400, 1500, 1600µs의 계산 파형](pulse-wave.png)

| 명령 펄스 폭 | `duty_ns()` 인자 | 주기 20ms 기준 듀티비 |
| --- | ---: | ---: |
| 1400µs | 1,400,000ns | 7% |
| 1500µs | 1,500,000ns | 7.5% |
| 1600µs | 1,600,000ns | 8% |

듀티비는 한 주기에서 HIGH 시간의 비율입니다. 1ms는 1,000µs, 1µs는 1,000ns입니다. 파형은 위 값으로 계산했습니다. 실제 축 위치는 제품과 혼의 장착 방향에 따라 달라집니다. 1500µs는 이 실습의 시작 명령입니다. [MicroPython v1.29.0 PWM](https://docs.micropython.org/en/v1.29.0/library/machine.PWM.html) · [파형 HTML](circuit_preview_control.html)

## 실행 순서

1. [Pico용 MicroPython v1.29.0 펌웨어](https://micropython.org/download/RPI_PICO/)를 설치합니다. BOOTSEL을 누른 채 USB를 연결하고 RPI-RP2 드라이브에 UF2를 복사하는 방식입니다. [Thonny](https://thonny.org/)에서 도구 → 옵션 → 인터프리터를 열고 **MicroPython (Raspberry Pi Pico)**와 연결 포트를 선택합니다.
2. USB와 서보 전원을 분리한 상태에서 배선하고, 전원 극성과 공통 GND를 확인합니다. 혼에 링크나 하중을 달지 말고 움직일 공간을 비워 둡니다.
3. Pico USB를 연결한 뒤 서보 외부 전원을 켭니다. Thonny에서 PC에 내려받은 [main.py](main.py)를 열고 `COMPARE = False` 상태에서 F5를 누릅니다. Pico에 자동 실행용 `main.py`를 저장하기 전에 Thonny에서 수동으로 시험하세요.
4. Shell에 아래 명령이 표시되면 혼의 위치를 관찰합니다. 심한 소음·막힘·발열이 있으면 즉시 서보 외부 전원을 끕니다. 정상 동작을 확인한 뒤 Ctrl+C로 멈추고 `COMPARE = True`로 바꿔 다시 실행합니다.
5. 마칠 때는 Ctrl+C를 눌러 PWM을 해제하고 서보 외부 전원과 Pico USB를 분리합니다. 배선과 혼 장착은 양쪽 전원을 분리한 뒤 바꾸세요.

예상 Shell 출력

```text
READY: GP18, 50 Hz
command_us = 1500 period_ms = 20
```

Shell에 표시되는 값은 코드가 내보낸 명령입니다. 서보의 도착 위치는 눈으로 확인하세요.

## 전체 코드

```python
"""GP18 -> SIG; power the servo separately and share GND.

Use a positional servo rated for 3.3 V PWM input, 50 Hz and 1400-1600 us.
Start unloaded at 1500 us with COMPARE = False.
"""
from machine import Pin, PWM
from time import sleep_ms

SERVO_PIN = 18
FREQUENCY_HZ = 50
CENTER_US = 1500
STEP_US = 100
HOLD_MS = 2000
COMPARE = False


def check_pulse(pulse_us):
    if not isinstance(pulse_us, int) or not 1400 <= pulse_us <= 1600:
        raise ValueError("pulse must be integer 1400..1600 us")
    return pulse_us


signal = None
servo = None
try:
    center = check_pulse(CENTER_US)
    if not isinstance(STEP_US, int) or not 0 <= STEP_US <= 100:
        raise ValueError("STEP_US must be integer 0..100")
    if not isinstance(HOLD_MS, int) or HOLD_MS < 2000:
        raise ValueError("HOLD_MS must be at least 2000")
    positions = (center,)
    if COMPARE:
        positions = (center, check_pulse(center - STEP_US),
                     center, check_pulse(center + STEP_US))
    signal = Pin(SERVO_PIN, Pin.OUT, value=0)
    servo = PWM(signal, freq=FREQUENCY_HZ, duty_ns=center * 1000)
    print("READY: GP18, 50 Hz")
    previous = None
    while True:
        for pulse_us in positions:
            servo.duty_ns(pulse_us * 1000)
            if pulse_us != previous:
                print("command_us =", pulse_us, "period_ms = 20")
                previous = pulse_us
            sleep_ms(HOLD_MS)
except KeyboardInterrupt:
    print("STOP: remove external servo power")
except (ValueError, OSError) as error:
    print("PWM_ERROR:", error)
finally:
    try:
        if servo is not None:
            servo.deinit()
    finally:
        if signal is not None:
            signal.init(Pin.OUT, value=0)
```

## 비교 실습

`COMPARE = True`에서는 1500 → 1400 → 1500 → 1600µs를 순서대로 반복합니다. `STEP_US = 50`으로 두 값의 차이를 줄이거나 `HOLD_MS = 3000`으로 관찰 시간을 늘려 보세요. 코드는 모든 명령을 정수 1400~1600µs로 제한하고, `STEP_US`는 정수 0~100, `HOLD_MS`는 정수 2000 이상을 받습니다. 제품의 허용 범위와 예제 범위를 모두 확인하세요.

| 명령 | 관찰한 방향과 정지 위치 | 떨림·소음 |
| --- | --- | --- |
| 1400µs | 직접 기록 | 직접 기록 |
| 1500µs | 직접 기록 | 직접 기록 |
| 1600µs | 직접 기록 | 직접 기록 |

`HOLD_MS`는 관찰에 쓰는 대기 시간입니다. 축의 각도와 이동 시간은 측정했을 때만 기록하세요.

## 증상별 점검

- 움직이지 않으면 두 전원을 끄고 GP18과 SIG, 공통 GND, 외부 전원 연결과 서보의 3.3V PWM 호환 조건을 확인하세요.
- Pico가 리셋되거나 서보가 떨리면 서보 전원의 분리 상태, 전류 용량과 배선 접촉을 확인하세요.
- 계속 회전하면 제품이 위치 제어형인지 확인하세요.
- `PWM_ERROR`가 나오면 Pico용 MicroPython과 `duty_ns()` 지원 여부, 지정한 펄스 범위를 확인하세요.

## 그림과 검증 범위

배선도와 표지 부품 도식은 CODEPLANT에서 제작했습니다. Pico 도식의 핀 위치는 Raspberry Pi 공식 핀맵을 따릅니다. 파형은 CODEPLANT의 계산 도식입니다.

`python verify.py`는 PC에서 GPIO/PWM 대체 객체로 명령과 정리 동작을 검사합니다. 실물 구동, 오실로스코프 측정과 회로 시뮬레이터 실행은 수행하지 않았습니다.
