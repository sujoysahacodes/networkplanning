from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import wholesalers, warehouses, production, products, network_planning, shipments, network_visibility, business_intelligence, network_map_real as network_map, network_test, web_pages_simple as web_pages, data_explorer, unified_dashboard

app = FastAPI(title='SAL Beer Network Planning API', version='1.0.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Include web pages router first (for root paths)
app.include_router(web_pages.router, prefix='', tags=['web-pages'])

# Include API routers
app.include_router(wholesalers.router, prefix='/api/wholesalers', tags=['wholesalers'])
app.include_router(warehouses.router, prefix='/api/warehouses', tags=['warehouses'])
app.include_router(production.router, prefix='/api/production', tags=['production'])
app.include_router(products.router, prefix='/api/products', tags=['products'])
app.include_router(shipments.router, prefix='/api/shipments', tags=['shipments'])
app.include_router(network_planning.router, prefix='/api/network-planning', tags=['network-planning'])
app.include_router(network_visibility.router, prefix='/api/network-visibility', tags=['network-visibility'])
app.include_router(business_intelligence.router, prefix='/api/business-intelligence', tags=['business-intelligence'])
app.include_router(network_map.router, prefix='/api', tags=['network-map'])
app.include_router(network_test.router, prefix='/api', tags=['network-test'])
app.include_router(data_explorer.router, prefix='/api', tags=['data-explorer'])
app.include_router(unified_dashboard.router, prefix='/api', tags=['unified-dashboard'])

@app.get('/')
def root():
    return {
        'status': 'ok', 
        'service': 'SAL Beer Network Planning API',
        'company': 'SAL Brewing Company',
        'version': '1.0.0',
        'endpoints': {
            'production': '/api/production',
            'warehouses': '/api/warehouses', 
            'wholesalers': '/api/wholesalers',
            'products': '/api/products',
            'network_planning': '/api/network-planning',
            'network_visibility': '/api/network-visibility',
            'business_intelligence': '/api/business-intelligence',
            'network_map': '/api/network-map'
        },
        'network_map_endpoints': {
            'interactive_dashboard': '/api/network-map/interactive-dashboard',
            'network_data': '/api/network-map/network-data',
            'route_optimization': '/api/network-map/route-optimization'
        },
        'featured_dashboards': {
            'unified_dashboard': '/api/unified-dashboard/app',
            'network_visualization': '/api/network-map/interactive-dashboard',
            'executive_dashboard': '/api/business-intelligence/executive-dashboard',
            'supply_chain_analytics': '/api/business-intelligence/supply-chain-analytics'
        },
        'data_pages': {
            'unified_dashboard': '/api/unified-dashboard/app',
            'sources_data': '/api/data-explorer/sources-page',
            'destinations_data': '/api/data-explorer/destinations-page',
            'shipments_data': '/api/data-explorer/shipments-page',
            'data_overview': '/api/data-explorer/overview-page'
        }
    }
