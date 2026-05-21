import os 
import json
from requestHandle import get_paramsOf_Request

def getFiles(request):
    files = []
    for filename in os.listdir("data"):
        files.append(filename)
    return json.dumps({'files': files,
                       'message': "something"})

def getData(request):
    params = get_paramsOf_Request(request)

    if "file" not in params:
        return json.dumps({"error": "No file provided"})

    filename = params["file"]

    times = []
    temperatures = []
    humidity = []

    with open("data/" + filename, "r") as f:
        for line in f:
            linedata = line.strip().split(",")
            times.append(linedata[0])
            temperatures.append(float(linedata[1]))
            humidity.append(float(linedata[2]))

    return json.dumps({
        'labels': times,
        'temperatures': temperatures,
        'humidity': humidity
    })
    