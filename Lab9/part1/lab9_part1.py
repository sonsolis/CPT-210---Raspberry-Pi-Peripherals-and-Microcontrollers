# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab9_part1.py
#
# DESCRIPTION
#    This code prompts the user to enter a valid angle between 90 and -90 
#    -90 degrees, converts it to the appropriate duty cycle specific to the
#    SG90 Micro Sevo Motor. Using the RPi.GPIO library.
#
# *****************************************************************************
import RPi.GPIO as GPIO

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
START_CYCLE = 0
END_CYCLE = 100
CYCLE_DELAY = 0.01
TURNAROUND_TIME = 0.5

# Servo Motor Constants
DEBUG_ENABLE = True
MAX_ANGLE = 90
MIN_ANGLE = -90
CONVERT_TO_DUTY = 100
MIN_SEC_PER_PULSE = 0.5E-3
MAX_SEC_PER_PULSE = 2.5E-3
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
#   servo_pwm
# -----------------------------------------------------------------------------
def setup_gpio():
    # use BCM GPIO numbering scheme
    GPIO.setmode(GPIO.BCM)

    # set motorPin to OUTPUT mode
    GPIO.setup(MOTOR_OUTPUT, GPIO.OUT, initial=MOTOR_OFF)

    # set pwm
    servo_pwm = GPIO.PWM(MOTOR_OUTPUT, FREQUENCY)
	
    return servo_pwm

# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function takes in the users desired servo motor angle, validates it 
#   for exceptions to ensure that its within bounds and then converts it to
#   the duty cycle coressponding with the specifications of the SG90 Micro 
#   Servo Motor
#
# INPUT PARAMETERS:
#   none
#
# OUTPUT PARAMETERS:
#   none
#
# RETURN:
#   duty
#
# -----------------------------------------------------------------------------
def get_user_choice():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  inputPrompt = "Enter a desired angle between 90 and -90: "

  try:
    userChoice = input(inputPrompt)
    if int(userChoice) > MAX_ANGLE or int(userChoice) < MIN_ANGLE:
      raise ValueError("\nError: Desired Angle must be between 90 and -90.\n")
    seconds_per_pulse = MIN_SEC_PER_PULSE + ((int(userChoice) + DEGREE_MAPPING_FACTOR)* SECONDS_PER_DEGREE)
    duty = (seconds_per_pulse * FREQUENCY) * CONVERT_TO_DUTY  

    # Debugging Block
    if (DEBUG_ENABLE):
      print()
      print("*** DEBUG ENABLED ****")
      print(f"  Angle adjustment = {DEGREE_MAPPING_FACTOR}")
      print(f"SECONDS_PER_DEGREE = {SECONDS_PER_DEGREE:.3e}")
      print(f"     Angle entered = {int(userChoice):.3f}")
      print(f" Seconds_per_pulse = {seconds_per_pulse:.3e}")
      print(f"        Duty Cycle = {duty:.3f}")           
  
  except ValueError:
    print("\nMust be a number between 90 and -90.\n")
    duty = 0
  except ValueError as e:
    print(e)
    duty = 0

  return duty


# -----------------------------------------------------------------------------
# DESCRIPTION
#   This function retrieves the user given angle and updates the SG90 Micro 
#   Servo Motors position to reflect the given angle
#
# INPUT PARAMETERS:
#   pwm
#   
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
    duty = get_user_choice()
    pwm.ChangeDutyCycle(int(duty))
    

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
    servo_pwm = setup_gpio()
    servo_pwm.start(DUTY_CYCLE)
    loop(servo_pwm)

  except KeyboardInterrupt:
    print()
    print("CTRL-c detected.")
    print()
  finally:
    destroy(servo_pwm)

# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()
