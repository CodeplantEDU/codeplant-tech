Pico 26편 · 3.3V와 5V를 구분하기

USB 전원 핀 VBUS는 약 5 V이고, 3V3(OUT)은 3.3 V 전원 출력이에요. Pico GPIO와 ADC에는 5 V를 바로 연결하지 마세요.

USB VBUS를 저항 두 개로 나눠 GP26에서 읽어 보세요. USB를 빼고 배선한 뒤, GP26에 연결하기 전에 멀티미터로 중간점 전압을 확인해요.

연결표와 전체 코드
https://github.com/CodeplantEDU/codeplant-tech/tree/main/pico/026-voltage-levels

#코드플랜트 #CODEPLANT #코딩교육 #라즈베리파이피코 #MicroPython #전압분배

표지 사진 · Raspberry Pi Ltd, CC BY-SA 4.0, Pico 공식 문서 Figure 1에서 잘라 사용. 출처와 사용 조건은 GitHub README에서 확인할 수 있어요.
