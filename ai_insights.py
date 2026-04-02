import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()  #reads .env file and loads the variables into the environment

client = Anthropic(api_key = os.getenv('ANTHROPIC_API_KEY')) # retrieves the key and creates a client object i.e. connection to the API key

with open('results.json', 'r') as f: #load the results in the dictionary 
    results = json.load(f)

results_text = json.dumps(results, indent=2) #json.dumps converts it back to a formatted string so you can paste it into a prompt.

narrative_prompt = """You are a senior marketing data analyst at a retail bank.

Here are the results of our Q3 credit card campaign analysis across 50,000 customers:

{results_text}

Write an executive summary with exactly these sections:
1. TOP PERFORMING SEGMENT: One sentence naming the best channel + offer type combination and its response rate.
2. SPEND LIFT INSIGHT: One sentence comparing average spend between responders and non-responders in the top income band.
3. ACTIVATION FINDING: One sentence about which credit tier activates fastest and how many days on average.
4. BUDGET RECOMMENDATION: Two sentences recommending exactly where to shift budget next quarter and why.

Be specific with numbers. Write like you're briefing a VP who has 60 seconds."""

response = client.messages.create(  #actual API call
    model="claude-opus-4-5",        #specifies which Claude model to use
    max_tokens=1000,                #caps the response length (tokens are roughly word-chunks — 1000 tokens is about 750 words)
    messages=[                      #a list of turns — just one here, your prompt.
        {"role": "user", "content": narrative_prompt}
    ]
)

narrative = response.content[0].text        #response.contemt[0].text extracts the text from the response object.
print("EXECUTIVE NARRATIVE:")
print(narrative)


# Anomaly detection
anomaly_query_result = """
SELECT customer_id, channel, offer_type, income_band, spend_30d, anomaly_flag
FROM responses
WHERE anomaly_flag = 1
LIMIT 20
"""

import sqlite3
import pandas as pd
conn = sqlite3.connect('campaign.db')
df_anomalies = pd.read_sql_query(anomaly_query_result, conn)
conn.close()

anomaly_text = df_anomalies.to_string(index=False)
#connecting anomaly to AI
anomaly_prompt = f"""You are a data quality analyst at a retail bank.

The following customer records were flagged as statistical outliers based on their 30-day spend after receiving a credit card offer. Normal spend ranges from $200–$900.

{anomaly_text}

For each record, write one plain-English sentence explaining why it looks suspicious and what should be investigated. Format as a numbered list."""

anomaly_response = client.messages.create(
    model="claude-opus-4-5",
    max_tokens=800,
    messages=[{"role": "user", "content": anomaly_prompt}]
)

anomaly_summary = anomaly_response.content[0].text
print("\nANOMALY REPORT:")
print(anomaly_summary)

# save everything to a markdown file
with open('insights.md', 'w') as f:
    f.write("# Campaign Intelligence Report — Q3\n\n")
    f.write("## Executive Summary\n\n")
    f.write(narrative)
    f.write("\n\n## Anomaly Report\n\n")
    f.write(anomaly_summary)

print("\nSaved to insights.md")