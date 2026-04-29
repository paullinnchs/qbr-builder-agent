import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "sample-account.json"
OUTPUT_FILE = ROOT / "outputs" / "sample-qbr.md"


def main():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        account = json.load(file)

    lines = [
        "# Quarterly Business Review Draft",
        "",
        f"## Customer: {account['company_name']}",
        f"**ARR:** ${account['arr']:,}",
        f"**Health Score:** {account['health_score']}/100",
        f"**Usage Trend:** {account['usage_trend']}",
        "",
        "## Executive Summary",
        f"{account['company_name']} is showing strong account health with increasing usage and clear opportunities for expansion. The next QBR should focus on business outcomes delivered, adoption gaps, and growth opportunities for the upcoming quarter.",
        "",
        "## Business Wins",
    ]

    for win in account["business_wins"]:
        lines.append(f"- {win}")

    lines.extend([
        "",
        "## Risks / Blockers",
    ])

    for risk in account["risks"]:
        lines.append(f"- {risk}")

    lines.extend([
        "",
        "## Expansion Opportunities",
    ])

    for opportunity in account["expansion_opportunities"]:
        lines.append(f"- {opportunity}")

    lines.extend([
        "",
        "## Next Quarter Plan",
    ])

    for priority in account["next_quarter_priorities"]:
        lines.append(f"- {priority}")

    lines.extend([
        "",
        "## Recommended CSM Actions",
        "- Confirm executive sponsor attendance",
        "- Prepare adoption metrics and usage visuals",
        "- Align expansion proposal to documented business wins",
        "- Create follow-up plan within 48 hours after QBR"
    ])

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    print(f"QBR draft saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()