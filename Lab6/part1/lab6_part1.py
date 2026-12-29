# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab6_part1.py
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
BUTTON_INPUT        =  18

# constants for delays
READ_DELAY_200MS    = 0.2
READ_DELAY1SEC      = 1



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
    

#---------------------------------------------------------------------
#  main() function
#---------------------------------------------------------------------
def main ():
  #-------------------------------------
  # Variables local to this function
  #-------------------------------------
  button_press_count = 0
 
  print("Your button has been setup")
  print("Press to see a response")
  print()
  
  try:
    setup_gpio()

    while True:
      button_state = GPIO.input(BUTTON_INPUT)
    
      if button_state == GPIO.LOW:
      
        button_press_count += 1
        print("Button pressed: Clicks = ", button_press_count)
        print("")

        while button_state == GPIO.LOW:
          button_state = GPIO.input(BUTTON_INPUT)

          time.sleep(READ_DELAY_200MS)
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