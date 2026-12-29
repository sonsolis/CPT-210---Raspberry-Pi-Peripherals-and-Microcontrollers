# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab9_part4.py
#
# DESCRIPTION
#    This code provides a graphical user interface that allows the user to
#    specify the angle of a SG90 Micro Servo Motor using a textbox.
#
# *****************************************************************************
import RPi.GPIO as GPIO
import tkinter as TK
import pigpio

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
FREQUENCY = 50
DUTY_CYCLE = 0
START_CYCLE = -90
END_CYCLE = 90
CYCLE_DELAY = 0.01
TURNAROUND_TIME = 0.5

# Servo Motor Constants
DEBUG_ENABLE = True
MAX_ANGLE = 90
MIN_ANGLE = -90
CONVERT_TO_DUTY = 1000
MIN_SEC_PER_PULSE = 0.5
MAX_SEC_PER_PULSE = 2.5
MAX_DEGREE_ROTATION = 180
DEGREE_MAPPING_FACTOR = 90
SECONDS_PER_DEGREE = (MAX_SEC_PER_PULSE - MIN_SEC_PER_PULSE) / MAX_DEGREE_ROTATION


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

    # set pwm
    servo_pwm = pigpio.pi()
	
    return servo_pwm

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function creates the graphical user interface (GUI) that provides the
#   text box and buttons for controling the servo motors angular position.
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
def create_gui(servo_pwm):
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  global window

  # create the main window for GUI control application
  # and give it a title
  window = TK.Tk()
  window.title("Lab9.4 Servo Motor Controller")
  directions_Label = TK.Label(window, text='DIRECTIONS: Enter a number between 90 and -90 to adjust angle of servo motor\n')
  directions_Label.pack()
  frame = TK.Frame(window)

  # Create handle to PWM as part of window oboject 
  window.servo_pwm = servo_pwm
  
  # Create a slider instance for the red channel and set its position
  enterAngle = TK.Entry(frame, width=10 )
  enterAngle.grid(row=0, column=1)
  convertButton = TK.Button(frame, text='Convert', command=lambda: update_motor_angle(enterAngle.get()))
  convertButton.grid(row=1, column=1)
  quitButton = TK.Button(frame, text='Quit', command=window.destroy)
  quitButton.grid(row=1, column=2)

  directions_Label.pack()
  frame.pack()
  TK.mainloop()

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function adjust the duty cycle of the motor impacting its speed
#
# INPUT PARAMETERS:
#   duty - duty cycle to adjust servo motor angle
# none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   none
# -----------------------------------------------------------------------------
def update_motor_angle(duty):
  # get the slider value and convert to an integer value
  # We must subtract from the STOP DUTY CYCLE which is 100
  # because 0 duty cycle represnts 0 volts which turn the LED on
  try:
    if int(duty) > MAX_ANGLE or int(duty) < MIN_ANGLE:
      raise ValueError("\nError: Entered Angle must be a number between 90 and -90.\n") 
    seconds_per_pulse = MIN_SEC_PER_PULSE + ((int(duty) + DEGREE_MAPPING_FACTOR)* SECONDS_PER_DEGREE)
    duty = (seconds_per_pulse) * CONVERT_TO_DUTY
    window.servo_pwm.set_servo_pulsewidth(MOTOR_OUTPUT, int(duty))   
  except ValueError as e:
    print(e)
  except ValueError:
    print("\nAngle Entered must be a number between 90 and -90.\n")
   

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
  pwm.set_servo_pulsewidth(MOTOR_OUTPUT, 0)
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
    servo_pwm = setup_gpio()
    create_gui(servo_pwm)
    
  except KeyboardInterrupt:
    print()
    print("CTRL-c detected.")
    print()
  finally:
    destroy(servo_pwm)

# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()
