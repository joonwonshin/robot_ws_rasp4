import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import serial
import time

class MotorCommander(Node):
    def __init__(self):
        super().__init__('motor_commander')

        # 퍼블리셔 생성
        self.publisher = self.create_publisher(String, '/motor_cmd', 10)

        # 시리얼 연결 설정
        self.ser = ser = serial.Serial(
            port='/dev/ttyAMA0',         # 시리얼통신에 사용할 포트
            baudrate=115200,                # 통신속도 지정
            parity=serial.PARITY_NONE,       #패리티 비트 설정방식
            stopbits=serial.STOPBITS_ONE,     # 스톱비트 지정
            bytesize=serial.EIGHTBITS,        # 데이터 비트수 지정
            timeout=1,                        # 타임아웃 설정
            rtscts=False
        )

        # 타이머 설정: 2초마다 테스트 명령 전송
        self.timer = self.create_timer(2.0, self.send_command)
        self.cmd_list = ['L', 'R', 'F']
        self.index = 0

    def send_command(self):
        cmd = self.cmd_list[self.index]
        self.index = (self.index + 1) % len(self.cmd_list)

        # ROS2 퍼블리시
        #msg = String()
        #msg.data = cmd
        #self.publisher.publish(msg)
        #self.get_logger().info(f'Published : {cmd}')

        # STM으로 시리얼 전송
        self.get_logger().info(f'Sending to STM: {cmd}')
        self.ser.write(cmd.encode())
        self.get_logger().info(f'Sent to STM: {cmd}')

        # 수신 확인 (루프백)
        time.sleep(0.1)  # 잠깐 기다림
        if self.ser.in_waiting > 0:
            response = self.ser.read(self.ser.in_waiting).decode(errors='ignore')
            self.get_logger().info(f'Received Echo: {response.strip()}')
        else:
            self.get_logger().info(f'No echo received.')

def main(args=None):
    rclpy.init(args=args)
    node = MotorCommander()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.ser.close()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
