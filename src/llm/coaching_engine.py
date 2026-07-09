from pathlib import Path
import pandas as pd
import ollama

# Project path
project_root = Path(__file__).resolve().parents[2]

# Load event chains
df = pd.read_csv(
    project_root / "outputs" / "driver_event_chains.csv"
)

# Analyze the first trip
trip = df.iloc[0]

prompt = f"""
You are an expert fleet safety analyst.

Important:
- The driver persona represents the driver's long-term driving style.
- The risk score is calculated for ONE individual trip only.
- A Safe driver can occasionally have a higher-risk trip due to weather, traffic, or unusual events.
- Do NOT assume the persona and risk score should always match.

Driver Information

Driver Persona:
{trip['persona']}

Trip Risk Score:
{trip['risk_score']:.2f}

Driving Event Chain:
{trip['event_chain']}

Generate a professional coaching report.

Return ONLY in this format:

## Overall Assessment

## Key Risk Factors

## Personalized Recommendations

## Positive Driving Habits

Limit to 150 words.
Use professional language suitable for a fleet manager.
"""
response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\n" + "="*60)
print("AI DRIVER COACHING REPORT")
print("="*60)
print(response["message"]["content"])