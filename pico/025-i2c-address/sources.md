# I2C 주소 확인하기 · 출처

- [Raspberry Pi Pico 공식 핀 배치](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf) · GP4/GP5의 I2C0 기능과 물리 6/7번, GND 8번, 3V3(OUT) 36번
- [MicroPython v1.29.0 RP2 빠른 참조](https://docs.micropython.org/en/v1.29.0/rp2/quickref.html#hardware-i2c-bus) · Pico의 I2C0 핀과 초기화
- [MicroPython v1.29.0 I2C](https://docs.micropython.org/en/v1.29.0/library/machine.I2C.html) · 7비트 주소, `scan()` 범위와 응답, SDA/SCL 풀업
- [Raspberry Pi Pico용 MicroPython](https://micropython.org/download/RPI_PICO/) · RP2040 Pico 펌웨어
- [Thonny MicroPython 안내](https://github.com/thonny/thonny/wiki/MicroPython) · 인터프리터와 셸에서 실행하는 방법
- [Adafruit BMP280 #2651](https://www.adafruit.com/product/2651) · 사용하는 센서 모듈
- [Adafruit BMP280 핀 설명](https://learn.adafruit.com/adafruit-bmp280-barometric-pressure-plus-temperature-sensor-breakout/pinouts) · VIN/GND, SDI→SDA, SCK→SCL
- [Adafruit BMP280 사용 안내](https://learn.adafruit.com/adafruit-bmp280-barometric-pressure-plus-temperature-sensor-breakout?view=all) · 모듈 기본 주소 `0x77`, I2C 회로
- [Adafruit BMP280 PCB 설계](https://github.com/adafruit/Adafruit-BMP280-Breakout-PCB) · STEMMA QT 보드의 I2C 풀업과 주소 설정
- [Bosch BMP280 데이터시트](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp280-ds001.pdf) · §5.2, 28쪽, SDO에 따른 7비트 주소 `0x76` 또는 `0x77`

## 표지 사진

- `pico-photo.png` · Raspberry Pi Ltd의 [Pico 1 공식 문서 Figure 1](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico)에서 왼쪽 첫 보드만 잘라 사용. [문서 사용 조건](https://www.raspberrypi.com/licensing/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- `bmp280-photo.jpg` · Kattni Rembor의 [Adafruit Learning System 공식 모듈 사진](https://learn.adafruit.com/assets/93022), 원본 이미지를 비율 유지해 배치. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
- 배선 그림은 [CODEPLANT TECH Pico 15편의 같은 모듈 배선 자료](https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/015-bmp280)를 바탕으로 주소 스캔 실습의 핀 이름과 전원 조건을 표시했습니다.
