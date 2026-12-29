# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab10_part2.py
#
# DESCRIPTION
#    This code provides 
# 
#
# *****************************************************************************

from bottle import route, run, template
from datetime import datetime
import os
import time

MAIN_HTML_PATH = './JustGage/main.html'
RAPHAEL_PATH =  './JustGage/raphael.2.1.0.min.js'
JUSTGAGE_PATH = './JustGage/justgage.1.0.1.min.js'

# constants for delays
READ_DELAY_200MS    = 0.2

@route('/temp')
def get_cpu_temp():
    #-------------------------------------
    # Variables local to this function
    #-------------------------------------
    cpu_temp_string = ""

    dev = os.popen('/usr/bin/vcgencmd measure_temp')

    cpu_temp_string = dev.read()[5:-3]

    return cpu_temp_string

@route('/')
def main_html():
    return template(MAIN_HTML_PATH)

@route('/raphael')
def raphael():
    return template(RAPHAEL_PATH)

@route('/justgage')
def gage():
    return template(JUSTGAGE_PATH)
#---------------------------------------------------------------------
#  main() function
#---------------------------------------------------------------------
def main ():
    #-------------------------------------
    # Variables local to this function
    #-------------------------------------
        
    # Opening Message
    print()
    print("************************** Program is Running ************************")
    print()

    try:
        # starts the web serving processsing on port 80
        run(host='0.0.0.0', port=8080)
        
    except Exception as Error:
        #  An unknown exception was detected, so print the error but message
        print(f'Unexpected error detected: {Error}')
    
    finally:
        print()
        print("************************** Program Terminated ************************")
        print()


# if file execute standalone then call the main function.
if __name__ == '__main__':
  main()