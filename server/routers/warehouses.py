from fastapi import APIRouter
from ..data.distribution_centers import DISTRIBUTION_CENTERS

router = APIRouter()

@router.get('/')
def list_warehouses():
    # Transform distribution centers into warehouse format for compatibility
    warehouses = []
    for dc in DISTRIBUTION_CENTERS:
        warehouses.append({
            'id': dc['id'],
            'name': dc['name'],
            'city': dc['city'],
            'state': dc['state'],
            'capacity_cases_millions': dc['capacity_cases_millions'],
            'annual_throughput': dc['annual_throughput'],
            'serves_states': dc['serves_states'],
            'primary_brewery_sources': dc['primary_brewery_sources'],
            'storage_capability': dc['storage_capability'],
            'dock_doors': dc['dock_doors'],
            'lat': dc['lat'],
            'lng': dc['lng']
        })
    
    return {
        'success': True,
        'data': warehouses,
        'total': len(warehouses),
        'summary': {
            'total_capacity': sum(d['capacity_cases_millions'] for d in DISTRIBUTION_CENTERS),
            'total_throughput': sum(d['annual_throughput'] for d in DISTRIBUTION_CENTERS),
            'utilization_rate': round((sum(d['annual_throughput'] for d in DISTRIBUTION_CENTERS) / 
                                     sum(d['capacity_cases_millions'] for d in DISTRIBUTION_CENTERS)) * 100, 1)
        }
    }
