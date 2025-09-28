# SAL Destination Demand Data
# Daily wholesaler inventory management with all required columns
# Includes inventory levels, stock limits, and receipt planning

from datetime import datetime, timedelta

# Generate daily timestamps for demand planning
def generate_daily_timestamps(days=30):
    """Generate daily timestamps for demand planning period"""
    base_date = datetime(2025, 9, 27)
    return [(base_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days)]

def get_day_of_week(date_str):
    """Convert date string to day of week"""
    date_obj = datetime.strptime(date_str, '%Y-%m-%d')
    return date_obj.strftime('%A')

# Clean wholesaler inventory data with all required columns
WHOLESALER_INVENTORY_DATA = [
    # Southeast Region - RNDC Southeast - Day 0 (Today)
    {
        'wholesaler': 'SAL-WH-RNDC-SE',  # Primary wholesaler identifier
        'wholesaler_id': 'SAL-WH-RNDC-SE',
        'wholesaler_name': 'Republic National Distributing Company - Southeast',
        'region': 'Southeast',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 42000,  # Inventory at start of day
        'daily_receipts': 9000,        # Planned receipts for the day
        'min_stock': 15000,            # Minimum stock level
        'max_stock': 65000,            # Maximum stock capacity
        'demand_cases': 8500,          # Expected daily demand
        'forecast_cases': 8200,
        'ending_inventory': 42500,     # beginning_inventory + daily_receipts - demand_cases
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-ATL'
    },
    {
        'wholesaler': 'SAL-WH-RNDC-SE',
        'wholesaler_id': 'SAL-WH-RNDC-SE',
        'wholesaler_name': 'Republic National Distributing Company - Southeast',
        'region': 'Southeast',
        'sku': 'SAL-LIGHT-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 28000,
        'daily_receipts': 6500,
        'min_stock': 12000,
        'max_stock': 45000,
        'demand_cases': 6200,
        'forecast_cases': 6400,
        'ending_inventory': 28300,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-ATL'
    },
    
    # Midwest Region - RNDC Midwest - Day 0
    {
        'wholesaler': 'SAL-WH-RNDC-MW',
        'wholesaler_id': 'SAL-WH-RNDC-MW',
        'wholesaler_name': 'Republic National Distributing Company - Midwest',
        'region': 'Midwest',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 55000,
        'daily_receipts': 10200,
        'min_stock': 18000,
        'max_stock': 75000,
        'demand_cases': 9800,
        'forecast_cases': 9500,
        'ending_inventory': 55400,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-CHI'
    },
    {
        'wholesaler': 'SAL-WH-RNDC-MW',
        'wholesaler_id': 'SAL-WH-RNDC-MW',
        'wholesaler_name': 'Republic National Distributing Company - Midwest',
        'region': 'Midwest',
        'sku': 'SAL-LIGHT-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 38000,
        'daily_receipts': 7400,
        'min_stock': 14000,
        'max_stock': 52000,
        'demand_cases': 7100,
        'forecast_cases': 7300,
        'ending_inventory': 38300,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-CHI'
    },
    
    # Southwest Region - RNDC Southwest - Day 0
    {
        'wholesaler': 'SAL-WH-RNDC-SW',
        'wholesaler_id': 'SAL-WH-RNDC-SW',
        'wholesaler_name': 'Republic National Distributing Company - Southwest',
        'region': 'Southwest',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 48000,
        'daily_receipts': 11500,
        'min_stock': 16000,
        'max_stock': 70000,
        'demand_cases': 11200,
        'forecast_cases': 10800,
        'ending_inventory': 48300,
        'stock_level_status': 'near_min',  # Close to minimum stock
        'primary_source': 'SAL-DC-DAL'
    },
    
    # West Coast Region - Young's Market California - Day 0
    {
        'wholesaler': 'SAL-WH-YOUNG-CA',
        'wholesaler_id': 'SAL-WH-YOUNG-CA',
        'wholesaler_name': 'Young\'s Market Company - California',
        'region': 'West Coast',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 78000,
        'daily_receipts': 13200,
        'min_stock': 22000,
        'max_stock': 95000,
        'demand_cases': 12800,
        'forecast_cases': 12200,
        'ending_inventory': 78400,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-LA'
    },
    {
        'wholesaler': 'SAL-WH-YOUNG-CA',
        'wholesaler_id': 'SAL-WH-YOUNG-CA',
        'wholesaler_name': 'Young\'s Market Company - California',
        'region': 'West Coast',
        'sku': 'SAL-WEST-COAST-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 35000,
        'daily_receipts': 6000,
        'min_stock': 8000,
        'max_stock': 42000,
        'demand_cases': 5800,
        'forecast_cases': 5600,
        'ending_inventory': 35200,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-LA'
    },
    
    # Northeast Region - RNDC Northeast - Day 0
    {
        'wholesaler': 'SAL-WH-RNDC-NE',
        'wholesaler_id': 'SAL-WH-RNDC-NE',
        'wholesaler_name': 'Republic National Distributing Company - Northeast',
        'region': 'Northeast',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 58000,
        'daily_receipts': 8200,
        'min_stock': 20000,
        'max_stock': 75000,
        'demand_cases': 7800,
        'forecast_cases': 8000,
        'ending_inventory': 58400,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-NYC'
    },
    
    # Florida Region - Southern Glazer's Florida - Day 0
    {
        'wholesaler': 'SAL-WH-SOUTHERN-FL',
        'wholesaler_id': 'SAL-WH-SOUTHERN-FL',
        'wholesaler_name': 'Southern Glazer\'s Wine & Spirits - Florida',
        'region': 'Florida',
        'sku': 'SAL-TROPICAL-12OZ-24PK',
        'day_number': 'D0',
        'date': '2025-09-27',
        'day_of_week': 'Friday',
        'beginning_inventory': 15000,
        'daily_receipts': 3400,
        'min_stock': 4000,
        'max_stock': 22000,
        'demand_cases': 3200,
        'forecast_cases': 3000,
        'ending_inventory': 15200,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-MIA'
    },
    
    # Day 1 (Tomorrow) Examples
    {
        'wholesaler': 'SAL-WH-RNDC-SE',
        'wholesaler_id': 'SAL-WH-RNDC-SE',
        'wholesaler_name': 'Republic National Distributing Company - Southeast',
        'region': 'Southeast',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D1',
        'date': '2025-09-28',
        'day_of_week': 'Saturday',
        'beginning_inventory': 42500,  # Previous day's ending inventory
        'daily_receipts': 8800,
        'min_stock': 15000,
        'max_stock': 65000,
        'demand_cases': 9200,          # Higher weekend demand
        'forecast_cases': 8900,
        'ending_inventory': 42100,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-ATL'
    },
    {
        'wholesaler': 'SAL-WH-RNDC-MW',
        'wholesaler_id': 'SAL-WH-RNDC-MW',
        'wholesaler_name': 'Republic National Distributing Company - Midwest',
        'region': 'Midwest',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D1',
        'date': '2025-09-28',
        'day_of_week': 'Saturday',
        'beginning_inventory': 55400,
        'daily_receipts': 9800,
        'min_stock': 18000,
        'max_stock': 75000,
        'demand_cases': 10500,         # Weekend peak
        'forecast_cases': 10200,
        'ending_inventory': 54700,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-CHI'
    },
    
    # Day 2 (Sunday) Examples with different SKUs
    {
        'wholesaler': 'SAL-WH-RNDC-SE',
        'wholesaler_id': 'SAL-WH-RNDC-SE',
        'wholesaler_name': 'Republic National Distributing Company - Southeast',
        'region': 'Southeast',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D2',
        'date': '2025-09-29',
        'day_of_week': 'Sunday',
        'beginning_inventory': 42100,
        'daily_receipts': 7500,        # Lower Sunday receipts
        'min_stock': 15000,
        'max_stock': 65000,
        'demand_cases': 8800,          # Sunday demand
        'forecast_cases': 8500,
        'ending_inventory': 40800,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-ATL'
    },
    {
        'wholesaler': 'SAL-WH-YOUNG-CA',
        'wholesaler_id': 'SAL-WH-YOUNG-CA',
        'wholesaler_name': 'Young\'s Market Company - California',
        'region': 'West Coast',
        'sku': 'SAL-LIGHT-12OZ-24PK',
        'day_number': 'D2',
        'date': '2025-09-29',
        'day_of_week': 'Sunday',
        'beginning_inventory': 24000,
        'daily_receipts': 5500,
        'min_stock': 8000,
        'max_stock': 35000,
        'demand_cases': 5200,
        'forecast_cases': 5000,
        'ending_inventory': 24300,
        'stock_level_status': 'optimal',
        'primary_source': 'SAL-DC-LA'
    }
]

# Stock level status definitions
STOCK_LEVEL_STATUS = {
    'critical': 'Below minimum stock level - immediate action required',
    'near_min': 'Close to minimum stock level - monitor closely',
    'optimal': 'Within optimal stock range',
    'near_max': 'Close to maximum capacity - reduce receipts',
    'excess': 'Above maximum capacity - urgent redistribution needed'
}

# Helper functions for wholesaler inventory management
def calculate_ending_inventory(beginning, receipts, demand):
    """Calculate ending inventory: beginning + receipts - demand"""
    return beginning + receipts - demand

def determine_stock_status(current_inventory, min_stock, max_stock):
    """Determine stock level status based on current inventory vs min/max"""
    if current_inventory < min_stock:
        return 'critical'
    elif current_inventory < min_stock * 1.2:
        return 'near_min'
    elif current_inventory > max_stock * 0.9:
        return 'near_max'
    elif current_inventory > max_stock:
        return 'excess'
    else:
        return 'optimal'

# Utility functions for wholesaler inventory analysis
def get_wholesaler_inventory(wholesaler_id, day_number=None):
    """Get inventory data for a specific wholesaler"""
    data = [record for record in WHOLESALER_INVENTORY_DATA if record['wholesaler'] == wholesaler_id]
    if day_number:
        data = [record for record in data if record['day_number'] == day_number]
    return data

def get_stock_alerts():
    """Get all wholesalers with critical or near minimum stock levels"""
    return [record for record in WHOLESALER_INVENTORY_DATA 
            if record['stock_level_status'] in ['critical', 'near_min']]

def get_inventory_by_sku(sku):
    """Get inventory data for a specific SKU across all wholesalers"""
    return [record for record in WHOLESALER_INVENTORY_DATA if record['sku'] == sku]

def get_daily_receipts_summary(day_number):
    """Get summary of all planned receipts for a specific day"""
    day_data = [record for record in WHOLESALER_INVENTORY_DATA if record['day_number'] == day_number]
    return {
        'total_receipts': sum(record['daily_receipts'] for record in day_data),
        'total_demand': sum(record['demand_cases'] for record in day_data),
        'wholesalers_receiving': len([r for r in day_data if r['daily_receipts'] > 0])
    }

# Export the main data structure 
DESTINATION_DEMAND = WHOLESALER_INVENTORY_DATA