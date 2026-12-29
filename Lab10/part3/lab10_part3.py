# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab10_part2.py
#
# DESCRIPTION
#    This code provides 
# 
#
# *****************************************************************************

from bottle import route, run, template
from datetime import datetime
import RPi.GPIO as GPIO
import time

BUTTON_PIN      = 18

RED_LED_PIN     = 23
GRN_LED_PIN     = 24
BLU_LED_PIN     = 25

LED_ON          = GPIO.HIGH
LED_OFF         = GPIO.LOW

LED_PINS        = [RED_LED_PIN, GRN_LED_PIN, BLU_LED_PIN] 
LED_STRINGS     = ["Red LED", "Green LED", "Blue LED"]
BUTTON_COLOR    = ["Tomato", "Green", "DodgerBlue"]


LED_INIT_CMD    = 0
LED_UPDATE_CMD  = 1
NUM_OF_LEDS     = 3
BUTTON_GAP      = " "

# constants for delays
READ_DELAY_200MS    = 0.2

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function setup the RPi GPIO pins using the GPIO library. 
#
# INPUT PARAMETERS:
#   none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   servo_pwm
# -----------------------------------------------------------------------------
def setup_gpio():
    # use BCM GPIO numbering scheme
    GPIO.setmode(GPIO.BCM)

    # set motorPin to OUTPUT mode
    GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    GPIO.setup(RED_LED_PIN, GPIO.OUT, initial=LED_OFF)
    GPIO.setup(GRN_LED_PIN, GPIO.OUT, initial=LED_OFF)
    GPIO.setup(BLU_LED_PIN, GPIO.OUT, initial=LED_OFF)


@route('/')
@route('/<led>')
def process_request(led="n"):
    # Local Variables
    led_num = 0
    response = ""
    
    # response - ""determine if a button was pressed
    if led == "favicon.ico":
        return 
    elif (led != "n"):
        print()
        print(f"LED button {led} pressed")

        # convert led button number to an integer
        led_num = int(led)
        

        #  LED_UPDATE_CMD the LED based on the number
        update_leds(LED_UPDATE_CMD, led_num)

    
    else: 
        print()
        print(f'Default call. No LED button pressed')


    # build HTML string
    response = "<script>"
    response += "function changed(led)"
    response += "{"
    response += " window.location.href='/' + led"
    response += "}"
    response += "</script>"

    response += '<h1>CPT-210: GPIO Control</h1>'
    response += '<h2>Button=' + switch_status() + '</h2>'
    response += '<input type="button" onclick="changed('+\
                str(NUM_OF_LEDS)+')" value="Read Switch">'
    response += '<h2>LEDs</h2>'
    response += html_for_led(0)
    response += html_for_led(1)
    response += html_for_led(2)


    return response
    
def update_leds(command, led_num):
    # This function creates a "static-like" variable to keep track of the
    # current state of the LEDs. If variale has not been initialized then
    # we need creae a list and initialize the LED state to off
    # return
    if not hasattr(update_leds, "status"):
        update_leds.status = []
        for idx in range(NUM_OF_LEDS):
            
            update_leds.status.append(LED_OFF)
            

    if(command == LED_INIT_CMD):
        for idx in range(NUM_OF_LEDS):
            update_leds.status[idx] = LED_OFF
            GPIO.output(LED_PINS[idx], update_leds.status[led_num])
    elif (command == LED_UPDATE_CMD):
        if (led_num < NUM_OF_LEDS):
            print(len(update_leds.status))
            update_leds.status[led_num] = not update_leds.status[led_num]
            # update_leds.status[idx] = LED_ON
            GPIO.output(LED_PINS[led_num], update_leds.status[led_num])
        else:
            print(f"Invalid LED NUM received (led_num={led_num})")
    else:
        print(f'Invalid command received (command={command})')
    
def html_for_led(led_num):
    # Variables local to this function
    led_num_string  = ""
    result          = ""

    # convert led_num to a string
    led_num_string = str(led_num)

    # build html code for each LED
    result = "<input type='button' style='background-color:"\
                + BUTTON_COLOR[led_num] + "' onClick='changed("\
                + led_num_string + ")' value='" + LED_STRINGS[led_num] + "'/>"
    
    return result

def switch_status():

    button_state = GPIO.input(BUTTON_PIN)
    if button_state == GPIO.HIGH:
        
        return "not pressed"
    else:
        return "pressed"


#---------------------------------------------------------------------
#  main() function
#---------------------------------------------------------------------
def main ():
    #-------------------------------------
    # Variables local to this function
    #-------------------------------------
        
    # Opening Message
    print()
    print("************************** Program is Running ************************")
    print()

    try:
        setup_gpio()

        # starts the web serving processsing on port 80
        run(host='0.0.0.0', port=8080)
        
    except Exception as Error:
        #  An unknown exception was detected, so print the error but message
        print(f'Unexpected error detected: {Error}')
    
    finally:
        print()
        print("************************** Program Terminated ************************")
        print()


# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()