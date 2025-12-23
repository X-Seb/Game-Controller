import serial
import pyautogui
import time

pyautogui.PAUSE = 0

# --- CONFIGURATION (CHANGE THIS!) ---
# Windows: 'COM3', 'COM4', etc. (Check Arduino IDE Tools > Port)
# Mac: '/dev/tty.usbmodem...'
SERIAL_PORT = '/dev/tty.usbmodem101'
BAUD_RATE = 9600

# Joystick Thresholds
# Center is ~512. 
LEFT_THRESHOLD = 200   # If X is below 200 -> LEFT
RIGHT_THRESHOLD = 800  # If X is above 800 -> RIGHT
UP_THRESHOLD = 200     # If Y is below 200 -> UP (Y is inverted!)
DOWN_THRESHOLD = 800   # If Y is above 800 -> DOWN

print(f"Connecting to {SERIAL_PORT}...")

try:
    # Connect to the Arduino
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2) # Wait for connection to stabilize
    print("GAMEPAD CONNECTED! Press Ctrl+C to stop.")

    while True:
        # 1. Read the line from Arduino
        if ser.in_waiting > 0:
            line = ser.readline().decode('utf-8').strip()
            
            # 2. Parse the CSV "X,Y,SW"
            if line:
                try:
                    parts = line.split(',')
                    if len(parts) == 3:
                        x = int(parts[0])
                        y = int(parts[1])
                        btn = int(parts[2])
                        print(f"X: {x} | Y: {y} | Btn: {btn}")
 
                        # --- LOGIC ---
                        # X-Axis (Left/Right)
                        if x < LEFT_THRESHOLD:
                            pyautogui.keyDown('left')
                        elif x > RIGHT_THRESHOLD:
                            pyautogui.keyDown('right')
                        else:
                            pyautogui.keyUp('left')
                            pyautogui.keyUp('right')

                        # Y-Axis (Up/Down) -> Assuming Jumping/Ducking
                        if y < UP_THRESHOLD: 
                            pyautogui.keyDown('up')
                        elif y > DOWN_THRESHOLD:
                            pyautogui.keyDown('down')
                        else:
                            pyautogui.keyUp('up')
                            pyautogui.keyUp('down')

                        # Button (Spacebar / Jump)
                        if btn == 0: # 0 means pressed
                            pyautogui.keyDown('space')
                        else:
                            pyautogui.keyUp('space')

                except ValueError:
                    pass # Ignore glitches

except serial.SerialException:
    print(f"ERROR: Could not connect to {SERIAL_PORT}.")
except KeyboardInterrupt:
    print("\nExiting...")