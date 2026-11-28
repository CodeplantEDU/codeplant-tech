17 · 빛의 왕복으로 거리를 읽는 VL53L0X · Raspberry Pi Pico

센서가 물체에 보낸 빛이 돌아오는 시간으로 거리를 읽습니다. 큰 평평한 물체를 100·300·500 mm 거리에 놓고, 자로 잰 거리와 Thonny Shell의 숫자를 비교해 보세요.

USB를 뺀 뒤 Adafruit #3317의 VIN→Pico 3V3 OUT, GND→GND, SDA→GP4, SCL→GP5를 연결하세요. GPIO·SHDN(XSHUT)·QT 커넥터는 비워 두고 Pico 신호 핀에 5 V를 넣지 마세요. 센서 창을 가리거나 개조하지 마세요.

전체 코드와 연결 방법은 아래 GitHub 주소에서 확인하세요.
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/017-vl53l0x

사진은 MicroPython 공식 Pico 배포 페이지와 Adafruit #3317 제품 페이지에서 가져왔습니다. 표시 크기를 조정했으며 원권리자 사용 조건을 따릅니다.

#코드플랜트 #CODEPLANT #RaspberryPiPico #RP2040 #MicroPython #VL53L0X #ToF #거리센서 #코딩교육