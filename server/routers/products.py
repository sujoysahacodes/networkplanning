from fastapi import APIRouter
from ..data.products import PRODUCTS

router = APIRouter()

@router.get('/')
def list_products():
    return {
        'success': True,
        'data': PRODUCTS,
        'total': len(PRODUCTS),
        'summary': {
            'total_volume': sum(p['annual_volume_millions'] for p in PRODUCTS),
            'flagship_products': len([p for p in PRODUCTS if p['market_position'] == 'flagship']),
            'premium_products': len([p for p in PRODUCTS if p['market_position'] == 'premium']),
            'craft_products': len([p for p in PRODUCTS if p['market_position'] == 'craft']),
            'seasonal_products': len([p for p in PRODUCTS if p.get('seasonal', False)])
        }
    }

@router.get('/by-category')
def list_products_by_category():
    categories = {}
    for product in PRODUCTS:
        category = product['market_position']
        if category not in categories:
            categories[category] = []
        categories[category].append(product)
    
    return {
        'success': True,
        'data': categories,
        'total_categories': len(categories)
    }

@router.get('/flagship')
def list_flagship_products():
    flagship = [p for p in PRODUCTS if p['market_position'] == 'flagship']
    return {
        'success': True,
        'data': flagship,
        'total': len(flagship)
    }

@router.get('/seasonal')
def list_seasonal_products():
    seasonal = [p for p in PRODUCTS if p.get('seasonal', False)]
    return {
        'success': True,
        'data': seasonal,
        'total': len(seasonal)
    }

@router.get('/production-by-brewery')
def get_production_by_brewery():
    brewery_production = {}
    for product in PRODUCTS:
        for brewery_id in product['production_breweries']:
            if brewery_id not in brewery_production:
                brewery_production[brewery_id] = []
            brewery_production[brewery_id].append({
                'product_id': product['id'],
                'product_name': product['name'],
                'annual_volume': product['annual_volume_millions']
            })
    
    return {
        'success': True,
        'data': brewery_production,
        'total_breweries': len(brewery_production)
    }