CODEPLANT TECH | Pico 19편 · 리모컨 신호를 읽는 적외선 수신기

리모컨의 버튼 두 개를 짧게 눌러 Thonny Shell의 ADDR과 CMD를 비교해 보세요. 같은 버튼을 길게 누르면 리모컨에 따라 REPEAT 또는 같은 ADDR·CMD가 다시 표시될 수 있어요.

Vishay TSOP38238과 표준 NEC(8비트 주소) 리모컨을 사용합니다. USB를 뺀 뒤 OUT은 GP16, GND는 Pico GND, VS는 3V3(OUT)에 연결하세요. VBUS(5V)를 쓰지 마세요.

전체 코드와 연결 안내
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/019-ir-receiver

사진 | Raspberry Pi Ltd(왼쪽 Pico만 잘라냄, CC BY-SA 4.0) · Erin St Blaine / Adafruit Learning System(TSOP38238 수신기 사진, 잘라냄·회전, CC BY 3.0). 원본과 라이선스 링크는 GitHub의 출처 문서에 있습니다.

#CODEPLANT #코드플랜트 #라즈베리파이피코 #MicroPython #적외선수신기 #코딩교육