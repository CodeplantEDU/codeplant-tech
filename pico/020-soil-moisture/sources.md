# 자료 출처

- SEN0193의 작동 전압 3.3~5.5 V, 출력 0~3.0 V, PH2.0-3P 규격. [DFRobot 제품 문서](https://wiki.dfrobot.com/sen0193)
- 정전용량 방식, 프로브의 물 접촉 제한, 케이블의 빨강 VCC·검정 GND·노랑 Signal 구분. [DFRobot 센서 원리](https://wiki.dfrobot.com/sen0193/docs/18035) · [DFRobot 배선과 보정 예제](https://wiki.dfrobot.com/sen0193/docs/18037)
- 1세대 Pico의 GP26(ADC0)·AGND·3V3(OUT) 물리 핀. [Raspberry Pi 공식 핀 배치도](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)
- RP2에서 GP26 ADC 읽기, `read_u16()`의 반환 범위. [MicroPython RP2 ADC](https://docs.micropython.org/en/latest/rp2/quickref.html#adc-analog-to-digital-conversion) · [Pico용 펌웨어](https://micropython.org/download/RPI_PICO/)
- Pico와 Thonny에서 MicroPython 시작하기, 프로그램 실행. [Raspberry Pi Pico 시작 안내](https://projects.raspberrypi.org/en/projects/getting-started-with-the-pico) · [Thonny](https://thonny.org/)
- 표지의 `pico-photo.png`는 Raspberry Pi Ltd의 공식 사진에서 1세대 Pico만 잘라낸 이미지입니다. 사진 부분의 사용 조건은 CC BY-SA 4.0입니다. [Pico 제품 문서](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico) · [문서 라이선스](https://www.raspberrypi.com/licensing/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- `sen0193-photo.jpg`는 Kootanoor Sheshadrivasan 외 연구진의 SEN0193 실물 사진에서 그림 1c의 센서 기판을 잘라 회전해 사용했습니다. [Sensors 25(22), 6907, 그림 1](https://doi.org/10.3390/s25226907) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- 센서 도식과 배선도는 CODEPLANT가 공식 자료를 바탕으로 그렸습니다. 삽입 한계와 흙 높이는 [DFRobot 공식 삽입 그림](https://wiki.dfrobot.com/sen0193/docs/18037)을 참고했습니다.
- [Raspberry Pi 공식 Python SDK 4.1절, 그림 5](https://datasheets.raspberrypi.com/pico/sdk/pico_python_sdk.pdf#page=32)에 Thonny 인터프리터 선택 화면이 있습니다.
