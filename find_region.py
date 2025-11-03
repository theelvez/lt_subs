import pyautogui
import time

print("Move mouse to TOP-LEFT of subtitle area, wait 5s...")
time.sleep(5)
left, top = pyautogui.position()
print(f"Top-left: {left}, {top}")

print("Now move to BOTTOM-RIGHT, wait 5s...")
time.sleep(5)
right, bottom = pyautogui.position()
print(f"Bottom-right: {right}, {bottom}")

width = right - left
height = bottom - top
print(f"Region: left={left}, top={top}, width={width}, height={height}")