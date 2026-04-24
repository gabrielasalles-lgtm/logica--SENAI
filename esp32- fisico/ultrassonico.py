import machine
from machine import Pin
from hcsr04 import HCSR04
from time import sleep

led_01 = Pin(2, Pin.OUT)
led_02 = Pin(4, Pin.OUT)
TRIG = Pin(19)
ECHO = Pin(5)
ultrassonico = HCSR04(trigger_pin=TRIG, echo_pin=ECHO)

freq = 0

while True:
    var_cm = ultrassonico.distance_cm()
    sleep(0.1)

    if var_cm > 300 and var_cm < 400:
            led_01.value(1)
            sleep(0.2)
            led_01.value(0)
            sleep(0.2)

    elif var_cm > 200 and var_cm <=299:
            led_01.value(1)
            sleep(0.5)
            led_01.value(0)
            sleep(0.5)

    elif var_cm > 130 and var_cm <=199:
            led_01.value(1)
            sleep(0.7)
            led_01.value(0)
            sleep(0.7)
            
    elif var_cm > 50 and var_cm <=130:
            led_02.value(1)
            sleep(0.9)
            led_02.value(0)
            sleep(0.9)

    elif var_cm < 50:
            led_02.value(1)
            sleep(0.01)
            led_02.value(0)
            sleep(0.01)

       
    print(var_cm)
