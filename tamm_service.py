import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Configuration
NUM_TICKETS = 4000
DAYS_TO_GENERATE = 14 # 2 weeks of data

# Dimensions
CENTERS = [
    'TAMM - Abu Dhabi Main (Airport Rd)',
    'TAMM - Al Ain Center',
    'TAMM - Al Dhafra',
    'TAMM - Yas Mall',
    'TAMM - Musaffah'
]

SERVICES = [
    'Vehicle Licensing', 'Traffic Fines Payment', 
    'Golden Visa Application', 'Tawtheeq (Tenancy)', 
    'Trade License Renewal', 'Social Support Request'
]

def get_wait_time_logic(hour, active_staff):
    """
    Calculates wait time based on Time of Day (Peak hours) 
    and Number of Active Staff.
    """
    # Base wait time (random)
    base_wait = random.randint(2, 10)
    
    # Peak Hour Logic (9 AM - 1 PM is busiest)
    is_peak = 9 <= hour <= 13
    
    if is_peak:
        congestion_factor = random.uniform(1.5, 3.0) # Wait times double or triple
    else:
        congestion_factor = 1.0 # Normal flow
        
    # Staffing Impact: Fewer staff (< 8) increases wait significantly
    staff_factor = 1.0
    if active_staff < 8:
        staff_factor = 1.5
    elif active_staff > 12:
        staff_factor = 0.7 # Fast moving queue
        
    final_wait = base_wait * congestion_factor * staff_factor
    return round(final_wait, 1)

def generate_tamm_data():
    data = []
    
    # Start date
    start_date = datetime.now() - timedelta(days=DAYS_TO_GENERATE)
    print(f"Generating {NUM_TICKETS} service tickets...")
    
    for _ in range(NUM_TICKETS):
        # --- Location & Service ---
        center = random.choice(CENTERS)
        service = random.choice(SERVICES)
        
        # --- Timestamp Logic ---
        # Randomize days
        day_offset = random.randint(0, DAYS_TO_GENERATE)
        # Randomize hour (8 AM to 4 PM usually)
        hour = random.randint(8, 16) 
        minute = random.randint(0, 59)
        
        arrival_time = start_date + timedelta(days=day_offset)
        arrival_time = arrival_time.replace(hour=hour, minute=minute, second=0)
        
        # --- Resource Allocation (Staff) ---
        # Randomly assign how many counters were open (5 to 15)
        active_counters = random.randint(5, 15)
        
        # --- Wait Time Calculation ---
        wait_time = get_wait_time_logic(hour, active_counters)
        
        # --- Service Duration ---
        # Complex services (Golden Visa) take longer than simple ones (Fines)
        if service in ['Golden Visa Application', 'Trade License Renewal']:
            service_duration = random.randint(15, 45)
        else:
            service_duration = random.randint(3, 10)
            
        # --- Satisfaction Score ---
        # If wait time > 30 mins, happiness drops fast
        if wait_time < 10:
            rating = random.choices([5, 4], weights=[80, 20])[0]
        elif wait_time < 30:
            rating = random.choices([4, 3], weights=[60, 40])[0]
        else:
            rating = random.choices([2, 1], weights=[40, 60])[0]
            
        # --- Ticket ID ---
        # e.g., Q-1045
        ticket_id = f"Q-{fake.random_int(min=1000, max=9999)}"

        data.append({
            'Ticket_ID': ticket_id,
            'Date': arrival_time.strftime('%Y-%m-%d'),
            'Arrival_Time': arrival_time.strftime('%H:%M'),
            'Center_Location': center,
            'Service_Type': service,
            'Active_Counters': active_counters,
            'Wait_Time_Minutes': wait_time,
            'Service_Duration_Minutes': service_duration,
            'Citizen_Satisfaction_Rating': rating
        })

    return pd.DataFrame(data)

def main():
    df = generate_tamm_data()
    
    # Sort by Date and Time
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(by=['Date', 'Arrival_Time']).reset_index(drop=True)
    
    filename = 'tamm_service_center_dummy.csv'
    df.to_csv(filename, index=False)
    
    print(f"Success! Dataset generated: {filename}")
    print(f"Shape: {df.shape}")
    print("\nFirst 5 rows preview:")
    print(df.head())
    print("\nAverage Wait Time by Center:")
    print(df.groupby('Center_Location')['Wait_Time_Minutes'].mean())

if __name__ == "__main__":
    main()