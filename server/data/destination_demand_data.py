# Enhanced Destination Demand Data for Wholesalers
# As per user specifications: wholesaler_identifier, day_number, day_of_week, 
# beginning_inventory, daily_receipts, min_stock, max_stock

from datetime import datetime, timedelta
import random
import calendar

def generate_destination_demand_data():
    """Generate detailed destination demand data with all 7 required fields"""
    destination_demand_data = []
    unique_combinations = set()  # Track unique combinations to prevent duplicates
    
    # Current date for D0 (today) - September 28, 2025 (Saturday)
    base_date = datetime(2025, 9, 28)
    
    # Import wholesalers data
    from .wholesalers_real import WHOLESALERS
    
    # Process each wholesaler as a destination
    for wholesaler in WHOLESALERS:
        wholesaler_identifier = f"SAL-WH-{wholesaler['wholesaler_id']}"
        
        # Base parameters for this wholesaler
        annual_volume = wholesaler['annual_volume_cases']
        daily_average_demand = annual_volume / 365
        
        # Calculate min/max stock levels based on wholesaler size and type
        if wholesaler['distributor_type'] == 'national':
            min_stock_days = 3  # 3 days of inventory
            max_stock_days = 14  # 2 weeks of inventory
        elif wholesaler['distributor_type'] == 'regional':
            min_stock_days = 2  # 2 days of inventory
            max_stock_days = 10  # 10 days of inventory
        else:  # local
            min_stock_days = 1  # 1 day of inventory
            max_stock_days = 7   # 1 week of inventory
        
        min_stock_base = int(daily_average_demand * min_stock_days)
        max_stock_base = int(daily_average_demand * max_stock_days)
        
        # Generate data for 7 days (D0 to D6)
        current_inventory = int(daily_average_demand * random.uniform(4, 8))  # Start with 4-8 days of inventory
        
        for day_num in range(7):
            current_date = base_date + timedelta(days=day_num)
            day_label = f"D{day_num}"
            day_of_week = calendar.day_name[current_date.weekday()]
            
            # Beginning inventory for this day
            beginning_inventory = current_inventory
            
            # Daily receipts planning based on day of week and demand patterns
            if day_of_week in ['Monday', 'Tuesday', 'Wednesday', 'Thursday']:
                # Higher receipts on weekdays
                base_receipts = daily_average_demand * random.uniform(0.8, 1.2)
            elif day_of_week in ['Friday']:
                # Friday - prepare for weekend demand
                base_receipts = daily_average_demand * random.uniform(1.0, 1.4)
            else:  # Weekend
                # Lower receipts on weekends
                base_receipts = daily_average_demand * random.uniform(0.3, 0.7)
            
            daily_receipts = int(base_receipts)
            
            # Adjust min/max stock based on day of week and seasonal factors
            day_multiplier = 1.0
            if day_of_week in ['Friday', 'Saturday']:
                day_multiplier = 1.2  # Higher stock needed for weekends
            elif day_of_week in ['Sunday', 'Monday']:
                day_multiplier = 0.9  # Lower stock needed at week start
            
            min_stock = int(min_stock_base * day_multiplier)
            max_stock = int(max_stock_base * day_multiplier)
            
            # Create unique combination key
            unique_key = f"{wholesaler_identifier}|{day_label}"
            
            # Only add if combination doesn't exist
            if unique_key not in unique_combinations:
                unique_combinations.add(unique_key)
                destination_demand_data.append({
                    'wholesaler_identifier': wholesaler_identifier,        # 1. Wholesaler identifier
                    'day_number': day_label,                              # 2. Day number (D0, D1, etc.)
                    'day_of_week': day_of_week,                          # 3. Day of week
                    'beginning_inventory': beginning_inventory,           # 4. Beginning inventory
                    'daily_receipts': daily_receipts,                    # 5. Daily receipts planned
                    'min_stock': min_stock,                              # 6. Minimum stock level
                    'max_stock': max_stock                               # 7. Maximum stock level
                })
            
            # Simulate daily inventory movement for next day's beginning inventory
            daily_sales = int(daily_average_demand * random.uniform(0.7, 1.3))
            current_inventory = beginning_inventory + daily_receipts - daily_sales
            
            # Ensure inventory doesn't go negative
            if current_inventory < 0:
                current_inventory = int(min_stock * 0.5)
    
    # Validation logging
    total_expected = len(WHOLESALERS) * 7  # Expected total records (wholesalers × days)
    actual_records = len(destination_demand_data)
    unique_keys = len(unique_combinations)
    
    print(f"📊 Destination Demand Data Generation Complete:")
    print(f"   Expected Records: {total_expected:,}")
    print(f"   Actual Records: {actual_records:,}")
    print(f"   Unique Combinations: {unique_keys:,}")
    print(f"   Wholesalers: {len(WHOLESALERS)}")
    print(f"   Days: 7 (D0-D6)")
    
    return destination_demand_data

# Generate the detailed destination demand data
DESTINATION_DEMAND_DATA = generate_destination_demand_data()

# Helper functions for data analysis
def get_wholesaler_demand_by_day(wholesaler_identifier, day_number):
    """Get demand data for a specific wholesaler and day"""
    return [d for d in DESTINATION_DEMAND_DATA 
            if d['wholesaler_identifier'] == wholesaler_identifier and d['day_number'] == day_number]

def get_demand_by_day_of_week(day_of_week):
    """Get all demand data for a specific day of the week"""
    return [d for d in DESTINATION_DEMAND_DATA 
            if d['day_of_week'] == day_of_week]

def get_wholesaler_weekly_demand(wholesaler_identifier):
    """Get all weekly demand data for a specific wholesaler"""
    return [d for d in DESTINATION_DEMAND_DATA 
            if d['wholesaler_identifier'] == wholesaler_identifier]

def get_current_demand_summary():
    """Get current demand summary (D0 - today)"""
    current_data = [d for d in DESTINATION_DEMAND_DATA 
                   if d['day_number'] == 'D0']
    
    summary = {
        'total_wholesalers': len(current_data),
        'total_beginning_inventory': sum(d['beginning_inventory'] for d in current_data),
        'total_daily_receipts': sum(d['daily_receipts'] for d in current_data),
        'total_min_stock': sum(d['min_stock'] for d in current_data),
        'total_max_stock': sum(d['max_stock'] for d in current_data),
        'average_stock_ratio': 0
    }
    
    if summary['total_max_stock'] > 0:
        summary['average_stock_ratio'] = round(
            (summary['total_beginning_inventory'] / summary['total_max_stock']) * 100, 1
        )
    
    return summary

def get_stock_alerts():
    """Get wholesalers with stock alerts (below min or above max)"""
    alerts = {
        'low_stock': [],
        'overstock': [],
        'optimal': []
    }
    
    current_data = [d for d in DESTINATION_DEMAND_DATA 
                   if d['day_number'] == 'D0']
    
    for data in current_data:
        inventory = data['beginning_inventory']
        min_stock = data['min_stock']
        max_stock = data['max_stock']
        
        if inventory < min_stock:
            alerts['low_stock'].append({
                'wholesaler': data['wholesaler_identifier'],
                'current': inventory,
                'min_required': min_stock,
                'shortage': min_stock - inventory
            })
        elif inventory > max_stock:
            alerts['overstock'].append({
                'wholesaler': data['wholesaler_identifier'],
                'current': inventory,
                'max_allowed': max_stock,
                'excess': inventory - max_stock
            })
        else:
            alerts['optimal'].append(data['wholesaler_identifier'])
    
    return alerts

def validate_demand_data_uniqueness():
    """Validate that all records have unique wholesaler-day combinations"""
    unique_combinations = set()
    duplicates = []
    
    for record in DESTINATION_DEMAND_DATA:
        key = f"{record['wholesaler_identifier']}|{record['day_number']}"
        if key in unique_combinations:
            duplicates.append(key)
        else:
            unique_combinations.add(key)
    
    return {
        'total_records': len(DESTINATION_DEMAND_DATA),
        'unique_combinations': len(unique_combinations),
        'duplicates': duplicates,
        'is_valid': len(duplicates) == 0
    }

def get_weekly_demand_forecast():
    """Get weekly demand forecast aggregated by day"""
    forecast = {}
    
    for day_num in range(7):
        day_label = f"D{day_num}"
        day_data = [d for d in DESTINATION_DEMAND_DATA 
                   if d['day_number'] == day_label]
        
        if day_data:
            forecast[day_label] = {
                'day_of_week': day_data[0]['day_of_week'],
                'total_receipts': sum(d['daily_receipts'] for d in day_data),
                'total_min_stock': sum(d['min_stock'] for d in day_data),
                'total_max_stock': sum(d['max_stock'] for d in day_data),
                'wholesaler_count': len(day_data)
            }
    
    return forecast