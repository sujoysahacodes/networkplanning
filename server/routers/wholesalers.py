from fastapi import APIRouter

router = APIRouter()

@router.get('/')
def list_wholesalers():
    return {
        'success': True,
        'data': [
            {'id': 'WH001', 'name': 'RNDC', 'city': 'Charlotte'},
            {'id': 'WH002', 'name': 'Three Rivers', 'city': 'Atlanta'},
        ],
        'total': 2
    }
