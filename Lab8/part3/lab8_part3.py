# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab7_part3.py
#
# DESCRIPTION
#    This code provides the software configuration necessary to activate and 
#    utilize the I2C channel 1 of the Raspberry Pi to control the speed and
#    direction of the motor based on the positioning of the given potentiometer
#
# *****************************************************************************
import RPi.GPIO as GPIO
import time
import random
import tkinter as TK
from ADCDevice import *

#---------------------------------------------------
# Constants to be used in program
#---------------------------------------------------
# GPIO number based on BCM GPIO numbering scheme
MOTOR_OUTPUT          = 18
CLOCKWISE             = 23
COUNTER_CLOCKWISE     = 24

# ADC Constants
ADC                   = ADCDevice()
ADS_MOD               = 0x4B
ADC_SCALER            = 156

# constants for delays
READ_DELAY_200MS    = 0.2
READ_DELAY1SEC      = 1
READ_DELAY_500MS     = .5

# HIGH, LOW Constants
MOTOR_ON              = GPIO.HIGH
MOTOR_OFF             = GPIO.LOW
TURN_CLOCKWISE        = GPIO.HIGH
TURN_CCLOCKWISE       = GPIO.LOW

# Odd or Even Number Constants
EVEN_NUMBER         = 1
ODD_NUMBER          = 0

# PWM Constants
FREQUENCY = 1000
DUTY_CYCLE = 0
START_CYCLE = -100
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
#   motor_pwm
# -----------------------------------------------------------------------------
def setup_gpio():
    # use BCM GPIO numbering scheme
    GPIO.setmode(GPIO.BCM)

    # set motorPin to OUTPUT mode
    GPIO.setup(MOTOR_OUTPUT, GPIO.OUT, initial=MOTOR_OFF) 

    # set motor Direction
    GPIO.setup(CLOCKWISE, GPIO.OUT, initial=TURN_CLOCKWISE)
    GPIO.setup(COUNTER_CLOCKWISE, GPIO.OUT, initial=TURN_CCLOCKWISE)

    # set motor pulse width modulation (PWM)
    motor_pwm = GPIO.PWM(MOTOR_OUTPUT, FREQUENCY)
	
    return motor_pwm

#-----------------------------------------------------------------------------
# DESCRIPTION
#   This function setup the ADC using the ADCDevice library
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
def setup_adc():
    global ADC
    ADC = ADS7830()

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
#   This function creates the graphical user interface (GUI) that provides the
#   slider with control of the motors speed.
#
# INPUT PARAMETERS:
#   motor_pwm  
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def create_gui(motor_pwm):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  global window

  # create the main window for GUI control application
  window = TK.Tk()
  window.title("Lab7.3 DC Motor Controller")
  directions_Label = TK.Label(window, text='DIRECTIONS: Move sliders around to adjust the speed of motor\n 0= Motor Off; 100= Motor')
  directions_Label.pack()
  frame = TK.Frame(window)

  # Create handle to PWM as part of window oboject 
  window.motor_pwm = motor_pwm

  # Create a slider instance for the red channel and set its position
  scaleSpeed = TK.Scale(frame, from_=START_CYCLE, to=END_CYCLE, orient=TK.HORIZONTAL, command=updateSpeed)
  scaleSpeed.grid(row=0, column=1)

  directions_Label.pack()
  frame.pack()
  TK.mainloop()


# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function adjust the duty cycle of the motor.
#
# INPUT PARAMETERS:
#   duty - duty cycle to adjust motor speed to  
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def updateSpeed(duty):
  # get the slider value and convert to an integer value
  # We must subtract from the STOP DUTY CYCLE which is 100
  # because 0 duty cycle represnts 0 volts which turn the LED on
  if duty > 0:
    
    window.motor_pwm.ChangeDutyCycle(int(duty))

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function determines what state to drive from the pins 
#   to the LED using the GPIO library. 
#
# INPUT PARAMETERS:
#   pwm
#   ADC 
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def motor_control(pwm, ADC):
  value = ADC
  
  if value > START_CYCLE: 
    GPIO.output(CLOCKWISE, GPIO.HIGH)
    GPIO.output(COUNTER_CLOCKWISE, GPIO.LOW)
    pwm.ChangeDutyCycle(int(value))

  elif value < START_CYCLE:
    GPIO.output(CLOCKWISE, GPIO.LOW)
    GPIO.output(COUNTER_CLOCKWISE, GPIO.HIGH)
    ccvalue = value
    if ccvalue < START_CYCLE:
      ccvalue = ccvalue * -1
      if ccvalue > END_CYCLE:
        ccvalue = END_CYCLE
    pwm.ChangeDutyCycle(int(ccvalue))

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function determines what state to drive from the pins 
#   to the LED using the GPIO library. 
#
# INPUT PARAMETERS:
#   pwm 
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
   value = ADC.analogRead(0) - ADC_SCALER
   motor_control(pwm, value)

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function cleans up all the pin states sending back to their default 
#   setting at the close of the program.
#
# INPUT PARAMETERS:
#    
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def destroy(pwm):
  pwm.stop()
  ADC.close()
  GPIO.cleanup()
  print("GPIO Port have been cleaned up.")
  print()
  print("******************Program Over*******************")
  print()

#---------------------------------------------------------------------
#  main() function
#---------------------------------------------------------------------
def main ():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------

  # Opening Message
  print("Initializing ADC and Motor PWM")
  print()
  
  try:
    motor_pwm = setup_gpio()
    motor_pwm.start(DUTY_CYCLE)
    setup_adc()
    loop(motor_pwm)
  except KeyboardInterrupt:
    print()
    print("CTRL-c detected.")
    print()
  finally:
    destroy(motor_pwm)       

# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()
