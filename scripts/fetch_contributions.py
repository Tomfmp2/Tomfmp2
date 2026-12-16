#!/usr/bin/env python3
"""Descarga el calendario de contribuciones (GraphQL) a data/contributions.json.

Usa GITHUB_TOKEN del entorno; el login se toma de GITHUB_REPOSITORY_OWNER.
"""
import json
import os
import pathlib
import urllib.request

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{firstDay contributionDays{contributionCount date}}}}}}"""

login = os.environ.get("GITHUB_REPOSITORY_OWNER", "Tomfmp2")
req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
    headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=30) as r:
    payload = json.load(r)
calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
out = pathlib.Path(__file__).resolve().parent.parent / "data" / "contributions.json"
out.write_text(json.dumps(calendar, indent=1), encoding="utf-8")
print("semanas:", len(calendar["weeks"]), "total:", calendar["totalContributions"])
