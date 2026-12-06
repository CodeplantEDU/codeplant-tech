Pico 25편 · I2C 주소 확인하기

Thonny에서 I2C 스캔을 실행해 BMP280이 응답하는 주소를 찾아요. 기본 설정의 Adafruit #2651에서 예상하는 주소는 0x77이에요. []가 나오면 USB를 빼고 전원, GND, SDA, SCL 배선을 다시 확인해요.

Pico의 3V3(OUT)으로 모듈에 전원을 공급해요. Pico GPIO에는 5 V를 연결하지 마세요.

전체 코드와 연결 방법
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/025-i2c-address

#코드플랜트 #CODEPLANT #코딩교육 #라즈베리파이피코 #MicroPython #I2C #BMP280

표지 사진 · Pico: Raspberry Pi Ltd, CC BY-SA 4.0, Figure 1에서 잘라 사용. BMP280: Kattni Rembor, Adafruit Learning System, CC BY-SA 3.0. 출처는 GitHub README에서 확인할 수 있어요.
