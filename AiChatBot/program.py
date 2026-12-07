
import pyautogui
import pyperclip
import time

# Give yourself 3 seconds to prepare the screen
time.sleep(3)

# Step 1: Click on the icon
pyautogui.click(1155, 1060)

# Wait for the screen to respond
time.sleep(1)

# Step 2: Drag to select the text
pyautogui.moveTo(679, 158)
pyautogui.dragTo(1879, 988, duration=2)

# Wait for the selection to complete
time.sleep(0.5)

# Step 3: Copy the selected text
pyautogui.hotkey('ctrl', 'c')

# Wait for the clipboard to update
time.sleep(0.5)

# Step 4: Store the copied text in a variable
copied_text = pyperclip.paste()

# Step 5: Display the copied text
print(copied_text)

