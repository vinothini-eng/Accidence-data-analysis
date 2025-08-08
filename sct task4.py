# Task 04 - Accident Data Analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('/Users/TEC/Desktop/New folder (3)/accident.csv')  
df.head()
# Basic Info
print(df.info())
print(df.describe())
print(df.isnull().sum())

# Drop missing values in key columns
# Check if the columns exist before dropping NaN
required_cols_for_dropna = ['Weather_Condition', 'Time']
if all(col in df.columns for col in required_cols_for_dropna):
    df = df.dropna(subset=required_cols_for_dropna)
else:
    print(f"Warning: Not all required columns for dropping NaN ({required_cols_for_dropna}) found in DataFrame.")


# Extract hour from time
# Check if 'Time' column exists and is not empty before converting to datetime
if 'Time' in df.columns and not df['Time'].empty:
    # Convert 'Time' column to datetime, coercing errors to NaT (Not a Time)
    df['Time_dt'] = pd.to_datetime(df['Time'], errors='coerce')
    # Drop rows where datetime conversion failed
    df.dropna(subset=['Time_dt'], inplace=True)
    # Extract hour from the valid datetime values
    df['Hour'] = df['Time_dt'].dt.hour
else:
    print("Warning: 'Time' column not found or is empty. Cannot extract hour.")
    df['Hour'] = None # Add 'Hour' column with None values if 'Time' is missing


# Plot accidents by hour
# Check if 'Hour' column exists and has non-null values before plotting
if 'Hour' in df.columns and df['Hour'].notna().any():
    sns.histplot(df['Hour'].dropna(), bins=24)
    plt.title("Accidents by Hour of Day")
    plt.xlabel("Hour")
    plt.ylabel("Number of Accidents")
    plt.show()
else:
    print("Cannot plot Accidents by Hour: 'Hour' column is missing or contains no valid data.")


# Accidents by Weather
# Check if 'Weather_Condition' column exists before plotting
if 'Weather_Condition' in df.columns:
    plt.figure(figsize=(10,5))
    # Ensure there are values to count before plotting
    if not df['Weather_Condition'].empty:
        sns.countplot(data=df, x='Weather_Condition', order=df['Weather_Condition'].value_counts().index[:10])
        plt.xticks(rotation=45)
        plt.title("Top 10 Weather Conditions during Accidents")
        plt.show()
    else:
        print("Cannot plot Accidents by Weather: 'Weather_Condition' column is empty.")
else:
    print("Cannot plot Accidents by Weather: 'Weather_Condition' column not found.")


# Accident Hotspot Map
if 'Latitude' in df.columns and 'Longitude' in df.columns:
    # Check if there are non-null values in Latitude and Longitude before plotting
    if df['Latitude'].notna().any() and df['Longitude'].notna().any():
        sns.scatterplot(data=df, x='Longitude', y='Latitude', alpha=0.3)
        plt.title("Accident Hotspots")
        plt.show()
    else:
        print("Cannot plot Accident Hotspots: 'Latitude' or 'Longitude' columns contain no valid data.")
else:
    print("Cannot plot Accident Hotspots: 'Latitude' or 'Longitude' columns not found.")