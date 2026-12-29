# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab7_part2.py
#
# DESCRIPTION
#    This code provides ... <== FINISH ADDING DESCRIPTION OF WHAT THE CODE DOES
#
# *****************************************************************************
import RPi.GPIO as GPIO
import time
import random

#---------------------------------------------------
# Constants to be used in program
#---------------------------------------------------
# GPIO number based on BCM GPIO numbering scheme
LED_OUTPUT          = 18
RED_LED_OUTPUT 	    = 25
GRN_LED_OUTPUT	    = 24
BLU_LED_OUTPUT      = 23

# constants for delays
READ_DELAY_200MS    = 0.2
READ_DELAY1SEC      = 1
READ_DELAY_500MS     = .5

# HIGH, LOW Constants
LED_ON              = GPIO.HIGH
LED_OFF             = GPIO.LOW
INC_RATE            = 1
DEC_RATE            = -1

# Odd or Even Number Constants
EVEN_NUMBER         = 1
ODD_NUMBER          = 0

# PWM Constants
FREQUENCY = 500
DUTY_CYCLE = 0
START_CYCLE = 0
END_CYCLE = 100
CYCLE_DELAY = 0.01
TURNAROUND_TIME = 0.5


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
    GPIO.setup(RED_LED_OUTPUT, GPIO.OUT, initial=LED_OFF)
    GPIO.setup(GRN_LED_OUTPUT, GPIO.OUT, initial=LED_OFF)
    GPIO.setup(BLU_LED_OUTPUT, GPIO.OUT, initial=LED_OFF)

    # set pwm
    #pwm = GPIO.PWM(LED_OUTPUT, FREQUENCY)
    red_pwm = GPIO.PWM(RED_LED_OUTPUT, FREQUENCY)
    grn_pwm = GPIO.PWM(GRN_LED_OUTPUT, FREQUENCY)
    blu_pwm = GPIO.PWM(BLU_LED_OUTPUT, FREQUENCY)
	
    return red_pwm, grn_pwm, blu_pwm

    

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
def loop(red_pwm, grn_pwm, blu_pwm):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  red_duty_cycle = 0
  grn_duty_cycle = 0
  blu_duty_cycle = 0

  while True:
    red_duty_cycle = random.randint(START_CYCLE, END_CYCLE)
    grn_duty_cycle = random.randint(START_CYCLE, END_CYCLE)
    blu_duty_cycle = random.randint(START_CYCLE, END_CYCLE)

    red_pwm.ChangeDutyCycle(red_duty_cycle)
    grn_pwm.ChangeDutyCycle(grn_duty_cycle)
    blu_pwm.ChangeDutyCycle(blu_duty_cycle)

    time.sleep(TURNAROUND_TIME)


#---------------------------------------------------------------------
#  main() function
#---------------------------------------------------------------------
def main ():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  
 
  print("LED connected to pin 18 will Breath")
  print()
  
  try:
    red_pwm, grn_pwm, blu_pwm = setup_gpio()
    red_pwm.start(DUTY_CYCLE)
    grn_pwm.start(DUTY_CYCLE)
    blu_pwm.start(DUTY_CYCLE)
    loop(red_pwm, blu_pwm, grn_pwm)

  except KeyboardInterrupt:
    print()
    print("CTRL-c detected.")
    print()
  finally:
    red_pwm.stop()
    blu_pwm.stop()
    grn_pwm.stop()
    GPIO.cleanup()

    print("GPIO Port have been cleaned up.")
    print()
    print("******************Program Over*******************")
    print()

        

# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()
