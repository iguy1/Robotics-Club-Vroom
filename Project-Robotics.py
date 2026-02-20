from machine import Pin, PWM
from time import sleep

# === CONFIGURE SERVO ===
servo = PWM(Pin(15))      # GPIO15 → connect servo signal pin here
servo.freq(50)            # 50 Hz for standard servos

# === HELPER: set angle (0°–180°) ===
def set_angle(angle):
    # Convert angle to duty_u16 range (0–65535)
    # 0° -> 1.0ms, 180° -> 2.0ms pulse width
    min_duty = 1638   # (1ms / 20ms) * 65535
    max_duty = 8192   # (2ms / 20ms) * 65535
    duty = int(min_duty + (angle / 180) * (max_duty - min_duty))
    servo.duty_u16(duty)

# === MAIN LOOP ===
while True:
    for angle in range(0, 181, 10):   # Sweep 0° → 180°
        set_angle(angle)
        sleep(0.05)
    for angle in range(180, -1, -10): # Sweep back 180° → 0°
        set_angle(angle)
        sleep(0.05)