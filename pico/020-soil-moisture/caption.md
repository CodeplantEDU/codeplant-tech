Pico로 SEN0193 토양 수분 센서의 값을 읽어 봐요.

같은 흙을 두 용기에 담고 한쪽에만 물을 섞어 보세요. 센서를 같은 깊이로 넣으세요. 값이 안정되면 용기마다 Thonny Shell의 raw 값을 세 번 이상 적어 비교해요. raw는 센서 전압을 읽은 숫자예요.

Pico의 3V3(OUT), AGND, GP26을 사용해요. USB를 빼고 배선한 뒤, 제조사 그림의 경고선 아래에 흙 표면이 오도록 꽂으세요. 상단 회로와 커넥터는 마르게 두세요.

전체 코드와 배선
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/020-soil-moisture

Pico 사진: Raspberry Pi Ltd · CC BY-SA 4.0 · 1세대 Pico 부분 발췌
https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#raspberry-pi-pico
https://creativecommons.org/licenses/by-sa/4.0/
센서 사진: Kootanoor Sheshadrivasan 외 · CC BY 4.0 · 그림 1c 일부 발췌 및 회전
https://doi.org/10.3390/s25226907
https://creativecommons.org/licenses/by/4.0/
센서 사양: https://wiki.dfrobot.com/sen0193
삽입 그림: https://wiki.dfrobot.com/sen0193/docs/18037#calibration

#코드플랜트 #CODEPLANTTECH #라즈베리파이피코 #Pico #MicroPython #토양수분센서 #SEN0193 #피지컬컴퓨팅