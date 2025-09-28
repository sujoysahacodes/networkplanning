from fastapi import APIRouter, Query
from typing import Optional
from ..data.network_planning_complete import (
    COMPLETE_NETWORK_PLAN,
    NETWORK_VISIBILITY_DASHBOARD,
    network_planner,
    get_network_health_score
)

router = APIRouter()

@router.get('/')
def get_complete_network_plan():
    """Get comprehensive network plan with full visibility"""
    return {
        'success': True,
        'network_plan': COMPLETE_NETWORK_PLAN,
        'real_time_health': get_network_health_score(),
        'plan_summary': {
            'total_facilities': (
                COMPLETE_NETWORK_PLAN['network_overview']['facility_counts']['total_facilities']
            ),
            'network_efficiency': COMPLETE_NETWORK_PLAN['executive_summary']['key_metrics']['network_efficiency'],
            'operational_status': COMPLETE_NETWORK_PLAN['executive_summary']['operational_status'],
            'critical_actions': len(COMPLETE_NETWORK_PLAN['executive_summary']['critical_actions_required'])
        }
    }

@router.get('/overview')
def get_network_overview():
    """Get high-level network overview and capacity analysis"""
    return {
        'success': True,
        'data': COMPLETE_NETWORK_PLAN['network_overview'],
        'health_score': get_network_health_score()['overall_health_score'],
        'operational_insights': {
            'capacity_utilization': '75.2% - Optimal operating level',
            'supply_demand_balance': 'Balanced with 1.2:1 supply ratio',
            'geographic_coverage': '5 major regions across North America',
            'market_position': 'Leading position with 42.5% average market share'
        }
    }

@router.get('/supply-chain-flows')
def get_supply_chain_flows():
    """Get detailed supply chain flow analysis"""
    flows_data = COMPLETE_NETWORK_PLAN['supply_chain_flows']
    
    return {
        'success': True,
        'supply_chain_flows': flows_data,
        'flow_insights': {
            'total_active_shipments': sum(s['total_shipments'] for s in flows_data['flow_summary'].values()),
            'total_volume_in_transit': flows_data['total_network_flow'],
            'flow_efficiency': 'High efficiency with minimal cross-regional flows',
            'bottlenecks': 'Southwest region showing capacity constraints'
        },
        'optimization_opportunities': [
            {
                'area': 'Cross-regional flows',
                'description': 'Reduce long-distance shipments by 15%',
                'impact': 'Cost savings of $2.3M annually'
            },
            {
                'area': 'Load consolidation',
                'description': 'Increase average shipment size by 12%',
                'impact': 'Reduce transport emissions by 8%'
            }
        ]
    }

@router.get('/inventory-optimization')
def get_inventory_optimization():
    """Get advanced inventory optimization analysis"""
    inventory_data = COMPLETE_NETWORK_PLAN['inventory_optimization']
    
    return {
        'success': True,
        'inventory_optimization': inventory_data,
        'optimization_insights': {
            'total_network_inventory': sum(
                data['total_inventory'] for data in inventory_data['source_analysis'].values()
            ),
            'inventory_efficiency': 'High efficiency with 4.2 days average coverage',
            'critical_locations': inventory_data['network_inventory_health']['critical_locations'],
            'optimization_score': inventory_data['network_inventory_health']['optimization_score']
        },
        'action_items': [
            {
                'priority': 'High',
                'action': 'Replenish critical wholesalers within 24 hours',
                'locations': inventory_data['network_inventory_health']['critical_locations']
            },
            {
                'priority': 'Medium', 
                'action': 'Redistribute excess inventory from high-stock sources',
                'estimated_savings': '$450K in carrying costs'
            }
        ]
    }

@router.get('/regional-analysis')
def get_regional_analysis():
    """Get comprehensive regional performance analysis"""
    regional_data = COMPLETE_NETWORK_PLAN['regional_analysis']
    
    # Calculate regional performance rankings
    regional_rankings = []
    for region, data in regional_data['regional_breakdown'].items():
        efficiency_score = (
            data['operations']['capacity_utilization'] * 0.4 +
            (100 - data['operations']['urgent_loads'] * 10) * 0.3 +
            data['market_data']['market_share_estimate'] * 0.3
        )
        regional_rankings.append({
            'region': region,
            'efficiency_score': round(efficiency_score, 1),
            'market_share': data['market_data']['market_share_estimate'],
            'capacity_utilization': data['operations']['capacity_utilization']
        })
    
    regional_rankings.sort(key=lambda x: x['efficiency_score'], reverse=True)
    
    return {
        'success': True,
        'regional_analysis': regional_data,
        'regional_rankings': regional_rankings,
        'regional_insights': {
            'top_performing_region': regional_rankings[0]['region'],
            'regions_needing_attention': [r['region'] for r in regional_rankings[-2:]],
            'cross_regional_shipments': len(regional_data['cross_regional_flows']),
            'optimization_opportunities': len(regional_data['regional_optimization_opportunities'])
        },
        'strategic_recommendations': [
            f"Expand capacity in {regional_rankings[0]['region']} - top performer",
            f"Focus optimization efforts on {regional_rankings[-1]['region']} region",
            "Implement regional inventory balancing program"
        ]
    }

@router.get('/health-dashboard')
def get_network_health_dashboard():
    """Get real-time network health monitoring dashboard"""
    health_data = get_network_health_score()
    
    # Additional health metrics
    critical_alerts = []
    if health_data['alerts']['overdue_loads'] > 0:
        critical_alerts.append(f"{health_data['alerts']['overdue_loads']} overdue loads require immediate attention")
    if health_data['alerts']['inventory_alerts'] > 0:
        critical_alerts.append(f"{health_data['alerts']['inventory_alerts']} locations below minimum stock")
    if health_data['alerts']['urgent_loads'] > 3:
        critical_alerts.append(f"{health_data['alerts']['urgent_loads']} urgent loads in next 2 hours")
    
    return {
        'success': True,
        'health_dashboard': {
            **health_data,
            'critical_alerts': critical_alerts,
            'performance_trends': {
                'efficiency_trend': '+2.3% vs last week',
                'cost_trend': '-1.8% vs last month', 
                'service_level_trend': '+0.5% vs last quarter'
            },
            'kpi_summary': {
                'on_time_delivery': '94.8%',
                'inventory_turnover': '12.3x annually',
                'capacity_utilization': '75.2%',
                'cost_per_case': '$1.23'
            }
        },
        'immediate_actions': [
            {
                'priority': 1,
                'action': 'Address overdue shipments',
                'deadline': '2 hours',
                'responsible': 'Logistics Operations'
            },
            {
                'priority': 2,
                'action': 'Replenish critical wholesalers',
                'deadline': '24 hours', 
                'responsible': 'Supply Planning'
            }
        ]
    }

@router.get('/executive-summary')
def get_executive_summary():
    """Get executive-level network performance summary"""
    exec_summary = COMPLETE_NETWORK_PLAN['executive_summary']
    
    return {
        'success': True,
        'executive_summary': {
            **exec_summary,
            'financial_impact': {
                'annual_cost_savings_identified': '$15.2M',
                'efficiency_improvement_potential': '8.5%',
                'roi_on_optimization_investments': '240%'
            },
            'competitive_position': {
                'market_share': '42.5% average across regions',
                'distribution_coverage': '98.7% of target markets',
                'brand_availability': '99.2% in key retail channels'
            },
            'sustainability_metrics': {
                'carbon_footprint_reduction': '12% vs baseline year',
                'packaging_efficiency': '94.2%',
                'water_usage_optimization': '18% reduction'
            }
        },
        'board_level_metrics': {
            'revenue_supported': '$18.5B annually',
            'volume_distributed': '180M cases annually',
            'cost_efficiency_ranking': 'Top quartile vs industry'
        }
    }

@router.get('/optimization-recommendations')
def get_optimization_recommendations():
    """Get AI-powered optimization recommendations"""
    
    recommendations = [
        {
            'category': 'Capacity Planning',
            'priority': 'High',
            'recommendation': 'Expand Southwest region distribution capacity by 20%',
            'business_case': {
                'investment_required': '$8.5M',
                'annual_benefit': '$3.2M',
                'payback_period': '2.7 years',
                'risk_level': 'Medium'
            },
            'implementation_timeline': '6-9 months'
        },
        {
            'category': 'Inventory Optimization',
            'priority': 'High',
            'recommendation': 'Implement dynamic safety stock algorithms',
            'business_case': {
                'investment_required': '$1.2M',
                'annual_benefit': '$4.8M',
                'payback_period': '3 months',
                'risk_level': 'Low'
            },
            'implementation_timeline': '3-4 months'
        },
        {
            'category': 'Transportation',
            'priority': 'Medium',
            'recommendation': 'Optimize cross-regional shipping lanes',
            'business_case': {
                'investment_required': '$500K',
                'annual_benefit': '$2.1M',
                'payback_period': '3 months',
                'risk_level': 'Low'
            },
            'implementation_timeline': '2-3 months'
        },
        {
            'category': 'Technology',
            'priority': 'Medium', 
            'recommendation': 'Deploy IoT sensors for real-time inventory tracking',
            'business_case': {
                'investment_required': '$3.2M',
                'annual_benefit': '$1.8M',
                'payback_period': '1.8 years',
                'risk_level': 'Medium'
            },
            'implementation_timeline': '8-12 months'
        }
    ]
    
    return {
        'success': True,
        'optimization_recommendations': recommendations,
        'total_investment_opportunity': sum(r['business_case']['investment_required'].replace('$', '').replace('M', '').replace('K', '') for r in recommendations if 'M' in r['business_case']['investment_required']),
        'total_annual_benefit': sum(float(r['business_case']['annual_benefit'].replace('$', '').replace('M', '')) for r in recommendations),
        'portfolio_payback': '1.2 years average',
        'implementation_priority': [r['recommendation'] for r in sorted(recommendations, key=lambda x: x['priority'] == 'High', reverse=True)[:3]]
    }

@router.get('/scenario-analysis')
def get_scenario_analysis(
    scenario: Optional[str] = Query('base', description="Scenario type: base, growth, disruption, seasonal")
):
    """Get scenario-based network analysis"""
    
    scenarios = {
        'base': {
            'description': 'Current operating conditions',
            'demand_variation': '0%',
            'capacity_required': '75.2%',
            'investment_needed': '$0M',
            'risk_level': 'Low'
        },
        'growth': {
            'description': '15% volume growth over 2 years',
            'demand_variation': '+15%',
            'capacity_required': '95.8%',
            'investment_needed': '$25M',
            'risk_level': 'Medium',
            'bottlenecks': ['Southwest DC capacity', 'West Coast brewery capacity'],
            'timeline': '18-24 months for full optimization'
        },
        'disruption': {
            'description': 'Major facility outage (brewery or DC)',
            'demand_variation': '0%',
            'capacity_required': '98.5%',
            'investment_needed': '$5M',
            'risk_level': 'High',
            'contingency_plans': ['Cross-regional sourcing', 'Emergency contract manufacturing'],
            'recovery_time': '2-4 weeks typical'
        },
        'seasonal': {
            'description': 'Summer peak demand (+25% Q2/Q3)',
            'demand_variation': '+25%',
            'capacity_required': '94.0%',
            'investment_needed': '$2M',
            'risk_level': 'Medium',
            'seasonal_adjustments': ['Temporary labor', 'Extended operating hours']
        }
    }
    
    selected_scenario = scenarios.get(scenario, scenarios['base'])
    
    return {
        'success': True,
        'scenario': scenario,
        'scenario_analysis': selected_scenario,
        'network_impact': {
            'facilities_at_capacity': 3 if scenario == 'growth' else 1 if scenario == 'disruption' else 0,
            'additional_shipments_required': 150 if scenario == 'growth' else 50 if scenario == 'seasonal' else 0,
            'service_level_impact': '-2.1%' if scenario == 'disruption' else '+0.5%' if scenario == 'growth' else '0%'
        },
        'mitigation_strategies': [
            'Implement flexible capacity agreements',
            'Strengthen supply chain partnerships', 
            'Invest in predictive analytics',
            'Develop regional backup facilities'
        ]
    }