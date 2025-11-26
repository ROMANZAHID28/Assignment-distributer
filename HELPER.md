# Student Guide: Building Smart Data Apps with Streamlit

Welcome to your coding assignment! Your goal is to transform raw CSV data into an interactive "Smart Data App."

This guide provides the helper functions and code snippets you need to manipulate data with Pandas and build UI elements with Streamlit.

## Part 1: The Essentials
Every app you build needs to start with these steps.

1. Imports & Setup

    ```
    import streamlit as st
    import pandas as pd

    # Set page title
    st.set_page_config(page_title="My Smart Dashboard", layout="wide")
    ```

2. Loading Data (with Caching)

    Why Cache? @st.cache_data keeps the app fast by loading the CSV only once, rather than reloading it every time you click a button.
    
    ```
    @st.cache_data
    def load_data(filename):
    df = pd.read_csv(filename)
    return df
    # Usage
    df = load_data('your_file_name.csv')
    ```

## Part 2: Data Manipulation (Pandas)
1. Filtering Data
    
    You will need to filter data based on User Inputs (Sliders/Dropdowns).
    
    Single Condition:
    ```
    # Filter rows where 'Wait_Time_Minutes' is greater than 30
    filtered_df = df[df['Wait_Time_Minutes'] > 30]
    ```
    Multiple Conditions (AND logic):
    
    Use & for AND. Wrap each condition in parentheses ().
    ```
    # Filter for specific Zone AND High Footfall
    filtered_df = df[
    (df['Zone'] == 'Town Square') & 
    (df['Footfall_Count'] > 200)
    ]
    ```
2. Aggregation (Grouping): 

    Useful for charts comparing categories (e.g., Average Wait Time per Center).
    
    ```
    # Calculate Average Wait Time by Center
    avg_wait_by_center = df.groupby('Center_Location')['Wait_Time_Minutes'].mean()
    ```
## Part 3: Streamlit Widgets & Charts
1. Input Widgets (The "Modify Filter" Tasks)
    
    Slider (Ranges): Good for Time, Delays, or Thresholds.
    ```
    # Returns a single number
    max_delay = st.slider("Select Max Delay (Minutes)", min_value=0, max_value=300, value=60)
    ```

    Number Input: Precise input, good for Pressure or Inventory limits.
    ```
    min_pressure = st.number_input("Minimum Pressure Threshold", value=800)
    ```
2. Visualizations (The "Modify Chart" Tasks)

    Bar Chart (Comparisons):
    ```
    st.bar_chart(df, x='Center_Location', y='Wait_Time_Minutes')
    ```
    Line Chart (Trends over time):
    ```
    st.line_chart(df, x='Timestamp', y='Pressure_PSI')
    ```
    Scatter Chart (Correlations): Good for checking Footfall vs. Inventory.
    ```
    st.scatter_chart(df, x='Footfall_Count', y='Inventory_Level_Pct')
    ```

## Part 4: Implementing "Smart Features"

A "Smart Feature" is simply a Python function that takes data as input and returns a decision or alert.

Template:
```
def smart_logic_function(value1, value2):
    if value1 > 100 and value2 < 50:
        return "🔴 CRITICAL ALERT"
    elif value1 > 50:
        return "⚠️ Warning"
    else:
        return "✅ Normal"

# Applying it to your app
status = smart_logic_function(current_pressure, current_flow)
st.write(status)
```

## Part 5: Project-Specific Cheat Sheet
Here are specific hints for your assigned project tasks.

### ✈️ Project 1: Aviation (Flight Ops)

Task: Compensation CalculatorLogic: If delay > 120 minutes, passenger gets a voucher.
```
# 1. The Slider
delay_filter = st.slider("Filter by Max Delay", 0, 500, 120)

# 2. Filter the Data
filtered_flights = df[df['Departure_Delay_Minutes'] <= delay_filter]

# 3. Smart Feature Logic
def check_compensation(delay_mins):
    if delay_mins > 120:
        return "💰 Eligible for Voucher"
    else:
        return "No Compensation"

# 4. Displaying it (Example for one flight)
st.write(check_compensation(150)) 

# Output: Eligible
```

### 🛢️ Project 2: Energy (Pipeline)

Task: Leak Detection AlertLogic: Low Pressure + High Flow = Leak? (Or Low Pressure + Low Flow depending on physics, check your requirements).

```
# 1. The Inputs
pressure_threshold = st.number_input("Pressure Threshold", 800)

# 2. The Chart
st.line_chart(df, x='Timestamp', y='Pressure_PSI', color='Pipeline_Name')

# 3. Smart Feature Logic
def detect_leak(pressure, flow):
    if pressure < 800 and flow > 5100:
        return "🚨 CRITICAL LEAK DETECTED"
    return "System Stable"

```

### 🏛️ Project 3: Smart Gov (Service Center)

Task: Staff RecommenderLogic: If wait time is high, add staff.
```
# 1. The Filter
wait_filter = st.slider("Show Centers with Wait Time > X", 0, 60, 30)
high_wait_df = df[df['Wait_Time_Minutes'] > wait_filter]

# 2. The Chart
st.bar_chart(high_wait_df, x='Center_Location', y='Wait_Time_Minutes')

# 3. Smart Feature Logic
def recommend_staff(wait_time):
    if wait_time > 45:
        return "📢 ACTION: Deploy +2 Agents"
    elif wait_time > 30:
        return "📢 ACTION: Deploy +1 Agent"
    else:
        return "Staffing Adequate"
```

### 🛍️ Project 4: Retail (Yas Mall)

Task: Flash Sale TriggerLogic: High Traffic but High Inventory = Opportunity to sell.
```
# 1. The Filter
traffic_threshold = st.number_input("Min Footfall for Analysis", value=100)
df_filtered = df[df['Footfall_Count'] < traffic_threshold]

# 2. The Chart (Scatter)
st.scatter_chart(df, x='Footfall_Count', y='Inventory_Level_Pct')

# 3. Smart Feature Logic
def flash_sale_engine(footfall, inventory):
    if footfall < 200 and inventory > 70:
        return "📲 TRIGGER: Send 20% Push Notification"
    return "No Action Needed"
```