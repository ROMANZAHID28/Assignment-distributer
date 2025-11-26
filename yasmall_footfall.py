import pandas as pd
import random
from datetime import datetime, timedelta

# Configuration
DAYS_TO_GENERATE = 7  # One week of data (covers weekday vs weekend)
HOURS_PER_DAY = 13    # Mall hours: 10 AM to 11 PM

# Dimensions
ZONES = {
    'Town Square': ['Zara', 'H&M', 'Sephora', 'Adidas'],
    'Luxury Court': ['Gucci', 'Cartier', 'Louis Vuitton', 'Rolex'],
    'Family Wing': ['Virgin Megastore', 'Lego', 'Pottery Barn', 'Mothercare']
}

def get_footfall_logic(hour, day_of_week, zone):
    """
    Calculates footfall based on hour, weekend status, and zone popularity.
    """
    # Base traffic varies by zone type
    if zone == 'Town Square':
        base = random.randint(200, 400) # High traffic
    elif zone == 'Luxury Court':
        base = random.randint(30, 80)   # Low traffic, high value
    else:
        base = random.randint(100, 250) # Moderate

    # Weekend Multiplier (Fri/Sat/Sun)
    is_weekend = day_of_week in [4, 5, 6] # 4=Fri, 5=Sat, 6=Sun (Python dates)
    weekend_factor = 1.8 if is_weekend else 1.0
    
    # Time of Day Multiplier (Peak is 6 PM - 9 PM)
    if 18 <= hour <= 21:
        time_factor = 2.0
    elif 13 <= hour <= 17:
        time_factor = 1.2
    else:
        time_factor = 0.6 # Morning lull
        
    return int(base * weekend_factor * time_factor)

def generate_mall_data():
    data = []
    start_date = datetime.now().replace(hour=10, minute=0, second=0, microsecond=0) - timedelta(days=DAYS_TO_GENERATE)
    
    print(f"Generating {DAYS_TO_GENERATE} days of mall traffic data...")

    # Iterate through days
    for day in range(DAYS_TO_GENERATE):
        current_day = start_date + timedelta(days=day)
        weekday = current_day.weekday() # 0=Mon, 6=Sun
        
        # Iterate through zones and stores
        for zone, stores in ZONES.items():
            for store in stores:
                
                # Initialize inventory for the day (starts random, depletes)
                current_inventory = random.uniform(40, 100) 
                
                # Iterate through operating hours (10 AM - 11 PM)
                for hour_offset in range(HOURS_PER_DAY):
                    timestamp = current_day + timedelta(hours=hour_offset)
                    current_hour = timestamp.hour
                    
                    # --- Footfall Logic ---
                    footfall = get_footfall_logic(current_hour, weekday, zone)
                    
                    # --- Conversion & Revenue Logic ---
                    # Luxury converts less often but higher value
                    if zone == 'Luxury Court':
                        conversion_rate = random.uniform(0.02, 0.05)
                        avg_ticket = random.uniform(3000, 15000)
                    else:
                        conversion_rate = random.uniform(0.15, 0.30)
                        avg_ticket = random.uniform(150, 500)
                    
                    transactions = int(footfall * conversion_rate)
                    revenue = transactions * avg_ticket
                    
                    # --- Inventory Logic ---
                    # Inventory drops based on sales, restocks randomly at night
                    current_inventory -= (transactions * 0.05) # Sales deplete stock
                    if current_inventory < 10:
                        current_inventory += 50 # Emergency restock
                    
                    # --- Opportunity Logic (The "Flash Sale" Trigger) ---
                    # We want High Footfall (>150) AND High Inventory (>70%)
                    # OR Low Inventory (<20%) -> "Clearance Warning"
                    
                    opportunity = "Normal Operations"
                    if footfall > 200 and current_inventory > 70:
                        opportunity = "🔥 FLASH SALE OPPORTUNITY"
                    elif footfall > 200 and current_inventory < 30:
                        opportunity = "⚠️ MISSED SALES (Low Stock)"
                    elif footfall < 50 and current_inventory > 80:
                        opportunity = "Dead Stock Risk"

                    data.append({
                        'Timestamp': timestamp.strftime('%Y-%m-%d %H:%M'),
                        'Date': timestamp.strftime('%Y-%m-%d'),
                        'Hour': current_hour,
                        'Zone': zone,
                        'Store_Name': store,
                        'Footfall_Count': footfall,
                        'Inventory_Level_Pct': round(current_inventory, 1),
                        'Conversion_Rate_Pct': round(conversion_rate * 100, 1),
                        'Hourly_Revenue_AED': round(revenue, 2),
                        'Marketing_Action': opportunity
                    })

    return pd.DataFrame(data)

def main():
    df = generate_mall_data()
    
    filename = 'yas_mall_marketing_dummy.csv'
    df.to_csv(filename, index=False)
    
    print(f"Success! Dataset generated: {filename}")
    print(f"Shape: {df.shape}")
    print("\nFirst 5 rows preview:")
    print(df.head())
    print("\nTop Marketing Opportunities:")
    print(df['Marketing_Action'].value_counts())

if __name__ == "__main__":
    main()