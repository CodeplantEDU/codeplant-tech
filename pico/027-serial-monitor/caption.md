Pico 27｜시리얼 모니터로 오류 찾기

Pico 1을 USB 데이터 케이블로 연결하고 Thonny 아래의 Shell을 열어요. 제공된 main.py를 실행하면 START와 LOG가 한 번씩 차례로 출력됩니다.

5줄의 led.value(1)을 ledd.value(1)로 바꿔 실행하면 START 다음에 NameError가 표시돼요. 오류 메시지의 마지막 줄에서 이름을 확인하고, 그 위의 line 5에서 고칠 위치를 찾으세요. 철자를 led로 되돌린 뒤 저장하고 다시 실행해요.

카드의 Shell 출력은 예시입니다. GP25 내장 LED를 사용하며 외부 GPIO 배선은 없습니다.

예제 코드와 USB 연결도
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/027-serial-monitor

Pico 1 사진 © Raspberry Pi Ltd · CC BY-SA 4.0
https://creativecommons.org/licenses/by-sa/4.0/

#CODEPLANT #CODEPLANTTECH #RaspberryPiPico #MicroPython #Thonny
