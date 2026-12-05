Pico 24편 · 공통 GND가 필요한 이유

Pico에 푸시버튼을 연결해 Thonny 셸의 숫자를 읽어요. 버튼을 떼면 1, 누르면 0이 나옵니다. USB를 뺀 상태에서 버튼의 GND 선 한쪽만 떼고, USB를 다시 연결해 눌렀을 때의 값을 비교해 보세요. GND 선을 다시 이으면 눌렀을 때 0을 읽을 수 있어요.

Pico는 USB로만 전원을 공급하고 GP14에는 5 V를 연결하지 마세요.

전체 코드와 연결 방법
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/024-common-ground

#코드플랜트 #CODEPLANT #코딩교육 #라즈베리파이피코 #MicroPython #공통GND
표지 Pico 사진 · Raspberry Pi Ltd · CC BY-SA 4.0 · Figure 1에서 잘라 사용했습니다. 출처는 위 저장소 README에서 확인할 수 있어요.
