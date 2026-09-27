# ==========================================
# AI WEATHER PREDICTION SYSTEM
# AI Semester 5 Practical
# ==========================================

# Import time library
import time

# Display Program Title
print("=" * 55)
print("         AI WEATHER PREDICTION SYSTEM")
print("=" * 55)

# Get user input
city = input("Enter City Name : ")

# Get temperature
temperature = float(input("Enter Current Temperature (°C): "))

print("\nCollecting weather data...")
time.sleep(2)

print("AI is analyzing the weather...\n")
time.sleep(2)

# Predict Weather
if temperature >= 35:
    weather = "Sunny"
    suggestion = "Wear light clothes and drink plenty of water."

elif temperature >= 25:
    weather = "Cloudy"
    suggestion = "Weather is pleasant. You can go outside."

elif temperature >= 15:
    weather = "Rainy"
    suggestion = "Carry an umbrella or raincoat."

else:
    weather = "Cold"
    suggestion = "Wear warm clothes."

# Display Result
print("=" * 40)
print(" WEATHER PREDICTION RESULT")
print("=" * 40)

print("City Name        :", city)
print("Temperature      :", temperature, "°C")
print("Predicted Weather:", weather)
print("Suggestion       :", suggestion)

print("\nPrediction Completed Successfully.")
