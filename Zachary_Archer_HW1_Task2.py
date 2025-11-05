from io import StringIO
import sys

# Simulates a browser with BACK, FORWARD, and VISIT functionality
def browser_simulator():
    back_stack = []
    forward_stack = []
    current = "http://www.google.com/"

    while True:
        try:
            command = input().strip()

            if not command:
                continue

            if command == "QUIT":
                break # Exit the application

            elif command.startswith("VISIT"):
                parts = command.split(maxsplit=1)
                if len(parts) != 2:
                    print("Ignored")
                    continue
                url = parts[1]
                back_stack.append(current) # Save the current before visiting new
                current = url
                forward_stack.clear() # Clear forward history on new visit
                print(current)

            elif command == "BACK":
                if not back_stack:
                    print("Ignored") # Can't go back if stack is empty 
                else:
                    forward_stack.append(current) # Save current to forward
                    current = back_stack.pop()
                    print(current)

            elif command == "FORWARD":
                if not forward_stack:
                    print("Ignored")
                else:
                    back_stack.append(current) # Save current to back stack 
                    current = forward_stack.pop() # Go forward
                    print(current)

            else:
                print("Ignored")

        except Exception:
            print("Ignored") # Catch all exceptions as Ignored 

# Test driver to simulate a sequence of browser commands
def test_browser_simulator():
    test_input = """\
VISIT http://www.gmail.com/
VISIT http://www.facebook.com/
BACK
BACK
BACK
FORWARD
VISIT http://acm.sgu.ru/
BACK
BACK
FORWARD
FORWARD
FORWARD
QUIT
"""
    # Redirect standard input from a multiline string
    real_stdin = sys.stdin
    sys.stdin = StringIO(test_input)

    # Run the simulation with test input
    browser_simulator()

    # Restore standard input
    sys.stdin = real_stdin

# Call the test driver
if __name__ == "__main__":
    test_browser_simulator()
