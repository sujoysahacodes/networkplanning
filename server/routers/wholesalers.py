from fastapi import APIRouter, Query
from typing import Optional
from ..data.wholesalers import WHOLESALERS
from ..data.destination_demand import (
    WHOLESALER_INVENTORY_DATA, 
    get_wholesaler_inventory, 
    get_stock_alerts,
    get_inventory_by_sku,
    get_daily_receipts_summary
)

router = APIRouter()

@router.get('/')
def list_wholesalers():
    return {
        'success': True,
        'data': WHOLESALERS,
        'total': len(WHOLESALERS),
        'summary': {
            'total_volume': sum(w['annual_volume_cases_millions'] for w in WHOLESALERS),
            'average_market_share': round(sum(w['market_share_percent'] for w in WHOLESALERS) / len(WHOLESALERS), 1),
            'total_warehouses': sum(w['warehouse_count'] for w in WHOLESALERS),
            'total_trucks': sum(w['truck_fleet_size'] for w in WHOLESALERS)
        }
    }

@router.get('/by-region')
def list_wholesalers_by_region():
    regions = {}
    for wholesaler in WHOLESALERS:
        # Extract region from ID
        if 'SE' in wholesaler['id']:
            region = 'Southeast'
        elif 'MW' in wholesaler['id']:
            region = 'Midwest'
        elif 'SW' in wholesaler['id']:
            region = 'Southwest'
        elif 'NE' in wholesaler['id']:
            region = 'Northeast'
        elif 'CA' in wholesaler['id']:
            region = 'West Coast'
        elif 'FL' in wholesaler['id']:
            region = 'Florida'
        else:
            region = 'Other'
        
        if region not in regions:
            regions[region] = []
        regions[region].append(wholesaler)
    
    return {
        'success': True,
        'data': regions,
        'total_regions': len(regions)
    }

@router.get('/inventory')
def get_wholesaler_inventory_data(
    wholesaler: Optional[str] = Query(None, description="Filter by wholesaler identifier"),
    day_number: Optional[str] = Query(None, description="Filter by day number (D0, D1, D2, etc.)"),
    sku: Optional[str] = Query(None, description="Filter by SKU"),
    region: Optional[str] = Query(None, description="Filter by region"),
    stock_status: Optional[str] = Query(None, description="Filter by stock level status")
):
    """Get wholesaler inventory management data with filtering capabilities"""
    data = WHOLESALER_INVENTORY_DATA.copy()
    
    # Apply filters
    if wholesaler:
        data = [record for record in data if record['wholesaler'] == wholesaler]
    
    if day_number:
        data = [record for record in data if record['day_number'] == day_number]
    
    if sku:
        data = [record for record in data if record['sku'] == sku]
    
    if region:
        data = [record for record in data if record['region'].lower() == region.lower()]
    
    if stock_status:
        data = [record for record in data if record['stock_level_status'] == stock_status]
    
    # Calculate summary statistics
    if data:
        total_beginning_inventory = sum(record['beginning_inventory'] for record in data)
        total_daily_receipts = sum(record['daily_receipts'] for record in data)
        total_demand = sum(record['demand_cases'] for record in data)
        
        # Stock status distribution
        status_counts = {}
        for record in data:
            status = record['stock_level_status']
            status_counts[status] = status_counts.get(status, 0) + 1
    else:
        total_beginning_inventory = 0
        total_daily_receipts = 0
        total_demand = 0
        status_counts = {}
    
    return {
        'success': True,
        'data': data,
        'total_records': len(data),
        'filters_applied': {
            'wholesaler': wholesaler,
            'day_number': day_number,
            'sku': sku,
            'region': region,
            'stock_status': stock_status
        },
        'summary': {
            'total_beginning_inventory': total_beginning_inventory,
            'total_daily_receipts': total_daily_receipts,
            'total_demand': total_demand,
            'stock_status_distribution': status_counts,
            'unique_wholesalers': len(set(record['wholesaler'] for record in data)),
            'unique_skus': len(set(record['sku'] for record in data)),
            'unique_days': len(set(record['day_number'] for record in data))
        }
    }

@router.get('/inventory/alerts')
def get_inventory_alerts():
    """Get all wholesaler inventory alerts (critical and near minimum stock levels)"""
    alerts = get_stock_alerts()
    
    return {
        'success': True,
        'data': alerts,
        'total_alerts': len(alerts),
        'alert_summary': {
            'critical_count': len([a for a in alerts if a['stock_level_status'] == 'critical']),
            'near_min_count': len([a for a in alerts if a['stock_level_status'] == 'near_min']),
            'affected_wholesalers': len(set(a['wholesaler'] for a in alerts)),
            'affected_skus': len(set(a['sku'] for a in alerts))
        }
    }

@router.get('/inventory/by-sku/{sku}')
def get_inventory_by_sku_endpoint(sku: str):
    """Get inventory data for a specific SKU across all wholesalers"""
    data = get_inventory_by_sku(sku)
    
    if not data:
        return {
            'success': False,
            'message': f'No inventory data found for SKU: {sku}',
            'data': []
        }
    
    # Calculate SKU-specific summary
    total_inventory = sum(record['beginning_inventory'] for record in data)
    total_receipts = sum(record['daily_receipts'] for record in data)
    total_demand = sum(record['demand_cases'] for record in data)
    
    return {
        'success': True,
        'sku': sku,
        'data': data,
        'total_records': len(data),
        'summary': {
            'total_inventory_across_wholesalers': total_inventory,
            'total_planned_receipts': total_receipts,
            'total_demand': total_demand,
            'wholesalers_stocking': len(set(record['wholesaler'] for record in data)),
            'regions_covered': len(set(record['region'] for record in data)),
            'days_covered': len(set(record['day_number'] for record in data))
        }
    }

@router.get('/inventory/daily-summary/{day_number}')
def get_daily_inventory_summary(day_number: str):
    """Get summary of all inventory activity for a specific day"""
    summary = get_daily_receipts_summary(day_number)
    day_data = [record for record in WHOLESALER_INVENTORY_DATA if record['day_number'] == day_number]
    
    if not day_data:
        return {
            'success': False,
            'message': f'No inventory data found for day: {day_number}',
            'data': {}
        }
    
    # Enhanced summary with additional metrics
    enhanced_summary = {
        **summary,
        'total_beginning_inventory': sum(record['beginning_inventory'] for record in day_data),
        'total_ending_inventory': sum(record.get('ending_inventory', 0) for record in day_data),
        'inventory_turnover_rate': summary['total_demand'] / summary['total_receipts'] if summary['total_receipts'] > 0 else 0,
        'stock_status_breakdown': {}
    }
    
    # Stock status breakdown
    for record in day_data:
        status = record['stock_level_status']
        enhanced_summary['stock_status_breakdown'][status] = enhanced_summary['stock_status_breakdown'].get(status, 0) + 1
    
    return {
        'success': True,
        'day_number': day_number,
        'date': day_data[0]['date'] if day_data else None,
        'day_of_week': day_data[0]['day_of_week'] if day_data else None,
        'data': day_data,
        'summary': enhanced_summary
    }
