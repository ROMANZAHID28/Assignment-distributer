import pandas as pd
import random
import uuid
from datetime import datetime, timedelta

# Configuration
DAYS_OF_DATA = 30  # Generate 1 month of hourly data
HOURS_PER_DAY = 24

# Pipeline Configuration
# Pipelines with their standard operating pressures (PSI) and Flow Rates (Barrels Per Hour)
PIPELINES = {
    'Habshan-Fujairah (Crude)': {'base_pressure': 1200, 'base_flow': 50000},
    'Bab-Ruwais (Crude)': {'base_pressure': 950, 'base_flow': 35000},
    'Asab-Habshan (Gas)': {'base_pressure': 1400, 'base_flow': 42000}
}

# Define segments (sensors) along the pipeline (e.g., every 50km)
SEGMENTS_PER_PIPELINE = 5 

def generate_pipeline_data():
    data = []
    
    # Start date: 30 days ago
    start_date = datetime.now() - timedelta(days=DAYS_OF_DATA)
    
    print(f"Generating {DAYS_OF_DATA} days of hourly sensor readings...")

    # Iterate through each pipeline
    for pipeline_name, specs in PIPELINES.items():
        base_p = specs['base_pressure']
        base_f = specs['base_flow']
        
        # Create sensors for this pipeline
        sensors = [f"SN-{random.randint(1000, 9999)}" for _ in range(SEGMENTS_PER_PIPELINE)]
        
        # Iterate through each hour of the simulation period
        total_hours = DAYS_OF_DATA * HOURS_PER_DAY
        
        for hour_idx in range(total_hours):
            current_time = start_date + timedelta(hours=hour_idx)
            
            # External factor: Temperature fluctuates by time of day (hotter at noon)
            base_temp = 35 if 10 <= current_time.hour <= 16 else 25
            
            for i, sensor in enumerate(sensors):
                # Segment Location (just a label like KM-50, KM-100)
                segment_loc = f"KM-{(i+1)*50}"
                
                # --- Anomaly Injection Logic ---
                # 95% Normal, 3% Warning (High Pressure), 2% Critical (Leak/Drop)
                rand_val = random.random()
                
                if rand_val < 0.95:
                    # Normal Operations: Small fluctuations (+/- 2%)
                    pressure = base_p * random.uniform(0.98, 1.02)
                    flow = base_f * random.uniform(0.98, 1.02)
                    temp = base_temp + random.uniform(-2, 2)
                    status = "Normal"
                    alert = "None"
                    
                elif rand_val < 0.98:
                    # Over-Pressure Event (Blockage/Heat)
                    pressure = base_p * random.uniform(1.05, 1.10) # High Pressure
                    flow = base_f * random.uniform(0.85, 0.95) # Flow might drop
                    temp = base_temp + random.uniform(2, 5)
                    status = "Warning"
                    alert = "High Pressure Detected"
                    
                else:
                    # LEAK SIMULATION (Critical)
                    # Significant Pressure Drop AND Flow Drop
                    pressure = base_p * random.uniform(0.70, 0.85) 
                    flow = base_f * random.uniform(0.60, 0.80)
                    temp = base_temp # Temp might not change much immediately
                    status = "Critical"
                    alert = "Potential Leak / Rupture"

                # Add record
                data.append({
                    'Reading_ID': str(uuid.uuid4())[:8],
                    'Timestamp': current_time.strftime('%Y-%m-%d %H:%M:%S'),
                    'Pipeline_Name': pipeline_name,
                    'Segment_Location': segment_loc,
                    'Sensor_ID': sensor,
                    'Pressure_PSI': round(pressure, 1),
                    'Flow_Rate_BPH': round(flow, 1),
                    'Temperature_C': round(temp, 1),
                    'Operational_Status': status,
                    'Alert_Message': alert
                })

    return pd.DataFrame(data)

def main():
    df = generate_pipeline_data()
    
    # Save to CSV
    filename = 'adnoc_pipeline_integrity_dummy.csv'
    df.to_csv(filename, index=False)
    
    print(f"Success! Dataset generated: {filename}")
    print(f"Shape: {df.shape}")
    print("\nFirst 5 rows preview:")
    print(df.head())
    print("\nStatus Distribution:")
    print(df['Operational_Status'].value_counts())

if __name__ == "__main__":
    main()