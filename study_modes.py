from study.mode import Mode,factor,target
from engine import simulate,DEFAULTS

def metrics(result):
    return {**result,'peak_pending':max(row['pending'] for row in result['timeline']),
            'min_healthy':min(sum(row['healthy']) for row in result['timeline']),
            'cost_per_request':result['cost']/result['served'] if result['served'] else None}
MODES={'cloud':Mode('Cloud capacity and cost',simulate,metrics,
       ('availability','cost','served','dropped','peak_pending','min_healthy','cost_per_request'),
       DEFAULTS,(factor('/hosts',3,5,8),factor('/autoscale',False,True)),
       (target('availability','min',95),target('cost','max',100)))}
