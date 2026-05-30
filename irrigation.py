import RPi.GPIO as GPIO

RELAY_PIN = 18
LOW_THRESHOLD = 40
HIGH_THRESHOLD = 70

GPIO.setmode(GPIO.BCM)
GPIO.setup(RELAY_PIN, GPIO.OUT)

def control_irrigation(moisture):
    if moisture < LOW_THRESHOLD:
        GPIO.output(RELAY_PIN, GPIO.HIGH)
    elif moisture > HIGH_THRESHOLD:
        GPIO.output(RELAY_PIN, GPIO.LOW)
