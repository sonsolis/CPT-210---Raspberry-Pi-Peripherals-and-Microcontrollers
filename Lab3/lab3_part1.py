import os

# Initialize the variable x
x = 100 

print("\nOriginal process - x:", x, "\n")

# Create a child process
child_pid = os.fork()
loopCounter = 0

while loopCounter <= 5:
        
    if child_pid == 0:
        # This code will be executed by the child process
        x = 200 # Change the value of x in the child process
        print("\nChild process - x:", x)
        #print("\n", child_pid)

    elif child_pid > 0:
        # This code will be executed by the parent process
        x = 300 # Change the value of x in the parent process
        print("\nParent process - x:", x)
        #print("\n", child_pid)

    else:
        # Forking failed
        print("\nForking failed")
        #print("\n", child_pid)

    loopCounter += 1


for x in range(5):
        
    if child_pid == 0:
        # This code will be executed by the child process
        x = 200 # Change the value of x in the child process
        print("\nChild process - x:", x)
        #print("\n", child_pid)

    elif child_pid > 0:
        # This code will be executed by the parent process
        x = 300 # Change the value of x in the parent process
        print("\nParent process - x:", x)
        #print("\n", child_pid)

    else:
        # Forking failed
        print("\nForking failed")
        #print("\n", child_pid)

# This code will be executed by the parent & child process
print("\nAfter changes - x:", x)
#print("\n", child_pid)
    
   

