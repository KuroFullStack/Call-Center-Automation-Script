import pyautogui
import pygetwindow as gw
import time

# Coordinates of the button (Replace these with your actual coordinates)
button_x = 1800  # example X coordinate
button_y = 155  # example Y coordinate

# Function to check if the application window is open
def is_window_open(window_title):
    try:
        window = gw.getWindowsWithTitle(window_title)
        return len(window) > 0  # If the list is non-empty, the window is open
    except:
        return False

# Function to check if the application window is focused
def is_window_focused(window_title):
    try:
        window = gw.getWindowsWithTitle(window_title)
        if window:
            active_window = gw.getActiveWindow()
            return window[0] == active_window  # Check if the active window is the desired one
        return False
    except:
        return False

# Function to click the button
def click_button():
    pyautogui.moveTo(button_x, button_y)  # Move the mouse to the button
    pyautogui.click()  # Click the button
    print("Button clicked!")

# Main logic
window_title = "CCSupervision"  # Application window name

# Wait until the application window is open
print("Waiting for 'CCSupervision' application to open...")
while not is_window_open(window_title):
    time.sleep(1)  # Wait 1 second before checking again

print(f"'{window_title}' is now open. Starting automation...")

# Run the automation continuously, clicking every 300 seconds, but only if the window is focused
while True:
    if is_window_focused(window_title):  # Only click if the window is focused
        click_button()  # Click the button
        time.sleep(300)  # Wait for 300 seconds before the next click
    else:
        print(f"'{window_title}' is not focused. Waiting until it's focused again.")
        time.sleep(1)  # Check again every second