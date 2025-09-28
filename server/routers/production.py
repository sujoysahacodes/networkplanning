from fastapi import APIRouter
from ..data.breweries import BREWERIES
from ..data.distribution_centers import DISTRIBUTION_CENTERS

router = APIRouter()

@router.get('/')
def list_production():
    # Combine breweries and distribution centers
    production_facilities = []
    
    # Add breweries
    for brewery in BREWERIES:
        production_facilities.append({
            'id': brewery['brewery_id'],
            'name': brewery['brewery_name'],
            'city': brewery['location']['city'],
            'state': brewery['location']['state'],
            'type': 'brewery',
            'capacity_millions_bbls': round(brewery['annual_capacity_barrels'] / 1000000, 2),
            'annual_production': brewery['annual_production'],
            'facility_type': brewery['type'],
            'lat': brewery['location']['coordinates']['latitude'],
            'lng': brewery['location']['coordinates']['longitude']
        })
    
    # Add distribution centers
    for dc in DISTRIBUTION_CENTERS:
        production_facilities.append({
            'id': dc['dc_id'],
            'name': dc['dc_name'],
            'city': dc['location']['city'],
            'state': dc['location']['state'],
            'type': 'distribution_center',
            'capacity_cases_millions': dc['capacity_cases_millions'],
            'annual_throughput': dc['annual_throughput_cases'],
            'facility_type': dc['facility_type'],
            'lat': dc['location']['coordinates']['latitude'],
            'lng': dc['location']['coordinates']['longitude']
        })
    
    return {
        'success': True,
        'data': production_facilities,
        'total': len(production_facilities),
        'summary': {
            'breweries': len(BREWERIES),
            'distribution_centers': len(DISTRIBUTION_CENTERS),
            'total_brewery_capacity': sum(b['capacity_millions_bbls'] for b in BREWERIES),
            'total_dc_capacity': sum(d['capacity_cases_millions'] for d in DISTRIBUTION_CENTERS)
        }
    }

@router.get('/breweries')
def list_breweries():
    return {
        'success': True,
        'data': BREWERIES,
        'total': len(BREWERIES)
    }

@router.get('/distribution-centers')
def list_distribution_centers():
    return {
        'success': True,
        'data': DISTRIBUTION_CENTERS,
        'total': len(DISTRIBUTION_CENTERS)
    }
