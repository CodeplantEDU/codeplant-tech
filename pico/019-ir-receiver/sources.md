# 기술 근거와 사진 출처

- Vishay TSOP38238의 전원 범위, 출력과 핀 순서, 전원 필터 조건. [TSOP382 데이터시트, 1~3쪽](https://www.vishay.com/docs/82491/tsop382.pdf)
- NEC의 적외선 묶음, 펄스 간격과 반복 신호. [Vishay Data Formats, 1쪽 및 NEC 절](https://www.vishay.com/docs/80071/dataform.pdf)
- Pico의 GP16·GND·3V3(OUT) 물리 핀. [Raspberry Pi Pico 공식 핀 배치도](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)
- Pico용 UF2와 MicroPython RP2 핀·타이머 설정. [Pico 펌웨어](https://micropython.org/download/RPI_PICO/), [MicroPython RP2 타이머와 GPIO](https://docs.micropython.org/en/latest/rp2/quickref.html#timers)
- `NEC_8`의 에지 처리, 명령 확인과 반복 코드. 동봉 파일은 지정 커밋의 원문이며 MIT 고지를 포함합니다. [Peter Hinch 드라이버 소스](https://github.com/peterhinch/micropython_ir/tree/014231c2cb0358694bc9c713e87ce28655a24462), [동봉 MIT 라이선스](lib/ir_rx/LICENSE)
- `pico-photo.png`는 Raspberry Pi Ltd의 Pico 1세대 보드 사진에서 왼쪽 Pico 부분을 잘라 사용했습니다. 사진 부분의 라이선스는 CC BY-SA 4.0입니다. [Raspberry Pi 제품 문서](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico), [문서 사용 조건](https://www.raspberrypi.com/licensing/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- `ir-receiver-photo.jpg`는 Erin St Blaine의 사진에서 3핀 IR 수신기 부분을 잘라 회전한 참고 사진입니다. 사진이 실린 Adafruit 실습에서 권장한 제품은 TSOP38238(제품 157)입니다. 다리 순서는 Vishay 데이터시트를 기준으로 합니다. [Adafruit Learning System 사진과 라이선스](https://learn.adafruit.com/assets/134882), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), [사진이 실린 실습](https://learn.adafruit.com/adafruit-sparkle-motion/ir-remote-setup#adding-a-wired-ir-sensor), [Adafruit TSOP38238 제품 157](https://www.adafruit.com/product/157)
- 배선도와 시간 그림은 CODEPLANT가 해당 문서를 바탕으로 작성했습니다. PNG와 함께 HTML 안의 편집 가능한 SVG를 제공합니다.
