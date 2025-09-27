from fastapi import APIRouter

router = APIRouter()

@router.get('/')
def list_warehouses():
    return {
        'success': True,
        'data': [
            {'id': 'WHSE001', 'name': 'CLT DC', 'city': 'Charlotte'},
            {'id': 'WHSE002', 'name': 'ATL DC', 'city': 'Atlanta'},
        ],
        'total': 2
    }
