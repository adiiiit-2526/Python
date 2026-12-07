
import time
import pyautogui
import pyperclip
from openai import OpenAI

# OpenRouter API setup
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

# Step 1: Click the icon
time.sleep(3)
pyautogui.click(1155, 1060)
time.sleep(1)

# Step 2: Select the text
pyautogui.moveTo(679, 158)
pyautogui.dragTo(1879, 988, duration=2)
time.sleep(0.5)

# Step 3: Copy the selected text
pyautogui.hotkey("ctrl", "c")
time.sleep(1)

# Store copied text
copied_text = pyperclip.paste()

if not copied_text.strip():
    print("No text copied!")
    raise SystemExit

print("Text copied successfully!")

# Step 4: Click (1572, 898) after copying
pyautogui.click(1572, 898)
time.sleep(0.5)

# Step 5: Send the copied text to AI
try:
    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "system",
                "content": "You are Jarvis, a helpful AI assistant."
            },
            {
                "role": "user",
                "content": copied_text
            }
        ]
    )

    # Step 6: Get the AI response
    ai_reply = response.choices[0].message.content

    if not ai_reply:
        print("AI returned an empty response!")
        raise SystemExit

    print("\nJarvis:", ai_reply)

    # Step 7: Copy the AI response
    pyperclip.copy(ai_reply)
    time.sleep(0.5)

    # Step 8: Click the destination input field
    pyautogui.click(935, 1000)
    time.sleep(0.5)

    # Step 9: Paste the AI response
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.5)

    # Step 10: Press Enter
    pyautogui.press("enter")

    print("\nAI response pasted and Enter pressed!")

except Exception as e:
    print("Error:", e)

