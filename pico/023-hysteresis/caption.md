[CODEPLANT TECH | Pico 23] 임계값과 히스테리시스

가변저항을 돌려 Pico 내장 LED가 켜지는 점과 꺼지는 점을 비교해 보세요.

실습에서는 ADC 값이 36,000 이상이면 켜고, 30,000 이하면 꺼요. 그 사이에서는 이전 상태를 유지해요. 같은 33,000에서도 그 전에 어디까지 돌렸는지에 따라 LED가 켜져 있거나 꺼져 있어요.

Pico 1(RP2040)과 10 kΩ 가변저항을 사용해요. 와이퍼는 GP26(31번 핀)에 연결하고, 전원은 3V3(OUT)을 사용해요. GP26에 VBUS(5 V)를 연결하지 마세요. 카드의 값은 실습 예시예요.

전체 코드와 연결 방법
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/023-hysteresis

표지의 Pico 사진: Raspberry Pi Ltd, 공식 문서 Figure 1 중 Pico 부분을 잘라 사용 · CC BY-SA 4.0
https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico
https://creativecommons.org/licenses/by-sa/4.0/

#코드플랜트 #CODEPLANT #CODEPLANTTECH #라즈베리파이피코 #MicroPython #가변저항 #임계값 #히스테리시스 #피지컬컴퓨팅
