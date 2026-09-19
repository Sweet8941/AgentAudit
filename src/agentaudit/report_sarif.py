from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from agentaudit.models import AuditResult, Finding

SARIF_VERSION = "2.1.0"
SARIF_SCHEMA = "https://schemastore.azurewebsites.net/schemas/json/sarif-2.1.0.json"

SEVERITY_TO_SARIF_LEVEL = {
    "Critical": "error",
    "High": "error",
    "Medium": "warning",
    "Low": "note",
    "Info": "note",
}


def write_sarif_report(audit: AuditResult, output_path: Path) -> Path:
    sarif = _build_sarif(audit)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(sarif, indent=2, ensure_ascii=False), encoding="utf-8")
    return output_path


def _build_sarif(audit: AuditResult) -> dict[str, Any]:
    rules: dict[str, dict[str, Any]] = {}
    results: list[dict[str, Any]] = []

    for finding in audit.findings:
        rule_id = finding.metadata.get("rule_id") or finding.category
        if rule_id not in rules:
            rules[rule_id] = {
                "id": rule_id,
                "shortDescription": {"text": finding.category},
                "properties": {"tags": [finding.category]},
            }

        level = SEVERITY_TO_SARIF_LEVEL.get(finding.severity, "warning")

        result: dict[str, Any] = {
            "ruleId": rule_id,
            "level": level,
            "message": {"text": finding.title},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": finding.file_path},
                        "region": {"startLine": finding.line},
                    }
                }
            ],
        }

        if finding.snippet:
            result["locations"][0]["physicalLocation"]["region"]["snippet"] = {
                "text": finding.snippet[:500]
            }

        results.append(result)

    if len(results) > 5000:
        results = results[:5000]

    return {
        "$schema": SARIF_SCHEMA,
        "version": SARIF_VERSION,
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "agentaudit",
                        "version": "0.1.0",
                        "informationUri": "https://github.com/agentaudit/agentaudit",
                        "rules": list(rules.values()),
                    }
                },
                "results": results,
            }
        ],
    }
