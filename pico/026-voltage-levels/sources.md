# 3.3V와 5V를 구분하기 · 출처

- [Raspberry Pi Pico 데이터시트](https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf) §2.1, §4.3, §4.4 · USB VBUS, 3.3 V 전원, ADC 기준 전압과 오차
- [Pico 공식 핀 배치](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf) · VBUS 40번, 3V3(OUT) 36번, ADC_VREF 35번, AGND 33번, GP26/ADC0 31번
- [RP2040 데이터시트](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) §4.9, §5.2 · ADC의 입력 범위, I/O 전원 조건과 핀 전압 규격
- [MicroPython v1.29.0 RP2 ADC](https://docs.micropython.org/en/v1.29.0/rp2/quickref.html#adc-analog-to-digital-conversion) · GP26과 읽기 예제
- [MicroPython machine.ADC](https://docs.micropython.org/en/v1.29.0/library/machine.ADC.html) · 아날로그 입력과 0–65535 스케일
- [Pico 1 펌웨어](https://micropython.org/download/RPI_PICO/) 및 [Thonny MicroPython 사용법](https://github.com/thonny/thonny/wiki/MicroPython) · 설치, 인터프리터, 셸 실행

표지 사진 `pico-photo.png`는 Raspberry Pi Ltd의 [Pico 공식 문서 Figure 1](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico)에 나온 왼쪽 첫 보드를 잘라 사용했습니다. 사진과 잘라낸 사진은 [Raspberry Pi 문서 사용 조건](https://www.raspberrypi.com/licensing/)에 따라 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)으로 제공됩니다.
