# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab6_part2.py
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
LED_OUTPUT          = 18

# constants for delays
READ_DELAY_200MS    = 0.2
READ_DELAY1SEC      = 1
READ_DELAY_500MS     = .5

# HIGH, LOW Constants
LED_ON              = GPIO.HIGH
LED_OFF             = GPIO.LOW

# Odd or Even Number Constants
EVEN_NUMBER         = 1
ODD_NUMBER          = 0

# PWM Constants
FREQUENCY = 10
DUTY_CYCLE = 10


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

    # set ledPin to PULL UP INPUT mode
    GPIO.setup(LED_OUTPUT, GPIO.OUT, initial=LED_OFF)

    # set pwm
    pwm = GPIO.PWM(LED_OUTPUT, FREQUENCY)

    return pwm

    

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
def loop():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  button_press_count = 0
  pwm = setup_gpio()
  pwm.start(DUTY_CYCLE)


  while True:
    if DUTY_CYCLE <= 100:
      DUTY_CYCLE =- 1

    if DUTY_CYCLE >= 0:
      DUTY_CYCLE =+ 1  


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