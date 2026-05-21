import socket
from machine import Pin
import dht
import network
import esp
import gc
import time
import Htmlpages
import json
import os
from Recordhandeling import handle_request, is_recording

from FileDataManage import *


esp.osdebug(None)
gc.collect()

#ssid = 'HUAWEI_B535_A903'
#password = '6EtgtRTdABE'

#ssid = 'motorola_Casper'
#password = 'motorola'

#ssid = 'Xiaomi_09DB'
#password = 'Skoleost1'

ssid = 'TP-Link_2B14'
password = '41752234'

station = network.WLAN(network.STA_IF)

station.active(True)
station.connect(ssid, password)
print('Connecting to WiFi...')
while station.isconnected() == False:
  pass

print('Connection successful')
print(station.ifconfig())


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('', 80))
s.listen(5)


while True:
  connectiontype = "text/html"
  conn, addr = s.accept()
  print('Got a connection from %s' % str(addr))
  request = conn.recv(1024)
  request = str(request)
  print('Content = %s' % request)
  
  if "GET /toggle" in request:
    response_text = handle_request(request)
    response = f"{response_text}"

  
  elif "GET /getFiles" in request:
    response = getFiles(request)
    connectiontype = "application/json"

  elif "GET /getData" in request:
    response = getData(request)
    connectiontype = "application/json"
    
  else:
    connectiontype = "text/html"
    response = Htmlpages.frontpage()

  conn.send(b'HTTP/1.1 200 OK\r\n')
  conn.send(f'Content-Type: {connectiontype}\r\n'.encode())
  conn.send(b'Connection: close\r\n\r\n')

  if isinstance(response, str):
      response = response.encode()

  conn.sendall(response)
  conn.close()