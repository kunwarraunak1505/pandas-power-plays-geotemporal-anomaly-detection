import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import zscore

# Generate synthetic geospatial data
np.random.seed(42)
data = {
    'timestamp': pd.to_datetime(['2024-01-01', '2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02', '2024-01-02', '2024-01-03', '2024-01-03', '2024-01-03', '2024-01-04', '2024-01-04', '2024-01-04']),
    'latitude': np.random.uniform(30, 40, 12),
    'longitude': np.random.uniform(-100, -90, 12),
    'value': np.random.randint(10, 100, 12)
}
df = pd.DataFrame(data)

# Introduce an anomaly
df.loc[5, 'value'] = 500

# Group data by day and location for anomaly detection
df['day'] = df['timestamp'].dt.date
df['location'] = df['latitude'].astype(str) + ',' + df['longitude'].astype(str)
daily_data = df.groupby(['day', 'location'])['value'].mean().reset_index()

# Apply Z-score anomaly detection
daily_data['zscore'] = zscore(daily_data['value'])
daily_data['anomaly'] = np.abs(daily_data['zscore']) > 2

# Visualization
plt.figure(figsize=(10, 6))
plt.scatter(daily_data['day'], daily_data['value'], c=daily_data['anomaly'].map({True: 'red', False: 'blue'}))
plt.xlabel('Day')
plt.ylabel('Value')
plt.title('Spatiotemporal Anomaly Detection')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


#Error Handling for empty dataframe
if df.empty:
    print("Error: Input DataFrame is empty. Cannot perform anomaly detection.")
    exit(1)

#Error Handling for missing columns
required_cols = ['timestamp', 'latitude', 'longitude', 'value']
if not all(col in df.columns for col in required_cols):
    print(f"Error: DataFrame must contain columns: {required_cols}")
    exit(1)

#Check for non-numeric values in 'value' column
if not pd.api.types.is_numeric_dtype(df['value']):
    print("Error: 'value' column must be numeric.")
    exit(1)

#Check for invalid date format
try:
    pd.to_datetime(df['timestamp'])
except ValueError:
    print("Error: Invalid date format in 'timestamp' column.")
    exit(1)