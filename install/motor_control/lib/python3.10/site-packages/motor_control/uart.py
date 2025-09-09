import serial
import time

ser = serial.Serial('/dev/ttyAMA0', baudrate=115200, timeout=1)

ser.write(b'ping\n')
print("[DEBUG] Sending...")
time.sleep(0.2)

waiting = ser.in_waiting
print(f"[DEBUG] Bytes waiting: {waiting}")
if waiting:
    data = ser.read(waiting).decode(errors='ignore')
    print(f"[DEBUG] Received: [{data.strip()}]")
else:
    print("[DEBUG] No data received.")

ser.close()