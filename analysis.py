import sqlite3
import pandas as pd
import json

conn = sqlite3.connect('campaign.db')

# creates a table to work that query only = CTE (such as channel_stats)
query_1 = """       
WITH channel_stats AS (     
    SELECT
        channel,
        offer_type,
        COUNT(*) AS total_sent,
        SUM(responded) AS total_responded,
        ROUND(AVG(responded) * 100, 2) AS response_rate_pct
    FROM responses
    GROUP BY channel, offer_type
)
SELECT *
FROM channel_stats
ORDER BY response_rate_pct DESC
"""

df_q1 = pd.read_sql_query(query_1, conn)
print("Query 1 — Response rate by channel + offer:")
print(df_q1.head(10))

#average spend split by both income band and whether they responded.
# When you compare responded=0 vs responded=1 within the same income band, that difference is your spend lift.
query_2 = """
SELECT
    income_band,
    responded,
    ROUND(AVG(spend_30d), 2) AS avg_spend,
    COUNT(*) AS customer_count
FROM responses
GROUP BY income_band, responded
ORDER BY income_band, responded
"""

df_q2 = pd.read_sql_query(query_2, conn)
print("\nQuery 2 — Spend by income band and response status:")
print(df_q2)

#WHERE responded = 1 filters to only people who responded. 
# IS NOT NULL excludes the non-responders who have no activation date. 
# ORDER BY avg_days_to_activate ASC sorts fastest to slowest.
query_3 = """
SELECT
    credit_tier,
    ROUND(AVG(days_to_activate), 1) AS avg_days_to_activate,
    COUNT(*) AS activations
FROM responses
WHERE responded = 1
    AND days_to_activate IS NOT NULL
GROUP BY credit_tier
ORDER BY avg_days_to_activate ASC
"""

df_q3 = pd.read_sql_query(query_3, conn)
print("\nQuery 3 — Activation speed by credit tier:")
print(df_q3)

#HAVING COUNT(*) > 50 is a filter that runs after grouping — it removes segments with too few customers. 
# LIMIT 10 returns only the top 10 rows.
query_4 = """
SELECT
    channel,
    offer_type,
    income_band,
    credit_tier,
    COUNT(*) AS total_sent,
    SUM(responded) AS responded,
    ROUND(AVG(responded) * 100, 2) AS response_rate_pct,
    ROUND(AVG(spend_30d), 2) AS avg_spend
FROM responses
GROUP BY channel, offer_type, income_band, credit_tier
HAVING COUNT(*) > 50
ORDER BY response_rate_pct DESC
LIMIT 10
"""

df_q4 = pd.read_sql_query(query_4, conn)
print("\nQuery 4 — Top 10 segments by response rate:")
print(df_q4)

#packaging everything into a dictionary for the AI

results = {
    "channel_offer_performance": df_q1.to_dict(orient='records'),  #converts DataFrame to dictionary
    "spend_lift_by_income": df_q2.to_dict(orient='records'),
    "activation_speed_by_tier": df_q3.to_dict(orient='records'),
    "top_segments": df_q4.to_dict(orient='records')
}

with open('results.json', 'w') as f:        #results.json is the file we feed to Claude API later
    json.dump(results, f, indent=2)     #writes it to a file

print("\nResults saved to results.json")
conn.close()


# export all the results to CSV
df_q1.to_csv('exports/channel_performance.csv', index=False)
df_q2.to_csv('exports/spend_lift.csv', index=False)
df_q3.to_csv('exports/activation_speed.csv', index=False)
df_q4.to_csv('exports/top_segments.csv', index=False)