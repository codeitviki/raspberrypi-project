import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BOARD)

led_pin = 29   # physical pin where LED is connected

GPIO.setup(led_pin, GPIO.OUT)

try:
    while True:
        GPIO.output(led_pin, GPIO.HIGH)  # LED ON
        time.sleep(1)
        
        GPIO.output(led_pin, GPIO.LOW)   # LED OFF
        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()
