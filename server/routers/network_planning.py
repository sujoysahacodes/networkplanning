from fastapi import APIRouter, Query
from typing import Optional, List
from ..data.source_inventory import HOURLY_SOURCE_DATA
from ..data.destination_demand import DESTINATION_DEMAND  
from ..data.shipment_data import SHIPMENT_DATA_EXPORT

router = APIRouter()

@router.get('/source-inventory')
def get_source_inventory(
    source: Optional[str] = Query(None, description="Filter by source identifier (primary field)"),
    source_id: Optional[str] = Query(None, description="Filter by source ID (legacy compatibility)"),
    source_type: Optional[str] = Query(None, description="Filter by source type (brewery/distribution_center)"),
    sku: Optional[str] = Query(None, description="Filter by SKU"),
    day_number: Optional[str] = Query(None, description="Filter by day number (D0, D1, D2, etc.)"),
    hour_number: Optional[int] = Query(None, description="Filter by hour number (0-23)"),
    days: Optional[int] = Query(3, description="Number of days of data to return")
):
    """Get hourly source inventory data with structured day/hour format"""
    
    # Get all inventory data
    all_source_data = HOURLY_SOURCE_DATA['inventory_data']
    
    # Apply filters
    filtered_data = all_source_data
    if source:
        filtered_data = [d for d in filtered_data if d['source'] == source]
    if source_id:
        filtered_data = [d for d in filtered_data if d['source_id'] == source_id]
    if source_type:
        filtered_data = [d for d in filtered_data if d['source_type'] == source_type]
    if sku:
        filtered_data = [d for d in filtered_data if d['sku'] == sku]
    if day_number:
        filtered_data = [d for d in filtered_data if d['day_number'] == day_number]
    if hour_number is not None:
        filtered_data = [d for d in filtered_data if d['hour_number'] == hour_number]
    
    return {
        'success': True,
        'data': filtered_data,
        'total': len(filtered_data),
        'metadata': HOURLY_SOURCE_DATA['metadata'],
        'data_schema': HOURLY_SOURCE_DATA['data_schema'],
        'filters_applied': {
            'source': source,
            'source_id': source_id,
            'source_type': source_type,
            'sku': sku,
            'day_number': day_number,
            'hour_number': hour_number,
            'days': days
        },
        'summary': {
            'total_inventory': sum(d.get('inventory', 0) for d in filtered_data),
            'total_production': sum(d.get('production_qty', 0) for d in filtered_data),
            'total_receipts': sum(d.get('receipts', 0) for d in filtered_data),
            'unique_sources': len(set(d['source_id'] for d in filtered_data)),
            'unique_skus': len(set(d['sku'] for d in filtered_data))
        }
    }

@router.get('/destination-demand')
def get_destination_demand(
    destination_id: Optional[str] = Query(None, description="Filter by destination ID"),
    region: Optional[str] = Query(None, description="Filter by region"),
    product_id: Optional[str] = Query(None, description="Filter by product ID"),
    days: Optional[int] = Query(7, description="Number of days of data to return")
):
    """Get daily demand data from wholesaler destinations with inventory management"""
    
    demand_data = DESTINATION_DEMAND
    
    # Apply filters using the new wholesaler inventory structure
    filtered_data = demand_data
    if destination_id:
        filtered_data = [d for d in filtered_data if d.get('wholesaler_id') == destination_id or d.get('wholesaler') == destination_id]
    if region:
        filtered_data = [d for d in filtered_data if d['region'].lower() == region.lower()]
    if product_id:
        # Match against SKU since that's the product identifier in the new structure
        filtered_data = [d for d in filtered_data if product_id in d['sku']]
    
    return {
        'success': True,
        'data': filtered_data,
        'total': len(filtered_data),
        'metadata': {
            'data_type': 'wholesaler_inventory_demand',
            'granularity': 'daily',
            'last_updated': '2025-09-27T00:00:00Z',
            'inventory_management_enabled': True
        },
        'filters_applied': {
            'destination_id': destination_id,
            'region': region,
            'product_id': product_id,
            'days': days
        }
    }

@router.get('/shipments')
def get_shipments(
    shipment_id: Optional[str] = Query(None, description="Filter by shipment ID"),
    source_id: Optional[str] = Query(None, description="Filter by source ID"),
    destination_id: Optional[str] = Query(None, description="Filter by destination ID"),
    status: Optional[str] = Query(None, description="Filter by shipment status"),
    transport_mode: Optional[str] = Query(None, description="Filter by transport mode"),
    product_id: Optional[str] = Query(None, description="Filter by product ID")
):
    """Get shipment tracking data"""
    
    shipment_data = SHIPMENT_DATA_EXPORT['shipments']
    
    # Apply filters
    filtered_data = shipment_data
    if shipment_id:
        filtered_data = [s for s in filtered_data if s['shipment_id'] == shipment_id]
    if source_id:
        filtered_data = [s for s in filtered_data if s['source_id'] == source_id]
    if destination_id:
        filtered_data = [s for s in filtered_data if s['destination_id'] == destination_id]
    if status:
        filtered_data = [s for s in filtered_data if s['status'] == status]
    if transport_mode:
        filtered_data = [s for s in filtered_data if s['transport_mode'] == transport_mode]
    if product_id:
        # Handle both single product and multi-product shipments
        if product_id:
            filtered_data = [s for s in filtered_data 
                           if (s.get('product_id') == product_id or 
                               (s.get('products') and any(p['product_id'] == product_id for p in s['products'])))]
    
    return {
        'success': True,
        'data': filtered_data,
        'total': len(filtered_data),
        'metadata': SHIPMENT_DATA_EXPORT['metadata'],
        'performance_metrics': SHIPMENT_DATA_EXPORT['performance_metrics'],
        'filters_applied': {
            'shipment_id': shipment_id,
            'source_id': source_id,
            'destination_id': destination_id,
            'status': status,
            'transport_mode': transport_mode,
            'product_id': product_id
        }
    }

@router.get('/network-summary')
def get_network_summary():
    """Get high-level network planning summary with new data structure"""
    
    # Calculate summary metrics
    source_data = HOURLY_SOURCE_DATA['inventory_data']
    demand_data = DESTINATION_DEMAND
    shipment_data = SHIPMENT_DATA_EXPORT['shipments']
    
    # Inventory totals (current inventory across all sources)
    total_inventory = sum(d.get('inventory', 0) for d in source_data)
    total_production = sum(d.get('production_qty', 0) for d in source_data)
    total_receipts = sum(d.get('receipts', 0) for d in source_data)
    
    # Demand totals
    total_demand = sum(d.get('demand_cases', 0) for d in demand_data)
    total_forecast = sum(d.get('forecast_cases', 0) for d in demand_data)
    
    # Shipment totals
    total_shipments = len(shipment_data)
    in_transit_shipments = len([s for s in shipment_data if s['status'] == 'in_transit'])
    delivered_shipments = len([s for s in shipment_data if s['status'] == 'delivered'])
    
    # Source analysis
    brewery_records = [d for d in source_data if d['source_type'] == 'brewery']
    dc_records = [d for d in source_data if d['source_type'] == 'distribution_center']
    
    return {
        'success': True,
        'summary': {
            'inventory_summary': {
                'total_inventory_cases': total_inventory,
                'brewery_inventory_cases': sum(d.get('inventory', 0) for d in brewery_records),
                'dc_inventory_cases': sum(d.get('inventory', 0) for d in dc_records),
                'total_production_cases': total_production,
                'total_receipts_cases': total_receipts
            },
            'demand_summary': {
                'total_daily_demand_cases': total_demand,
                'total_daily_forecast_cases': total_forecast,
                'forecast_accuracy': round((1 - abs(total_demand - total_forecast) / total_forecast) * 100, 1) if total_forecast > 0 else 0
            },
            'shipment_summary': {
                'total_shipments': total_shipments,
                'in_transit_shipments': in_transit_shipments,
                'delivered_shipments': delivered_shipments,
                'on_time_delivery_rate': SHIPMENT_DATA_EXPORT['performance_metrics']['on_time_delivery_rate'] * 100
            },
            'network_health': {
                'inventory_availability': 'Good' if total_inventory > total_demand * 3 else 'Tight',
                'demand_predictability': 'Good' if total_forecast > 0 and abs(total_demand - total_forecast) / total_forecast < 0.1 else 'Variable',
                'logistics_performance': 'Excellent' if SHIPMENT_DATA_EXPORT['performance_metrics']['on_time_delivery_rate'] > 0.95 else 'Good'
            },
            'operational_metrics': {
                'unique_sources': len(set(d['source_id'] for d in source_data)),
                'unique_skus': len(set(d['sku'] for d in source_data)),
                'brewery_sources': len(set(d['source_id'] for d in brewery_records)),
                'dc_sources': len(set(d['source_id'] for d in dc_records)),
                'data_points': len(source_data)
            }
        },
        'data_freshness': {
            'source_inventory_updated': HOURLY_SOURCE_DATA['metadata']['last_updated'],
            'demand_data_updated': '2025-09-27T00:00:00Z',
            'shipment_data_updated': SHIPMENT_DATA_EXPORT['metadata']['last_updated']
        }
    }

@router.get('/source-inventory/by-day/{day_number}')
def get_inventory_by_day(day_number: str):
    """Get all inventory data for a specific day (D0, D1, D2, etc.)"""
    
    day_data = [d for d in HOURLY_SOURCE_DATA['inventory_data'] if d['day_number'] == day_number]
    
    if not day_data:
        return {
            'success': False,
            'message': f'No data found for day {day_number}',
            'available_days': HOURLY_SOURCE_DATA['day_numbers']
        }
    
    # Group by source and SKU for better analysis
    by_source = {}
    for record in day_data:
        source_id = record['source_id']
        if source_id not in by_source:
            by_source[source_id] = {
                'source_name': record['source_name'],
                'source_type': record['source_type'],
                'skus': {}
            }
        
        sku = record['sku']
        if sku not in by_source[source_id]['skus']:
            by_source[source_id]['skus'][sku] = []
        
        by_source[source_id]['skus'][sku].append(record)
    
    return {
        'success': True,
        'day_number': day_number,
        'data': day_data,
        'total_records': len(day_data),
        'grouped_by_source': by_source,
        'summary': {
            'total_inventory': sum(d.get('inventory', 0) for d in day_data),
            'total_production': sum(d.get('production_qty', 0) for d in day_data),
            'total_receipts': sum(d.get('receipts', 0) for d in day_data),
            'sources_count': len(by_source),
            'skus_count': len(set(d['sku'] for d in day_data))
        }
    }

@router.get('/source-inventory/production-schedule')
def get_production_schedule(
    source_id: Optional[str] = Query(None, description="Filter by brewery source ID"),
    sku: Optional[str] = Query(None, description="Filter by SKU"),
    days: Optional[int] = Query(3, description="Number of days to show")
):
    """Get production schedule for breweries"""
    
    # Filter for brewery data only (production_qty > 0)
    production_data = [d for d in HOURLY_SOURCE_DATA['inventory_data'] 
                      if d['source_type'] == 'brewery']
    
    # Apply filters
    if source_id:
        production_data = [d for d in production_data if d['source_id'] == source_id]
    if sku:
        production_data = [d for d in production_data if d['sku'] == sku]
    
    # Group by day and source
    schedule = {}
    for record in production_data:
        day = record['day_number']
        source = record['source_id']
        
        if day not in schedule:
            schedule[day] = {}
        if source not in schedule[day]:
            schedule[day][source] = {
                'source_name': record['source_name'],
                'production_hours': [],
                'total_production': 0
            }
        
        if record['production_qty'] > 0:
            schedule[day][source]['production_hours'].append({
                'hour': record['hour_number'],
                'sku': record['sku'],
                'production_qty': record['production_qty'],
                'capacity_utilization': record.get('capacity_utilization', 0),
                'line_status': record.get('packaging_line_status', 'unknown')
            })
            schedule[day][source]['total_production'] += record['production_qty']
    
    return {
        'success': True,
        'production_schedule': schedule,
        'filters_applied': {
            'source_id': source_id,
            'sku': sku,
            'days': days
        },
        'summary': {
            'total_production': sum(d.get('production_qty', 0) for d in production_data),
            'active_breweries': len(set(d['source_id'] for d in production_data if d['production_qty'] > 0)),
            'production_days': len(schedule)
        }
    }

@router.get('/source-inventory/receipt-schedule')
def get_receipt_schedule(
    source_id: Optional[str] = Query(None, description="Filter by DC source ID"),
    sku: Optional[str] = Query(None, description="Filter by SKU"),
    days: Optional[int] = Query(3, description="Number of days to show")
):
    """Get receipt schedule for distribution centers"""
    
    # Filter for DC data only with receipts
    receipt_data = [d for d in HOURLY_SOURCE_DATA['inventory_data'] 
                   if d['source_type'] == 'distribution_center' and d['receipts'] > 0]
    
    # Apply filters
    if source_id:
        receipt_data = [d for d in receipt_data if d['source_id'] == source_id]
    if sku:
        receipt_data = [d for d in receipt_data if d['sku'] == sku]
    
    # Group by day and source
    schedule = {}
    for record in receipt_data:
        day = record['day_number']
        source = record['source_id']
        
        if day not in schedule:
            schedule[day] = {}
        if source not in schedule[day]:
            schedule[day][source] = {
                'source_name': record['source_name'],
                'receipt_hours': [],
                'total_receipts': 0
            }
        
        schedule[day][source]['receipt_hours'].append({
            'hour': record['hour_number'],
            'sku': record['sku'],
            'receipt_qty': record['receipts'],
            'primary_supplier': record.get('primary_supplier', 'unknown')
        })
        schedule[day][source]['total_receipts'] += record['receipts']
    
    return {
        'success': True,
        'receipt_schedule': schedule,
        'filters_applied': {
            'source_id': source_id,
            'sku': sku,
            'days': days
        },
        'summary': {
            'total_receipts': sum(d.get('receipts', 0) for d in receipt_data),
            'receiving_dcs': len(set(d['source_id'] for d in receipt_data)),
            'receipt_days': len(schedule)
        }
    }