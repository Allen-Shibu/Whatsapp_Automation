import pywhatkit as kit
import pyautogui
import time

name=input("Name of the contact: ")
mob_no=input("Enter contact number with country code (without spcae): ")
message=input("Enter message: ")



hour=int(input("Enter hour in (24hr format): "))
min=int(input("Enter minutes(Add 1 to the planned minute): "))

kit.sendwhatmsg_to_group(mob_no,message,hour,min)

print(f"Message scheduled to be sent to '{name}' ")
pyautogui.click(x=786,y=1043)
time.sleep(1)
pyautogui.press('enter')  

