from socket import *

serverName = "localhost"   # hoặc IP của server
serverPort = 12000
# Tạo UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM)

# Nhập chuỗi cần gửi
message = input("Input lowercase sentence: ")

# Gửi message đến server
clientSocket.sendto(message.encode(), (serverName, serverPort))

# Nhận phản hồi từ server
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
print("From Server:", modifiedMessage.decode())

# Đóng socket
clientSocket.close()