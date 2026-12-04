펄스 폭으로 위치를 명령하는 서보모터 · Raspberry Pi Pico MicroPython

Pico의 GP18(물리 24번)을 서보 SIG에 바로 연결합니다. 3.3V PWM 입력과 50Hz, 1400~1600µs 펄스를 지원하는 위치 제어형 서보를 쓰세요.

Pico는 USB로, 서보 VCC는 정격에 맞는 별도 DC 전원 +로 연결합니다. 서보 GND, 외부 전원 −, Pico GND(물리 23번)를 한데 연결하세요. 배선할 때는 두 전원을 모두 분리하세요.

혼에 부하를 달지 않고 COMPARE = False로 1500µs부터 시작하세요. 이상이 없으면 COMPARE = True로 바꿔 1400µs와 1600µs에서 위치를 비교해 보세요.

전체 코드와 배선도
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/005-servo-motor

#코드플랜트 #CODEPLANT #라즈베리파이피코 #MicroPython #서보모터 #PWM
