import pandas as pd
CONTRACTS={'month-to-month':'Month-to-month','one year':'One year','two year':'Two year'}
RULES=[('Contract','Month-to-month',2),('Tenure','6 months or less',3),('Support tickets (90 days)','2 or more',2),
('Service quality','2+ outages OR speed test 70% or lower',1),('Late payments (12 months)','2 or more',1),('Payment method','Cash',1)]
def num(v,hi):
    try: v=float(v)
    except (TypeError,ValueError): return None
    return v if 0<=v<=hi else None   # blank or impossible -> None
def flags(r):
    g=lambda k,hi:num(r.get(k),hi)
    t,k,o,s,l=g('tenure_months',600),g('support_tickets_90d',100),g('outages_90d',100),g('speed_test_pct',200),g('late_payments_12m',12)
    f=[CONTRACTS.get(str(r.get('contract')).strip().lower())=='Month-to-month', t is not None and t<=6, k is not None and k>=2,
       (o is not None and o>=2) or (s is not None and s<=70), l is not None and l>=2, str(r.get('payment_method')).strip().lower()=='cash']
    bad=any(x is None for x in (t,k,o,s,l)) or str(r.get('contract')).strip().lower() not in CONTRACTS
    return f,bad
def score(r):
    f,bad=flags(r); p=sum(w for on,(_,_,w) in zip(f,RULES) if on)
    return p,'High' if p>=5 else 'Medium' if p>=3 else 'Low',bad
def segment(r):
    f,_=flags(r)
    if f[0] and f[1]: return 'New monthly customers'
    if f[2] or f[3]: return 'Service-troubled'
    if f[4] or f[5]: return 'Payment-strain'
    return 'Monthly, settled' if f[0] else 'Committed and stable'
