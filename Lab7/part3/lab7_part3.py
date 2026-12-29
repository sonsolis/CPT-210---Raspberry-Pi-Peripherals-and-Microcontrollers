# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab7_part3.py
#
# DESCRIPTION
#    This code provides ... <== FINISH ADDING DESCRIPTION OF WHAT THE CODE DOES
#
# *****************************************************************************
import RPi.GPIO as GPIO
import time
import random
import tkinter as TK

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
def create_gui(red_pwm, grn_pwm, blu_pwm):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  global window

  # create the main window for GUI control application
  # and give it a title
  window = TK.Tk()
  frame = TK.Frame(window)
  # Create handle to PWM as part of window onject 
  window.red_pwm = red_pwm
  window.grn_pwm = grn_pwm
  window.blu_pwm = blu_pwm

  # Create a slider instance for the red channel and set its position
  scaleRed = TK.Scale(frame, from_=START_CYCLE, to=END_CYCLE, orient=TK.HORIZONTAL, command=updateRed)
  scaleRed.grid(row=0, column=1)

  # Create a slider instance for the red channel and set its position
  scaleGreen = TK.Scale(frame, from_=START_CYCLE, to=END_CYCLE, orient=TK.HORIZONTAL, command=updateGreen)
  scaleGreen.grid(row=1, column=1)

  # Create a slider instance for the red channel and set its position
  scaleBlue = TK.Scale(frame, from_=START_CYCLE, to=END_CYCLE, orient=TK.HORIZONTAL, command=updateBlue)
  scaleBlue.grid(row=2, column=1)
 
  frame.pack()
  TK.mainloop()


def updateRed(duty):
  # get the slider value and convert to an integer value
  # We must subtract from the STOP DUTY CYCLE which is 100
  # because 0 duty cycle represnts 0 volts which turn the LED on
  window.red_pwm.ChangeDutyCycle(END_CYCLE - int(duty))


def updateGreen(duty):
  # get the slider value and convert to an integer value
  # We must subtract from the STOP DUTY CYCLE which is 100
  # because 0 duty cycle represnts 0 volts which turn the LED on
  window.grn_pwm.ChangeDutyCycle(END_CYCLE - int(duty))

def updateBlue(duty):
  # get the slider value and convert to an integer value
  # We must subtract from the STOP DUTY CYCLE which is 100
  # because 0 duty cycle represnts 0 volts which turn the LED on
  window.blu_pwm.ChangeDutyCycle(END_CYCLE - int(duty))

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

    time.sleep(1)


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
    #loop(red_pwm, blu_pwm, grn_pwm)

    create_gui(red_pwm, grn_pwm, blu_pwm)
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
