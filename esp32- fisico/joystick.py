from machine import Pin, ADC, PWM
from time import sleep

pot_01 = ADC(Pin(2))
pot_02 = ADC(Pin(4))

pot_01.atten(ADC.ATTN_11DB)
pot_01.width(ADC.WIDTH_10BIT)
pot_02.atten(ADC.ATTN_11DB)
pot_02.width(ADC.WIDTH_10BIT)
servo_01 = PWM(Pin(19,Pin.OUT), 50)


while True:
    
    sleep(0.1)
    estado_pot_01 = pot_01.read()
    novo_valor01 = (estado_pot_01 - 0) * (126 - 25) /(1023 - 0) + 25
    print(pot_01.read())
    print(novo_valor01)
    servo_01.duty(int(novo_valor01))
    sleep(0.1)
    