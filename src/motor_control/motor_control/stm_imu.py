import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Vector3
import serial
import time
import threading

class ImuSerialTx(Node):
    def __init__(self):
        super().__init__('imu_serial_tx')

        # === 시리얼 연결 설정 ===
        self.ser = serial.Serial(
            port='/dev/ttyAMA1',   # 필요시 /dev/ttyAMA3 등으로 변경
            baudrate=115200,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            bytesize=serial.EIGHTBITS,
            timeout=0.02,
            rtscts=False
        )
        self.ser_lock = threading.Lock()

        # === IMU 토픽 구독 ===
        # Vector3: x=roll(deg), y=pitch(deg), z=yaw(deg) 라고 가정
        self.imu_sub = self.create_subscription(
            Vector3,
            'imu/relative_yaw',
            self.imu_callback,
            50
        )

        # 과도한 전송 방지용 최소 간격 (초) → 최대 100Hz
        self.min_interval = 0.01
        self.last_tx = 0.0

        self.get_logger().info("IMU → Serial bridge node started.")

    def imu_callback(self, msg: Vector3):
        now = time.time()
        if (now - self.last_tx) < self.min_interval:
            return  # 스로틀링

        # 포맷: "E,roll,pitch,yaw\n"
        line = f"{msg.z:.3f}\n"

        try:
            with self.ser_lock:
                self.ser.write(line.encode('ascii'))
            # 필요하면 로그 찍기
            self.get_logger().info(f"Sent IMU: {line.strip()}")
            self.last_tx = now
        except Exception as e:
            self.get_logger().warn(f"Serial write failed: {e}")

        time.sleep(0.1)  # 잠깐 기다림
        if self.ser.in_waiting > 0:
            response = self.ser.read(self.ser.in_waiting).decode(errors='ignore')
            self.get_logger().info(f'Received Echo: {response.strip()}')
        else:
            self.get_logger().info(f'No echo received.')

def main(args=None):
    rclpy.init(args=args)
    node = ImuSerialTx()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        try:
            node.ser.close()
        except Exception:
            pass
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
