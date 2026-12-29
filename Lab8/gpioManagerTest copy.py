import gpio_manager as GPIO
import time

gpio = GPIO.GPIOManager()

MOTOR_PIN = 18
BUTTON_PIN = 23

def setup_gpio():
 
    # Initialize the pins for a button and motor
    gpio.add_input_pin(BUTTON_PIN, pull_resistor_state=GPIO.InternPullResistorState.PULLUP)
    gpio.assign_callback(BUTTON_PIN, button_presed_callback, trigger_edge=GPIO.TriggerEdge.FALLING)
   
def button_presed_callback():
    print("Button was pressed on pin 23")
 
def destroy():
    gpio.cleanup()

def main():
    
    # Testing gpio_manager documentation for ease of use in gpio programming
    print("Press Button to see message")

    try:
        setup_gpio()

        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print()
        print("Control+C Detected")
        print("Terminating Program")
        print("------------------------")
        print()
    finally:
        destroy()



# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()