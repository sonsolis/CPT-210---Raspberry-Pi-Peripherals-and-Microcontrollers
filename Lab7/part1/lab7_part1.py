# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab7_part1.py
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
def loop(pwm):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------

  while True:

    print("Making LED brighter")
    for duty_cycle in range(START_CYCLE, END_CYCLE+1, +INC_RATE):
      pwm.ChangeDutyCycle(duty_cycle)
      time.sleep(CYCLE_DELAY)
    
    time.sleep(TURNAROUND_TIME)
    for duty_cycle in range(END_CYCLE, START_CYCLE, DEC_RATE):
      pwm.ChangeDutyCycle(duty_cycle)
      time.sleep(CYCLE_DELAY)
    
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
    pwm = setup_gpio()
    pwm.start(DUTY_CYCLE)
    loop(pwm)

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
