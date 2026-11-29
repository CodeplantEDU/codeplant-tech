18 · 로드셀의 작은 변화를 무게 숫자로 읽기 · Raspberry Pi Pico

TAL220B 로드셀에 힘이 가해지면 전압 차이가 달라집니다. HX711에서 받은 원시값으로 빈 판의 영점을 맞추고, 질량이 확인된 추로 g 값을 보정해 보세요. 추를 내린 다음 같은 위치에 다시 올려 Shell의 mass_g를 비교하세요.

USB를 빼고 외부 전원을 끈 뒤 SparkFun SEN-13879의 VDD는 Pico 3V3 OUT, VCC는 외부 5 V, DAT는 GP16, CLK는 GP19에 연결하세요. 두 전원의 GND를 함께 연결하고 Pico에 외부 5 V를 넣지 마세요. 받침판과 추를 포함한 총하중은 5 kg 이내로 유지하세요.

전체 코드와 연결 방법은 아래 GitHub 주소에서 확인하세요.
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/018-hx711

사진은 MicroPython Pico 배포 페이지와 SparkFun SEN-13879·TAL220B 제품 페이지에서 가져왔습니다. 사진 크기를 조정하고 SparkFun 사진 두 장을 나란히 배치했습니다. 원권리자의 사용 조건을 따릅니다.

#코드플랜트 #CODEPLANT #RaspberryPiPico #RP2040 #MicroPython #HX711 #로드셀 #센서실습