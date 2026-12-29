# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab8_part2.py
#
# DESCRIPTION
#    This code provides a graphical user interface that allows the user to
#    to control the speed of a motor using a slider.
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
MOTOR_OUTPUT          = 18

# constants for delays
READ_DELAY_200MS    = 0.2
READ_DELAY1SEC      = 1
READ_DELAY_500MS     = .5

# HIGH, LOW Constants
MOTOR_ON              = GPIO.HIGH
MOTOR_OFF             = GPIO.LOW

# Odd or Even Number Constants
EVEN_NUMBER         = 1
ODD_NUMBER          = 0

# PWM Constants
FREQUENCY = 1000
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

    # set motorPin to OUTPUT mode
    GPIO.setup(MOTOR_OUTPUT, GPIO.OUT, initial=MOTOR_OFF)

    # set pwm
    motor_pwm = GPIO.PWM(MOTOR_OUTPUT, FREQUENCY)
	
    return motor_pwm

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
  # and give it a title
  window = TK.Tk()
  window.title("Lab7.2 DC Motor Controller")
  directions_Label = TK.Label(window, text='DIRECTIONS: Move sliders around to adjust the speed of motor\n 0= Fully Off; 100= Fully On')
  directions_Label.pack()
  frame = TK.Frame(window)

  # Create handle to PWM as part of window oboject 
  window.motor_pwm = motor_pwm

  # Create a slider instance for the red channel and set its position
  scaleSpeed = TK.Scale(frame, from_=START_CYCLE, to=END_CYCLE, orient=TK.HORIZONTAL, command=update_motor_speed)
  scaleSpeed.grid(row=0, column=1)


  directions_Label.pack()
  frame.pack()
  TK.mainloop()

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function adjust the duty cycle of the motor impacting its speed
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
def update_motor_speed(duty):
  # get the slider value and convert to an integer value
  # We must subtract from the STOP DUTY CYCLE which is 100
  # because 0 duty cycle represnts 0 volts which turn the LED on
  if int(duty) > START_CYCLE:
    
    window.motor_pwm.ChangeDutyCycle(END_CYCLE - int(duty))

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
  motor_duty_cycle = 0

  while True:
    time.sleep(1)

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
  print("Initializing Motor Control GUI")
  print()
  
  try:
    motor_pwm = setup_gpio()
    motor_pwm.start(DUTY_CYCLE)
    create_gui(motor_pwm)
  except KeyboardInterrupt:
    print()
    print("CTRL-c detected.")
    print()
  finally:
    destroy(motor_pwm)

# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()
