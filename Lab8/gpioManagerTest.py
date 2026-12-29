import gpio_manager as GPIO
import time

gpio = GPIO.GPIOManager()

MOTOR_PIN = 18
BUTTON_PIN = 23

def button_pressed_callback():
    print("Button was pressed on pin 23")

gpio = GPIO.GPIOManager()

gpio.add_input_pin(BUTTON_PIN, pull_resistor_state=GPIO.InternPullResistorState.PULLUP)

gpio.assign_callback(BUTTON_PIN, button_pressed_callback, trigger_edge=GPIO.TriggerEdge.FALLING)

while True:
    time.sleep(1)
    pass