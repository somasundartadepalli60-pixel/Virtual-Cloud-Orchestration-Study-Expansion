"""Deterministic tick-based virtual cloud capacity and cost model."""
import random

DEFAULTS = dict(hosts=4, slots=8, replicas=4, demand=50, throughput=15,
                ticks=40, failure=0.03, recovery=0.4, seed=42,
                policy='spread', workload='burst', autoscale=True,
                budget=100, host_cost=0.1, replica_cost=0.04)


def validate(data):
    if not isinstance(data, dict) or set(data) - DEFAULTS.keys():
        raise ValueError('Unknown configuration')
    c = DEFAULTS | data
    for key, lo, hi in [('hosts',1,30),('slots',1,30),('replicas',1,900),
                        ('demand',0,5000),('throughput',1,1000),('ticks',1,200),
                        ('seed',0,2147483647)]:
        if type(c[key]) is not int or not lo <= c[key] <= hi:
            raise ValueError(key)
    for key, hi in [('failure',1),('recovery',1),('budget',1000000),
                    ('host_cost',100),('replica_cost',100)]:
        if type(c[key]) not in (int,float) or not 0 <= c[key] <= hi:
            raise ValueError(key)
    if c['policy'] not in ('spread','pack') or c['workload'] not in ('steady','burst','ramp','random'):
        raise ValueError('Policy or workload')
    if type(c['autoscale']) is not bool or c['replicas'] > c['hosts'] * c['slots']:
        raise ValueError('Replica configuration')
    return c


def place(healthy, count, slots, policy):
    """Place desired replicas on healthy hosts, never exceeding slots."""
    allocation = [0] * len(healthy)
    for _ in range(count):
        candidates = [i for i, up in enumerate(healthy) if up and allocation[i] < slots]
        if not candidates:
            break
        pick = min(candidates, key=lambda i: (allocation[i] if policy == 'spread' else -allocation[i], i))
        allocation[pick] += 1
    return allocation


def simulate(data):
    c = validate(data)
    rng = random.Random(c['seed'])
    healthy = [True] * c['hosts']
    desired = c['replicas']
    timeline = []
    cost = 0.0
    for tick in range(1, c['ticks'] + 1):
        events = []
        for i, up in enumerate(healthy):
            if up and rng.random() < c['failure']:
                healthy[i] = False
                events.append(f'Host {i+1} failed')
            elif not up and rng.random() < c['recovery']:
                healthy[i] = True
                events.append(f'Host {i+1} recovered')
        demand = c['demand']
        if c['workload'] == 'burst' and tick % 10 >= 7:
            demand *= 2
        elif c['workload'] == 'ramp':
            demand = demand * tick // c['ticks']
        elif c['workload'] == 'random':
            demand = rng.randint(0, demand * 2)
        if c['autoscale']:
            target = max(1, min(c['hosts'] * c['slots'], (demand * 5 + c['throughput'] * 4 - 1) // (c['throughput'] * 4)))
            if target != desired:
                events.append(f'Scale desired replicas {desired} → {target}')
                desired = target
        allocation = place(healthy, desired, c['slots'], c['policy'])
        running = sum(allocation)
        served = min(demand, running * c['throughput'])
        tick_cost = c['hosts'] * c['host_cost'] + running * c['replica_cost']
        cost += tick_cost
        timeline.append(dict(tick=tick, demand=demand, served=served,
                             dropped=demand-served, desired=desired, running=running,
                             pending=desired-running, healthy=healthy.copy(), allocation=allocation,
                             cost=round(cost,6), events=events))
    demand = sum(r['demand'] for r in timeline)
    served = sum(r['served'] for r in timeline)
    recommendations = []
    if served < demand:
        recommendations.append('Increase capacity or evaluate a different autoscaling policy.')
    if cost > c['budget']:
        recommendations.append('Estimated spending exceeds the configured budget.')
    if any(r['pending'] for r in timeline):
        recommendations.append('Reserve spare host slots to tolerate failures.')
    if not recommendations:
        recommendations.append('No modeled capacity or budget violations detected.')
    return dict(config=c, timeline=timeline, demand=demand, served=served,
                dropped=demand-served, availability=round(100*served/demand,2) if demand else None,
                cost=round(cost,6), budget_exceeded=cost>c['budget'], recommendations=recommendations)


def compare(data):
    c = validate(data)
    return [dict(name=name, result=simulate(c | changes)) for name, changes in [
        ('Configured',{}),('Fixed spread',{'autoscale':False,'policy':'spread'}),
        ('Elastic spread',{'autoscale':True,'policy':'spread'}),
        ('Elastic pack',{'autoscale':True,'policy':'pack'})]]
