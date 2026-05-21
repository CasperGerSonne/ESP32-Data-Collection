
import time
import dht # type: ignore
from machine import Pin, Timer #type: ignore
import os
import json

from requestHandle import get_paramsOf_Request

is_recording = False
dhtSensor = dht.DHT22(Pin(4)) 
recordtimer = Timer(1)

def writecallable(filename : str, starttime,timer):

    dhtSensor.measure()
    with open(filename, "a") as f:
        f.write(f"{time.time() - starttime},{dhtSensor.temperature()},{dhtSensor.humidity()}\n")
    print("measurement written")


def start_recording(params):
    global is_recording
    
    filename = "data/" + params["file"] + ".txt"
    
   
    if params["file"] + ".txt" in os.listdir("data"):
        return json.dumps({"message": "File already excists, please choose a different filename",
                           "is_recording": is_recording})
    
    is_recording = True
    starttime = time.time()

    recordtimer.init(period=int(params["freq"]), mode = recordtimer.PERIODIC, callback=lambda timer: writecallable(filename, starttime, timer))
    
    response = {
        "message": "Recording started",
        "is_recording": is_recording,
        "filename": filename,
        "starttime": starttime,
    }
    
    return json.dumps(response)
    # Add your data writing logic here

def stop_recording():
    global is_recording
    is_recording = False
    recordtimer.deinit()
    response = {
        "message": "Recording stoped",
        "is_recording": is_recording,
    }

    return json.dumps(response)
    # Add your data writing cleanup logic here




def getFiles():
    files = []
    for filename in os.listdir("data"):
        files.append(filename)
    return json.dumps({'files': files,
                       'message': "something"})


def handle_request(request):
    global is_recording
    
    params = get_paramsOf_Request(request)

    if "/toggle" in request:
        if is_recording:
            
            return stop_recording()
        else:
            
            return start_recording(params)
        
    return json.dumps({"message": "Recording started"})