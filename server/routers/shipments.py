from fastapi import APIRouter, Query
from typing import Optional
from ..data.shipment_data import (
    SHIPMENT_DATA, 
    SHIPMENT_DATA_EXPORT,
    get_shipments_by_status,
    get_shipments_by_destination_type,
    get_reefer_shipments,
    get_urgent_loads,
    get_overdue_loads,
    get_shipments_by_source,
    get_shipments_by_destination,
    get_shipment_summary
)

router = APIRouter()

@router.get('/')
def list_shipments():
    """Get all shipments with summary information"""
    return {
        'success': True,
        'data': SHIPMENT_DATA,
        'total': len(SHIPMENT_DATA),
        'summary': get_shipment_summary()
    }

@router.get('/filter')
def filter_shipments(
    shipment_id: Optional[str] = Query(None, description="Filter by shipment ID"),
    status: Optional[str] = Query(None, description="Filter by shipment status"),
    destination_type: Optional[str] = Query(None, description="Filter by destination type (wholesaler, warehouse, brewery)"),
    source_entity_id: Optional[str] = Query(None, description="Filter by source entity ID"),
    destination_entity_id: Optional[str] = Query(None, description="Filter by destination entity ID"),
    reefer_flag: Optional[bool] = Query(None, description="Filter by refrigeration requirement"),
    priority: Optional[str] = Query(None, description="Filter by priority level"),
    load_hours_max: Optional[float] = Query(None, description="Filter by maximum load hours remaining")
):
    """Get filtered shipments based on various criteria"""
    data = SHIPMENT_DATA.copy()
    
    # Apply filters
    if shipment_id:
        data = [s for s in data if s['shipment_id'] == shipment_id]
    
    if status:
        data = [s for s in data if s['status'] == status]
    
    if destination_type:
        data = [s for s in data if s['destination_type'] == destination_type]
    
    if source_entity_id:
        data = [s for s in data if s['source_entity_id'] == source_entity_id]
    
    if destination_entity_id:
        data = [s for s in data if s['destination_entity_id'] == destination_entity_id]
    
    if reefer_flag is not None:
        data = [s for s in data if s['reefer_flag'] == reefer_flag]
    
    if priority:
        data = [s for s in data if s['priority'] == priority]
    
    if load_hours_max is not None:
        data = [s for s in data if s['load_hour'] <= load_hours_max]
    
    return {
        'success': True,
        'data': data,
        'total_filtered': len(data),
        'total_available': len(SHIPMENT_DATA),
        'filters_applied': {
            'shipment_id': shipment_id,
            'status': status,
            'destination_type': destination_type,
            'source_entity_id': source_entity_id,
            'destination_entity_id': destination_entity_id,
            'reefer_flag': reefer_flag,
            'priority': priority,
            'load_hours_max': load_hours_max
        }
    }

@router.get('/by-status/{status}')
def get_shipments_by_status_endpoint(status: str):
    """Get all shipments with a specific status"""
    data = get_shipments_by_status(status)
    
    return {
        'success': True,
        'status': status,
        'data': data,
        'total': len(data),
        'available_statuses': list(SHIPMENT_DATA_EXPORT['statuses'].keys())
    }

@router.get('/by-destination-type/{dest_type}')
def get_shipments_by_destination_type_endpoint(dest_type: str):
    """Get all shipments going to a specific destination type"""
    data = get_shipments_by_destination_type(dest_type)
    
    return {
        'success': True,
        'destination_type': dest_type,
        'data': data,
        'total': len(data),
        'available_types': list(SHIPMENT_DATA_EXPORT['destination_types'].keys())
    }

@router.get('/reefer')
def get_reefer_shipments_endpoint():
    """Get all shipments requiring refrigeration"""
    data = get_reefer_shipments()
    
    return {
        'success': True,
        'data': data,
        'total_reefer_shipments': len(data),
        'total_shipments': len(SHIPMENT_DATA),
        'reefer_percentage': round((len(data) / len(SHIPMENT_DATA)) * 100, 1) if len(SHIPMENT_DATA) > 0 else 0
    }

@router.get('/urgent-loads')
def get_urgent_loads_endpoint():
    """Get shipments that need to be loaded soon (within 2 hours)"""
    data = get_urgent_loads()
    
    return {
        'success': True,
        'data': data,
        'total_urgent': len(data),
        'alert_level': 'high' if len(data) > 3 else 'medium' if len(data) > 1 else 'low',
        'message': f'{len(data)} shipments require loading within 2 hours'
    }

@router.get('/overdue-loads')
def get_overdue_loads_endpoint():
    """Get shipments that should have already been loaded"""
    data = get_overdue_loads()
    
    return {
        'success': True,
        'data': data,
        'total_overdue': len(data),
        'alert_level': 'critical' if len(data) > 0 else 'normal',
        'message': f'{len(data)} shipments are overdue for loading' if len(data) > 0 else 'All shipments on schedule'
    }

@router.get('/by-source/{source_entity_id}')
def get_shipments_by_source_endpoint(source_entity_id: str):
    """Get all shipments from a specific source entity"""
    data = get_shipments_by_source(source_entity_id)
    
    if not data:
        return {
            'success': False,
            'message': f'No shipments found for source entity: {source_entity_id}',
            'data': []
        }
    
    return {
        'success': True,
        'source_entity_id': source_entity_id,
        'data': data,
        'total': len(data),
        'summary': {
            'total_cases': sum(s.get('quantity_cases', 0) for s in data),
            'total_pallets': sum(s.get('quantity_pallets', 0) for s in data),
            'total_weight': sum(s.get('weight_lbs', 0) for s in data),
            'reefer_count': len([s for s in data if s['reefer_flag']]),
            'status_breakdown': {}
        }
    }

@router.get('/by-destination/{destination_entity_id}')
def get_shipments_by_destination_endpoint(destination_entity_id: str):
    """Get all shipments to a specific destination entity"""
    data = get_shipments_by_destination(destination_entity_id)
    
    if not data:
        return {
            'success': False,
            'message': f'No shipments found for destination entity: {destination_entity_id}',
            'data': []
        }
    
    return {
        'success': True,
        'destination_entity_id': destination_entity_id,
        'data': data,
        'total': len(data),
        'summary': {
            'total_cases': sum(s.get('quantity_cases', 0) for s in data),
            'total_pallets': sum(s.get('quantity_pallets', 0) for s in data),
            'total_weight': sum(s.get('weight_lbs', 0) for s in data),
            'reefer_count': len([s for s in data if s['reefer_flag']]),
            'load_schedule': [
                {
                    'shipment_id': s['shipment_id'],
                    'load_timestamp': s['load_timestamp'],
                    'load_hours_remaining': s['load_hour']
                } for s in data
            ]
        }
    }

@router.get('/summary')
def get_shipment_summary_endpoint():
    """Get comprehensive shipment summary statistics"""
    summary = get_shipment_summary()
    
    # Add additional analysis
    urgent_loads = get_urgent_loads()
    overdue_loads = get_overdue_loads()
    
    enhanced_summary = {
        **summary,
        'urgent_loads_count': len(urgent_loads),
        'overdue_loads_count': len(overdue_loads),
        'operational_status': 'critical' if len(overdue_loads) > 0 else 'attention' if len(urgent_loads) > 3 else 'normal',
        'load_schedule_health': {
            'on_schedule': len([s for s in SHIPMENT_DATA if s['load_hour'] > 2]),
            'urgent': len(urgent_loads),
            'overdue': len(overdue_loads)
        }
    }
    
    return {
        'success': True,
        'summary': enhanced_summary,
        'metadata': SHIPMENT_DATA_EXPORT['metadata']
    }

@router.get('/load-schedule')
def get_load_schedule():
    """Get complete load schedule sorted by load time"""
    # Sort shipments by load hour (overdue first, then by hours remaining)
    sorted_shipments = sorted(SHIPMENT_DATA, key=lambda x: x['load_hour'])
    
    load_schedule = []
    for shipment in sorted_shipments:
        load_schedule.append({
            'shipment_id': shipment['shipment_id'],
            'load_timestamp': shipment['load_timestamp'],
            'load_hour': shipment['load_hour'],
            'source_entity_id': shipment['source_entity_id'],
            'destination_entity_id': shipment['destination_entity_id'],
            'destination_type': shipment['destination_type'],
            'reefer_flag': shipment['reefer_flag'],
            'status': shipment['status'],
            'priority': shipment['priority'],
            'quantity_cases': shipment.get('quantity_cases', 0),
            'load_urgency': 'overdue' if shipment['load_hour'] < 0 
                           else 'urgent' if shipment['load_hour'] <= 2 
                           else 'scheduled'
        })
    
    return {
        'success': True,
        'load_schedule': load_schedule,
        'total_shipments': len(load_schedule),
        'schedule_summary': {
            'overdue': len([s for s in load_schedule if s['load_urgency'] == 'overdue']),
            'urgent': len([s for s in load_schedule if s['load_urgency'] == 'urgent']),
            'scheduled': len([s for s in load_schedule if s['load_urgency'] == 'scheduled'])
        }
    }