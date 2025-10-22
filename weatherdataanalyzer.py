import pandas as pd

def analyze_weather():
    try:
        data = pd.read_csv("weather_data.csv")
    except FileNotFoundError:
        print("⚠️ File not found! Please place 'weather_data.csv' in the same folder.")
        return

    print("\n--- WEATHER DATA SUMMARY ---")
    print(data.describe())

    print("\nHighest Temperature Day:")
    print(data.loc[data["Temperature"].idxmax()])

    print("\nAverage Humidity:", round(data["Humidity"].mean(), 2))
    print("Days above 35°C:", (data["Temperature"] > 35).sum())

if __name__ == "__main__":
    print("📊 Weather Data Analyzer")
    analyze_weather()
