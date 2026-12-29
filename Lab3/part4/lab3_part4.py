# Import necessary modules
import os
import signal

# Open a file for writing 
file_path = "concurrent_write.txt"
file_descriptor = os.open(file_path, os.O_CREAT | os.O_WRONLY)

# Define constants for custom signals
CHILD_SIGNAL = signal.SIGUSR1
PARENT_SIGNAL = signal.SIGUSR2

# Define signal handlers for the child and parent processes
def child_handler(signum, frame):
    print("Child process received signal:", signum)

def parent_handler(signum, frame):
    print("Parent process received signal:", signum)

# Set signal handlers
signal.signal(CHILD_SIGNAL, child_handler)
signal.signal(PARENT_SIGNAL, parent_handler)

# Create a child process using os.fork()
child_pid = os.fork()

if child_pid == 0:
    # Inside the child process
    print("Hello")
    child_message = "Hello\n"
    os.write(file_descriptor, child_message.encode())
    # Send a signal to the parent process
    os.kill(os.getppid(), CHILD_SIGNAL)
else:
    # Inside the parent process
    print("Goodbye")
    # This code will be executed by the parent process
    parent_message = "Goodbye\n"
    os.write(file_descriptor, parent_message.encode())
    # Send a signal to the child process
    os.kill(child_pid, PARENT_SIGNAL)
    # Wait for the child proecess to complete
    os.wait()