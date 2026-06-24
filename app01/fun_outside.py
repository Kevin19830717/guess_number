import socket
import threading
import logging

logging.basicConfig(level=logging.DEBUG)

class MyClient:
    def __init__(self):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.receive_thread = None
        self.server_address = ('192.168.243.250', 8000)  # 假设服务器地址，需与服务器端设置一致

    def connect_to_server(self):
        """
        连接到服务器
        :return:
        """
        try:
            self.socket.connect(self.server_address)
            logging.debug("已成功连接到服务器！")
            self.start_receiving()
        except socket.error as e:
            logging.error(f"连接服务器失败：{e}")

    def start_receiving(self):
        """
        启动接收消息线程
        :return:
        """
        self.receive_thread = threading.Thread(target=self.receive_messages)
        self.receive_thread.start()
        logging.debug("接收消息线程已启动")

    def receive_messages(self):
        """
        接收来自服务器的消息
        :return:
        """
        while True:
            try:
                data = self.socket.recv(1024).decode()
                if not data:
                    logging.debug("与服务器的连接已断开！")
                    break
                logging.debug(f"收到服务器消息：{data}")
                print(f"收到服务器消息：{data}")
            except socket.error as e:
                logging.error(f"接收服务器消息失败：{e}")
                break

    def send_message(self, message):
        """
        向服务器发送消息
        :param message: 要发送的消息内容
        :return:
        """
        try:
            self.socket.sendall(message.encode())
        except socket.error as e:
            logging.error(f"发送消息给服务器失败：{e}")
def sen(msg):
    client = MyClient()
    client.connect_to_server()

    message = msg
    client.send_message(message)

    client.socket.close()
sen()