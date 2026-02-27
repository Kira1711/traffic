import RPi.GPIO as GPIO
import time

LED_PINS = [4, 17, 27, 22, 5, 6, 13, 19]  

GPIO.setmode(GPIO.BCM)  
GPIO.setup(LED_PINS, GPIO.OUT)  

def all_leds_on():
    """Turn ON all LEDs."""
    for pin in LED_PINS:
        GPIO.output(pin, GPIO.HIGH)

def single_led_off():
    """Turn off one LED at a time while keeping others ON."""
    try:
        while True:
            for pin in LED_PINS:
                GPIO.output(pin, GPIO.LOW)  
                time.sleep(1)  
                GPIO.output(pin, GPIO.HIGH)  

    except KeyboardInterrupt:
        print("Traffic signal simulation stopped.")
        GPIO.cleanup()  


if __name__ == "__main__":
    all_leds_on()  
    print("Starting Traffic Signal Control...")
    single_led_off()

