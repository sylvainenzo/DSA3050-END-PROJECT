import pandas as pd, json
df = pd.read_csv('/mnt/user-data/uploads/DataCoSupplyChainDataset.csv', encoding='cp1252', low_memory=False)
df.columns = [c.strip() for c in df.columns]
df['gross'] = df['Sales']
df['discount'] = df['Order Item Discount']
df['net'] = df['Order Item Total']
df['profit'] = df['Order Profit Per Order']
df['shipped'] = df['Delivery Status'] != 'Shipping canceled'
df['actual'] = df['Days for shipping (real)']
df['promised'] = df['Days for shipment (scheduled)']
df['late'] = df['shipped'] & (df['Late_delivery_risk'] == 1)
df['date'] = pd.to_datetime(df['order date (DateOrders)'], format='%m/%d/%Y %H:%M', errors='coerce')
df['ym'] = df['date'].dt.strftime('%Y-%m')
sh = df[df.shipped]
K = {
 'net_sales': round(df.net.sum(), 2), 'gross_sales': round(df.gross.sum(), 2),
 'discount': round(df.discount.sum(), 2), 'profit': round(df.profit.sum(), 2),
 'orders': int(df['Order Id'].nunique()), 'lines': int(len(df)),
 'shipped_lines': int(len(sh)), 'late_lines': int(sh.late.sum()),
 'late_rate': round(sh.late.mean()*100, 2), 'avg_delay': round((sh.actual-sh.promised).mean(), 2),
 'sales_at_risk': round(df.loc[df.late,'net'].sum(), 2),
 'cancel_rate': round((~df.shipped).mean()*100, 2),
 'fraud_rate': round((df['Order Status'].str.upper()=='SUSPECTED_FRAUD').mean()*100, 2),
}
# profit margin on net, loss lines
K['margin'] = round(K['profit']/K['net_sales']*100, 2)
K['loss_pct'] = round((df.profit<0).mean()*100, 2)
K['loss_amount'] = round(-df.loc[df.profit<0,'profit'].sum(), 2)
# by mode
modes = {}
for m, g in sh.groupby('Shipping Mode'):
    modes[m] = {'lines': int(len(df[df['Shipping Mode']==m])), 'late_rate': round(g.late.mean()*100,2),
      'avg_actual': round(g.actual.mean(),2), 'avg_delay': round((g.actual-g.promised).mean(),2),
      'promised': int(g.promised.mode()[0]),
      'at_risk': round(df[(df['Shipping Mode']==m)&df.late].net.sum(),2),
      'hist': {int(k): int(v) for k,v in g.actual.value_counts().sort_index().items()}}
# region
reg = []
for (mk, r), g in df.groupby(['Market','Order Region']):
    s = g[g.shipped]
    reg.append({'market': mk, 'region': r, 'lines': int(len(g)), 'late_rate': round(s.late.mean()*100,2),
                'at_risk': round(g[g.late].net.sum(),2)})
reg.sort(key=lambda x: -x['at_risk'])
markets = []
for mk, g in sh.groupby('Market'):
    markets.append({'market': mk, 'late_rate': round(g.late.mean()*100,2)})
cats = []
for c, g in df.groupby('Category Name'):
    cats.append({'category': c, 'at_risk': round(g[g.late].net.sum(),2)})
cats.sort(key=lambda x: -x['at_risk'])
tot_risk = sum(c['at_risk'] for c in cats)
for c in cats: c['share'] = round(c['at_risk']/tot_risk*100, 2)
pay = []
for p, g in df.groupby('Type'):
    pay.append({'type': p, 'lines': int(len(g)), 'cancel_rate': round((~g.shipped).mean()*100,2),
                'fraud_rate': round((g['Order Status'].str.upper()=='SUSPECTED_FRAUD').mean()*100,2)})
monthly = []
for ym, g in df.groupby('ym'):
    s = g[g.shipped]
    monthly.append({'ym': ym, 'net': round(g.net.sum(),2), 'late_rate': round(s.late.mean()*100,2) if len(s) else None, 'lines': int(len(g))})
monthly.sort(key=lambda x: x['ym'])
status = []
for st, g in df.groupby('Delivery Status'):
    status.append({'status': st, 'lines': int(len(g)), 'share': round(len(g)/len(df)*100,2)})
out = {'kpi': K, 'modes': modes, 'regions': reg, 'markets': markets, 'categories': cats,
       'payments': pay, 'monthly': monthly, 'delivery_status': status}
json.dump(out, open('data.json','w'), indent=1)
print(json.dumps(K, indent=1))
for m,v in modes.items(): print(m, v['late_rate'], v['avg_actual'], v['at_risk'])
print('regions top3', [(r['region'], r['at_risk']) for r in reg[:3]])
print('cat top5 share', sum(c['share'] for c in cats[:5]))
print('pay', pay)
print('monthly range late', min(m['late_rate'] for m in monthly if m['ym']<='2017-09' and m['late_rate']), max(m['late_rate'] for m in monthly if m['ym']<='2017-09' and m['late_rate']))
