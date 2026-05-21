
import os

def frontpage():
    with open("js/dataplot.js") as f:
        plotdata = f.read()
    with open("js/startStopbutton.js") as f:
        frontpage_script = f.read()
    
    with open("css/Frontpage.css") as f:
        Button_script = f.read()

    html = """
        <html lang="en">
        <head>
            
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Recording Control</title>
            <style>
                """ + Button_script + """
            </style>
            <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
            <script>
                """ + plotdata + """
            </script>
            <script>
                """ + frontpage_script + """
            </script>
        </head>
        <body>
            <div class="input-container">
                <label for="fileName">File Name:</label>
                <input type="text" id="fileName" placeholder="Enter file name">
            </div>
            <div class="input-container">
                <label for="frequency">Frequency (ms):</label>
                <select id="frequency">
                    <option value="1000" selected>1 second</option>
                    <option value="10000" >10 second</option>
                    <option value="30000">30 seconds</option>
                    <option value="200000" > 2 minutes</option>
                    <option value="500000"> 5 minutes</option>
                </select>
            </div>
            <button id="recordButton" onclick="toggleRecording()">Start Recording</button>

            <p id= "message"> here should be multiple different messeges </p>

            <div class="fileselect">
                <label for="fileselect"> Choose file to inspect: </label>
                <select id="fileselect" onchange="fetchData()">
                    

                </select>
            </div>
            <div id="DataContainer">
                <canvas id="DataChart"></canvas>
            </div>
            
        </body>
        </html>
"""
    
    return html
