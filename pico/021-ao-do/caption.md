조도 모듈 하나에서 AO와 DO를 함께 읽어 봐요.

손전등을 가까이했다 멀리하면 AO 숫자가 어떻게 변하나요? DO는 모듈에서 정한 밝기 기준을 넘나들 때 0과 1 사이에서 바뀌어요. 광원을 고정하고 조절 나사를 조금 돌려 DO가 바뀌는 지점도 찾아보세요.

SunFounder ST0250 예제는 Raspberry Pi Pico의 3V3(OUT)을 사용해요. USB를 빼고 VCC·GND·AO·DO를 확인한 뒤 연결하세요.

전체 코드와 배선
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/021-ao-do

Pico 사진 · Raspberry Pi Ltd · CC BY-SA 4.0 · 1세대 Pico 부분 발췌
https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico
https://creativecommons.org/licenses/by-sa/4.0/
센서 사양과 실물 사진 · SunFounder ST0250 데이터시트
https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6649/ST0250%20datasheet.pdf

#코드플랜트 #CODEPLANTTECH #라즈베리파이피코 #MicroPython #조도센서 #AO #DO #피지컬컴퓨팅