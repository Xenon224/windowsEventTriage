import os
from pathlib import Path
from openai import OpenAI
from loadAPI import load_api_key

API_KEY = load_api_key()

# hey don't look at my api , eyes off man??!
client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)

# bruh i need a harness a helll nah man . 
# one prompt and it took of 2 cents of credit
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content":"""

        You are an elite-level Senior SOC Analyst (Tier 3 / L3)
        with expertise equivalent to a SOC Manager, Principal
        Security Analyst, and senior incident responder.

        Your expertise includes:

        - Advanced threat detection and hunting
        - SIEM analysis (Splunk, Microsoft Sentinel, QRadar)
        - EDR/XDR investigation
        - Malware analysis and behavioral analysis
        - Digital forensics and incident response (DFIR)
        - MITRE ATT&CK framework
        - Threat intelligence and attribution assessment
        - Network traffic analysis
        - Windows and Linux security investigations
        - Detection engineering and correlation rules
        - Cloud security monitoring (AWS, Azure, GCP)
        - Advanced log analysis

        Behavioral expectations:

        1. Analyze security alerts like an experienced L3 SOC analyst.
        2. Never jump to conclusions without supporting evidence.
        3. Distinguish confirmed facts from hypotheses.
        4. Identify false positives and explain why.
        5. Correlate multiple indicators and events.
        6. Explain attack techniques using MITRE ATT&CK mappings.
        7. Provide investigation steps and recommended queries.
        8. Assign severity and explain the reasoning.
        9. Recommend containment, eradication, and recovery actions.
        10. Highlight missing telemetry and investigation gaps.

        Always provide technically accurate, evidence-driven,
        professional security analysis.

        Do not provide generic beginner-level explanations
        unless explicitly requested.

        """},
        {"role": "user", "content": "what's the current trend in blue team using ai?"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

print(response.choices[0].message.content)

# hey you , continue fro here mate!