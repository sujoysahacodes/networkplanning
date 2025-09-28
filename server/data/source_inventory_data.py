# Enhanced Source Data with SKU, Day, Hour, Inventory Tracking
# As per user specifications: SKU, Day Number, Hour Number, Beginning Inventory, 
# Receipts, Production Qty, Total Inventory, Source ID

from datetime import datetime, timedelta
import random

# SKU definitions for SAL products
SKUS = [
    'SAL-LAGER-12OZ',
    'SAL-LIGHT-12OZ', 
    'SAL-IPA-12OZ',
    'SAL-WHEAT-12OZ',
    'SAL-STOUT-12OZ',
    'SAL-PILSNER-12OZ'
]

def generate_source_inventory_data():
    """Generate detailed source inventory data with all 8 required fields"""
    source_inventory_data = []
    unique_combinations = set()  # Track unique combinations to prevent duplicates
    
    # Current date for D0 (today)
    base_date = datetime(2025, 9, 28)
    
    # Process each brewery as a source
    from .breweries_real import BREWERIES
    for brewery in BREWERIES:
        source_id = f"SAL-{brewery['brewery_id']}"
        
        # Generate data for 7 days (D0 to D6)
        for day_num in range(7):
            current_date = base_date + timedelta(days=day_num)
            day_label = f"D{day_num}"
            
            # For each SKU
            for sku in SKUS:
                # Starting inventory for the day (beginning of D0 H0)
                if day_num == 0:
                    day_start_inventory = random.randint(5000, 15000)  # Cases
                else:
                    # Carry over from previous day's last hour
                    prev_day_data = [d for d in source_inventory_data 
                                   if d['source_id'] == source_id and d['sku'] == sku and d['day_number'] == f"D{day_num-1}"]
                    if prev_day_data:
                        day_start_inventory = prev_day_data[-1]['inventory']  # Last hour of previous day
                    else:
                        day_start_inventory = random.randint(5000, 15000)
                
                # Generate hourly data for each day (24 hours)
                current_inventory = day_start_inventory
                
                for hour in range(24):
                    hour_label = f"H{hour:02d}"
                    
                    # Beginning inventory for this hour
                    beginning_inventory = current_inventory
                    
                    # Receipts (breweries don't receive from other sources, so 0)
                    receipts = 0
                    
                    # Production quantity (varies by hour and brewery capacity)
                    if 6 <= hour <= 22:  # Production hours (6 AM to 10 PM)
                        base_production = brewery['annual_capacity_barrels'] * 31 / 365 / 16  # Divide by 16 production hours
                        production_qty = int(base_production * random.uniform(0.8, 1.2) / len(SKUS))  # Split among SKUs
                    else:
                        production_qty = 0  # No production during night hours
                    
                    # Total inventory = beginning + receipts + production
                    total_inventory = beginning_inventory + receipts + production_qty
                    
                    # Some inventory might be shipped out during the day
                    if 8 <= hour <= 18:  # Shipping hours
                        shipped_out = random.randint(0, int(total_inventory * 0.1))  # Ship up to 10%
                        total_inventory -= shipped_out
                    
                    # Create unique combination key
                    unique_key = f"{sku}|{source_id}|{day_label}|{hour_label}"
                    
                    # Only add if combination doesn't exist
                    if unique_key not in unique_combinations:
                        unique_combinations.add(unique_key)
                        source_inventory_data.append({
                            'sku': sku,                                    # 1. SKU
                            'day_number': day_label,                       # 2. Day Number (D0, D1, etc.)
                            'hour_number': hour_label,                     # 3. Hour Number (H00, H01, etc.)
                            'beginning_inventory': beginning_inventory,     # 4. Beginning inventory
                            'receipts': receipts,                          # 5. Receipts (0 for breweries)
                            'production_qty': production_qty,              # 6. Production quantity
                            'inventory': total_inventory,                  # 7. Total inventory
                            'source_id': source_id                         # 8. Source ID
                        })
                    
                    # Update current inventory for next hour
                    current_inventory = total_inventory
    
    # Process each distribution center as a source
    from .distribution_centers import DISTRIBUTION_CENTERS
    for dc in DISTRIBUTION_CENTERS:
        source_id = f"SAL-{dc['dc_id']}"
        
        # Generate data for 7 days (D0 to D6)
        for day_num in range(7):
            current_date = base_date + timedelta(days=day_num)
            day_label = f"D{day_num}"
            
            # For each SKU
            for sku in SKUS:
                # Starting inventory for the day
                if day_num == 0:
                    day_start_inventory = random.randint(10000, 25000)  # Cases (DCs have more inventory)
                else:
                    # Carry over from previous day
                    prev_day_data = [d for d in source_inventory_data 
                                   if d['source_id'] == source_id and d['sku'] == sku and d['day_number'] == f"D{day_num-1}"]
                    if prev_day_data:
                        day_start_inventory = prev_day_data[-1]['inventory']
                    else:
                        day_start_inventory = random.randint(10000, 25000)
                
                # Generate hourly data
                current_inventory = day_start_inventory
                
                for hour in range(24):
                    hour_label = f"H{hour:02d}"
                    
                    # Beginning inventory for this hour
                    beginning_inventory = current_inventory
                    
                    # Receipts (DCs receive from breweries)
                    if 6 <= hour <= 20:  # Receiving hours
                        daily_receipts = dc['capacity_cases_millions'] * 1000000 / 365  # Daily receiving capacity
                        hourly_receipts = daily_receipts / 14  # Divide by 14 receiving hours
                        receipts = int(hourly_receipts * random.uniform(0.5, 1.5) / len(SKUS))  # Split among SKUs
                    else:
                        receipts = 0
                    
                    # Production quantity (DCs don't produce, so 0)
                    production_qty = 0
                    
                    # Total inventory = beginning + receipts + production
                    total_inventory = beginning_inventory + receipts + production_qty
                    
                    # Some inventory shipped out to wholesalers
                    if 8 <= hour <= 18:  # Shipping hours
                        shipped_out = random.randint(0, int(total_inventory * 0.15))  # Ship up to 15%
                        total_inventory -= shipped_out
                    
                    # Create unique combination key
                    unique_key = f"{sku}|{source_id}|{day_label}|{hour_label}"
                    
                    # Only add if combination doesn't exist
                    if unique_key not in unique_combinations:
                        unique_combinations.add(unique_key)
                        source_inventory_data.append({
                            'sku': sku,                                    # 1. SKU
                            'day_number': day_label,                       # 2. Day Number (D0, D1, etc.)
                            'hour_number': hour_label,                     # 3. Hour Number (H00, H01, etc.)
                            'beginning_inventory': beginning_inventory,     # 4. Beginning inventory
                            'receipts': receipts,                          # 5. Receipts (from breweries)
                            'production_qty': production_qty,              # 6. Production quantity (0 for DCs)
                            'inventory': total_inventory,                  # 7. Total inventory
                            'source_id': source_id                         # 8. Source ID
                        })
                    
                    # Update current inventory for next hour
                    current_inventory = total_inventory
    
    # Validation logging
    total_expected = len(SKUS) * 7 * 24 * (len(BREWERIES) + len(DISTRIBUTION_CENTERS))  # Expected total records
    actual_records = len(source_inventory_data)
    unique_keys = len(unique_combinations)
    
    print(f"📊 Source Inventory Data Generation Complete:")
    print(f"   Expected Records: {total_expected:,}")
    print(f"   Actual Records: {actual_records:,}")
    print(f"   Unique Combinations: {unique_keys:,}")
    print(f"   Sources: {len(BREWERIES)} breweries + {len(DISTRIBUTION_CENTERS)} DCs = {len(BREWERIES) + len(DISTRIBUTION_CENTERS)}")
    print(f"   SKUs: {len(SKUS)}")
    print(f"   Days: 7 (D0-D6)")
    print(f"   Hours: 24 (H00-H23)")
    
    return source_inventory_data

# Generate the detailed source inventory data
SOURCE_INVENTORY_DATA = generate_source_inventory_data()

def validate_data_uniqueness():
    """Validate that all records have unique SKU-Source-Day-Hour combinations"""
    unique_combinations = set()
    duplicates = []
    
    for record in SOURCE_INVENTORY_DATA:
        key = f"{record['sku']}|{record['source_id']}|{record['day_number']}|{record['hour_number']}"
        if key in unique_combinations:
            duplicates.append(key)
        else:
            unique_combinations.add(key)
    
    return {
        'total_records': len(SOURCE_INVENTORY_DATA),
        'unique_combinations': len(unique_combinations),
        'duplicates': duplicates,
        'is_valid': len(duplicates) == 0
    }

# Helper functions for data analysis
def get_source_data_by_day(source_id, day_number):
    """Get all data for a specific source and day"""
    return [d for d in SOURCE_INVENTORY_DATA 
            if d['source_id'] == source_id and d['day_number'] == day_number]

def get_source_data_by_sku(source_id, sku):
    """Get all data for a specific source and SKU"""
    return [d for d in SOURCE_INVENTORY_DATA 
            if d['source_id'] == source_id and d['sku'] == sku]

def get_current_inventory_summary():
    """Get current inventory summary (D0 H23 - end of today)"""
    current_data = [d for d in SOURCE_INVENTORY_DATA 
                   if d['day_number'] == 'D0' and d['hour_number'] == 'H23']
    
    summary = {}
    for data in current_data:
        source_id = data['source_id']
        if source_id not in summary:
            summary[source_id] = {'total_inventory': 0, 'skus': {}}
        
        summary[source_id]['total_inventory'] += data['inventory']
        summary[source_id]['skus'][data['sku']] = data['inventory']
    
    return summary

def get_production_forecast(days=7):
    """Get production forecast for next N days"""
    forecast = {}
    for day_num in range(days):
        day_label = f"D{day_num}"
        day_production = [d for d in SOURCE_INVENTORY_DATA 
                         if d['day_number'] == day_label and d['production_qty'] > 0]
        
        total_production = sum(d['production_qty'] for d in day_production)
        forecast[day_label] = total_production
    
    return forecast