import pandas as pd

# 1. Create a sample weather DataFrame with Date, Min_Temp, and Max_Temp
data = {
    "Date": ["2026-10-21", "2026-10-22", "2026-10-23"],
    "Min_Temp": [18.5, 17.2, 19.0],
    "Max_Temp": [31.0, 29.5, 32.1],
}

df = pd.DataFrame(data)

# 2. Save the DataFrame to a CSV file
df.to_csv("weather_temps.csv", index=False)
print("Data saved to csv file/wheather details.csv")
