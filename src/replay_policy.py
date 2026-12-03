"""Synthetic replay policy, separate from current operator rules; no actuators."""
import math

def finite(value):
    return not isinstance(value,bool) and isinstance(value,(int,float)) and math.isfinite(value)

def replay_high_temperature(rows,confirmation=2,high_above=32,clear_at=31,max_age=30):
    if not isinstance(rows,list) or not rows or type(confirmation) is not int or confirmation<1 or not all(finite(v) for v in (high_above,clear_at,max_age)) or clear_at>=high_above or max_age<0:
        raise ValueError("Nonempty replay and explicit valid hysteresis/debounce policy required")
    state=pending=None;count=0;last_reading=last_now=-math.inf;out=[]
    for row in rows:
        if not isinstance(row,dict) or not finite(row.get('now')) or row['now']<=last_now:raise ValueError("Finite strictly increasing replay clocks required")
        now=row['now'];last_now=now;record=row.get('record');temperature=None
        if record is None:reason='Missing record'
        elif not isinstance(record,dict) or not finite(record.get('time')) or not isinstance(record.get('values'),list) or len(record['values'])!=3 or not all(finite(v) for v in record['values']):reason='Invalid record'
        elif now-record['time']<0:reason='Future timestamp'
        elif now-record['time']>max_age:reason='Stale record'
        elif record['time']<=last_reading:reason='Repeated or out-of-order reading'
        else:
            last_reading=record['time'];temperature=record['values'][0]
        if temperature is None:
            pending=None;count=0
            out.append(dict(now=now,temperature=None,instantaneousHigh=None,display='unknown',lastConfirmed=state,pending=None,count=0,reason=reason));continue
        instantaneous=temperature>high_above
        candidate=('normal' if temperature<=clear_at else 'high') if state=='high' else ('high' if instantaneous else 'normal')
        if candidate==state:pending=None;count=0
        else:
            count=count+1 if pending==candidate else 1;pending=candidate
            if count>=confirmation:state=candidate;pending=None;count=0
        out.append(dict(now=now,temperature=temperature,instantaneousHigh=instantaneous,display=state or 'unknown',lastConfirmed=state,pending=pending,count=count,reason='Awaiting distinct-reading confirmation' if pending else 'Confirmed policy state'))
    return out
