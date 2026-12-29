# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab6_part3.py
#
# DESCRIPTION
#    This code provides ... <== FINISH ADDING DESCRIPTION OF WHAT THE CODE DOES
#
# *****************************************************************************
import RPi.GPIO as GPIO
import time

#---------------------------------------------------
# Constants to be used in program
#---------------------------------------------------
# GPIO number based on BCM GPIO numbering scheme
BUTTON_INPUT        = 18
LED_OUTPUT          = 25

# constants for delays
READ_DELAY_200MS    = 0.2
READ_DELAY1SEC      = 1
READ_DELAY_500MS    = .5
READ_DELAY_100MS    = 2

# HIGH, LOW Constants
LED_ON              = GPIO.HIGH
LED_OFF             = GPIO.LOW

# Odd or Even Number Constants
EVEN_NUMBER         = 1
ODD_NUMBER          = 0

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
#   none
# -----------------------------------------------------------------------------
def setup_gpio():
    # use BCM GPIO numbering scheme
    GPIO.setmode(GPIO.BCM)

    # set buttonPin to PULL UP INPUT mode
    GPIO.setup(BUTTON_INPUT, GPIO.IN, pull_up_down=GPIO.PUD_UP)

    # set ledPin to PULL UP INPUT mode
    GPIO.setup(LED_OUTPUT, GPIO.OUT, initial=LED_OFF)

    GPIO.add_event_detect(BUTTON_INPUT, GPIO.FALLING , callback=button_ISR_callback, bouncetime=READ_DELAY_100MS)

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function determines what state to drive from the pins 
#   to the LED using the GPIO library. 
#
# INPUT PARAMETERS:
#   pin_number
#   state  
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def set_led_state(pin_number, state):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------

  GPIO.output(pin_number, state)

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function determines what state to drive from the pins 
#   to the LED using the GPIO library. 
#
# INPUT PARAMETERS:
#   pin_number
#   state  
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def button_ISR_callback(BUTTON_INPUT):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  if not hasattr(button_ISR_callback, "counter"):
    button_ISR_callback.counter = 0
 
  button_ISR_callback.counter += 1

  print(f"Button has been pressed {button_ISR_callback.counter} times.")

  if button_ISR_callback.counter % 2 != EVEN_NUMBER:
        print("LED turned on")
        set_led_state(LED_OUTPUT, LED_ON)

  else:
    print("LED turned off")
    set_led_state(LED_OUTPUT, LED_OFF)

 

  # -----------------------------------------------------------------------------
# DESCRIPTION
#   This function determines what state to drive from the pins 
#   to the LED using the GPIO library. 
#
# INPUT PARAMETERS:
#   pin_number
#   state  
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def loop():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  button_press_counter = 0
  
  while True: 
   pass

#---------------------------------------------------------------------
#  main() function
#---------------------------------------------------------------------
def main ():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  
 
  print("Your button has been setup")
  print("Press to see a response")
  print()
  
  try:
    setup_gpio()
    loop()
    

  except KeyboardInterrupt:
    print()
    print("CTRL-c detected.")
    print()
  finally:
    GPIO.cleanup()
    print("GPIO Port have been cleaned up.")
    print()
    print("******************Program Over*******************")
    print()

        

# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()
