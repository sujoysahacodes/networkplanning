from fastapi import APIRouter

router = APIRouter()

@router.get('/')
def list_production():
    return {
        'success': True,
        'data': [
            {'id': 'BREW-CHI', 'name': 'Chicago Brewery', 'type': 'brewery'},
            {'id': 'DC-CLT', 'name': 'Charlotte DC', 'type': 'distribution_center'},
        ],
        'total': 2
    }
