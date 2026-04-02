import random
import sqlite3
import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()  #creates a fake object 
random.seed(42)     #to keep the numbers same everytime we use random
np.random.seed(42)

NUM_CUSTOMERS = 50000

channels = ['email', 'direct_mail', 'SMS', 'digital']
offer_types = ['balance_transfer', 'cashback', 'low_APR']
income_bands = ['<30k', '30k-60k', '60k-100k', '100k+']
credit_tiers = ['subprime', 'near_prime', 'prime', 'super_prime']

rows = []

for i in range(NUM_CUSTOMERS):
    responded = random.choices([0, 1], weights=[75, 25])[0]
    
    base_spend = np.random.normal(loc=500, scale=150)
    
    if responded == 1:
        spend_30d = round(base_spend * np.random.uniform(1.2, 2.5), 2)
    else:
        spend_30d = round(abs(base_spend), 2)
    
    anomaly_flag = 0
    if random.random() < 0.02:
        spend_30d = round(spend_30d * random.uniform(8, 15), 2)
        anomaly_flag = 1
    
    row = {
        'customer_id': i + 1,
        'age': random.randint(22, 72),
        'income_band': random.choice(income_bands),
        'credit_tier': random.choice(credit_tiers),
        'channel': random.choice(channels),
        'offer_type': random.choice(offer_types),
        'responded': responded,
        'spend_30d': spend_30d,
        'days_to_activate': random.randint(1, 45) if responded == 1 else None,
        'anomaly_flag': anomaly_flag
    }
    rows.append(row)

df = pd.DataFrame(rows)

conn = sqlite3.connect('campaign.db')

df.to_sql('responses', conn, if_exists='replace', index=False)

conn.close()
print(f"Done. {len(df)} rows written to campaign.db")