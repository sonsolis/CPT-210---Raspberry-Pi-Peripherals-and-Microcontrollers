# *****************************************************************************
# ***************************  Python Source Code  ****************************
# *****************************************************************************
#
#   DESIGNER NAME:  Mario Solis
#
#       FILE NAME:  lab10_part1.py
#
# DESCRIPTION
#    This code provides 
# 
#
# *****************************************************************************

from bottle import route, run, template
from datetime import datetime

@route('/')
def get_time():
    #-------------------------------------
    # Variables local to this function
    #-------------------------------------
    dat_time = 0
    time = 0
    html_string = 0

    # get the current date & time on the RPi
    date_time = datetime.now()

    # format the date & time as desired
    time = "{:%m-%d-%Y %H:%M:%S}".format(date_time)

    # build the HTML string
    html_string = template('<b>Pi Thinks the date/time is: {{t}}</b>', t=time)

    return (html_string)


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
        run(host='0.0.0.0', port=80)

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