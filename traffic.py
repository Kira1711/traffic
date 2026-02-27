import RPi.GPIO as GPIO
import time

# Define GPIO Pins for 8 LEDs
LED_PINS = [4, 17, 27, 22, 5, 6, 13, 19]  

# Setup GPIO
GPIO.setmode(GPIO.BCM)  # Use Broadcom (BCM) numbering
GPIO.setup(LED_PINS, GPIO.OUT)  # Set all LED pins as output

def all_leds_on():
    """Turn ON all LEDs."""
    for pin in LED_PINS:
        GPIO.output(pin, GPIO.HIGH)

def single_led_off():
    """Turn off one LED at a time while keeping others ON."""
    try:
        while True:
            for pin in LED_PINS:
                GPIO.output(pin, GPIO.LOW)  # Turn OFF one LED
                time.sleep(1)  # 1-second delay
                GPIO.output(pin, GPIO.HIGH)  # Turn it back ON

    except KeyboardInterrupt:
        print("Traffic signal simulation stopped.")
        GPIO.cleanup()  # Reset GPIO settings

# Start the Traffic Signal Simulation
if __name__ == "__main__":
    all_leds_on()  # Initially turn ON all LEDs
    print("Starting Traffic Signal Control...")
    single_led_off()
