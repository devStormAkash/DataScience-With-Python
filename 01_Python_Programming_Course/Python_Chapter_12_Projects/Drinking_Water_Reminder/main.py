from plyer import notification
import time

while True:
    print("Sip some water")
    time.sleep(5)
    notification.notify(title = "Drink water reminder", message = "1 hour passed , Drink Water")