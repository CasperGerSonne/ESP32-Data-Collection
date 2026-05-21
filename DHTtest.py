import machine
import dht
import time

# Initialize DHT22
dht_pin = machine.Pin(4)  # Use the GPIO pin connected to the DHT22 DATA pin


# Timer callback function
def read_dht(timer):
    try:
        # Read sensor data
        sensor = dht.DHT22(dht_pin)
        sensor.measure()
        temperature = sensor.temperature()  # Celsius
        humidity = sensor.humidity()        # Percentage

        # Print values
        print(f"Temperature: {temperature:.2f}°C, Humidity: {humidity:.2f}%")
    except Exception as e:
        print("Failed to read sensor:", e)

# Set up a Timer to read the sensor periodically
timer = machine.Timer(0)  # Timer 0
timer.init(period=5000, mode=machine.Timer.PERIODIC, callback=read_dht)  # Every 5 seconds

# Keep the program running

