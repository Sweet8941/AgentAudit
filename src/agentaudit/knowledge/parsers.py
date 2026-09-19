from __future__ import annotations

import re
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

CWE_NS = "http://cwe.mitre.org/cwe-7"
NS = {"cwe": CWE_NS}


@dataclass(frozen=True)
class KnowledgeDoc:
    doc_id: str
    source: str
    title: str
    text: str
    metadata: dict[str, Any]


def parse_cwe_xml(path: Path) -> list[KnowledgeDoc]:
    tree = ElementTree.parse(path)
    root = tree.getroot()
    weaknesses = root.findall(f".//{{{CWE_NS}}}Weakness")
    docs: list[KnowledgeDoc] = []
    for weakness in weaknesses:
        cwe_id = weakness.get("ID")
        name = weakness.get("Name", "")
        if not cwe_id:
            continue

        abstraction = weakness.get("Abstraction", "")
        description = _join_text(weakness.findall(f"./{{{CWE_NS}}}Description"))
        extended = _join_text(weakness.findall(f"./{{{CWE_NS}}}Extended_Description"))
        mitigations = _extract_mitigations(weakness)
        consequences = _extract_consequences(weakness)
        languages = _extract_languages(weakness)
        related = _extract_related(weakness)

        text_parts: list[str] = []
        if description:
            text_parts.append(description)
        if extended:
            text_parts.append(extended)
        if mitigations:
            text_parts.append("Mitigations:\n" + mitigations)
        if consequences:
            text_parts.append("Consequences:\n" + consequences)

        docs.append(KnowledgeDoc(
            doc_id=f"CWE-{cwe_id}",
            source="cwe",
            title=name,
            text="\n\n".join(text_parts),
            metadata={
                "cwe_id": int(cwe_id),
                "abstraction": abstraction,
                "related_cwes": related,
                "languages": languages,
            },
        ))
    return docs


def parse_owasp_html(path: Path) -> list[KnowledgeDoc]:
    html_text = path.read_text(encoding="utf-8", errors="ignore")
    parser = _OWASPParser()
    parser.feed(html_text)
    return parser.docs


def parse_cve_json(path: Path) -> list[KnowledgeDoc]:
    """Parse a CVE JSON file into KnowledgeDoc entries.

    Expected JSON structure (array of objects):
    [
      {
        "cve_id": "CVE-2023-22515",
        "cwe": [89],
        "affected_components": ["Atlassian Confluence"],
        "description": "...",
        "fix_version": "...",
        "patch_link": "...",
        "severity": "Critical"
      }
    ]
    """
    import json as _json

    try:
        data = _json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return []

    if not isinstance(data, list):
        data = [data]

    docs: list[KnowledgeDoc] = []
    for entry in data:
        if not isinstance(entry, dict):
            continue
        cve_id = str(entry.get("cve_id", "")).strip()
        if not cve_id:
            continue

        description = str(entry.get("description", "")).strip()
        cwe_list = entry.get("cwe", [])
        if isinstance(cwe_list, int):
            cwe_list = [cwe_list]
        affected = entry.get("affected_components", [])
        if isinstance(affected, str):
            affected = [affected]

        text_parts = [description]
        fix = entry.get("fix_version")
        if fix:
            text_parts.append(f"Fixed in: {fix}")
        patch = entry.get("patch_link")
        if patch:
            text_parts.append(f"Patch: {patch}")
        if affected:
            text_parts.append(f"Affected: {', '.join(affected)}")

        docs.append(KnowledgeDoc(
            doc_id=cve_id,
            source="cve",
            title=f"{cve_id}: {description[:80]}",
            text="\n".join(text_parts),
            metadata={
                "cve_id": cve_id,
                "cwe_ids": [int(c) for c in cwe_list if isinstance(c, (int, float))],
                "affected_components": affected,
                "severity": str(entry.get("severity", "Unknown")),
                "fix_version": str(fix) if fix else "",
                "patch_link": str(patch) if patch else "",
            },
        ))
    return docs


def parse_project_memory(path: Path) -> list[KnowledgeDoc]:
    """Parse a project audit memory JSON file into KnowledgeDoc entries.

    Expected structure (audit report JSON with findings):
    Any JSON with a "findings" array where each finding has
    finding_id, category, severity, file_path, and a verdict/review.
    """
    import json as _json

    try:
        data = _json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

    findings = data.get("findings", [])
    if not isinstance(findings, list):
        return []

    project_name = data.get("project", path.stem)
    docs: list[KnowledgeDoc] = []
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        fid = str(finding.get("finding_id", ""))
        if not fid:
            continue

        category = finding.get("category", "Unknown")
        severity = finding.get("severity", "Unknown")
        file_path = finding.get("file_path", "")
        line = finding.get("line", 0)
        title = finding.get("title", "")
        verdict = finding.get("verdict", "")
        snippet = finding.get("snippet", "")

        text_parts = [
            f"Project: {project_name}",
            f"Category: {category}, Severity: {severity}",
            f"Location: {file_path}:{line}",
            f"Title: {title}",
        ]
        if verdict:
            text_parts.append(f"Verdict: {verdict}")
        if snippet:
            text_parts.append(f"Code: {snippet[:200]}")

        docs.append(KnowledgeDoc(
            doc_id=f"memory-{project_name}-{fid}",
            source="project-memory",
            title=f"[{project_name}] {category}: {title[:60]}",
            text="\n".join(text_parts),
            metadata={
                "project": project_name,
                "finding_id": fid,
                "category": category,
                "severity": severity,
                "verdict": verdict,
                "file_path": file_path,
            },
        ))
    return docs


def load_all_knowledge(root: Path | None = None) -> list[KnowledgeDoc]:
    if root is None:
        root = Path(__file__).resolve().parents[3] / "data" / "knowledge"
    docs: list[KnowledgeDoc] = []
    cwe_path = root / "cwe" / "cwec_v4.20.xml"
    if cwe_path.exists():
        docs.extend(parse_cwe_xml(cwe_path))
    for owasp_file in (root / "owasp").glob("*.html"):
        docs.extend(parse_owasp_html(owasp_file))
    for cve_file in (root / "cve").glob("*.json"):
        docs.extend(parse_cve_json(cve_file))
    for memory_file in (root / "memory").glob("*.json"):
        docs.extend(parse_project_memory(memory_file))
    return docs


def _join_text(elements: list[ElementTree.Element]) -> str:
    parts: list[str] = []
    for el in elements:
        text = _element_text(el)
        if text:
            parts.append(text)
    return "\n".join(parts)


def _element_text(el: ElementTree.Element) -> str:
    if el.text:
        return el.text.strip()
    return ""


def _extract_mitigations(weakness: ElementTree.Element) -> str:
    parts: list[str] = []
    for mit in weakness.findall(f".//{{{CWE_NS}}}Potential_Mitigations/{{{CWE_NS}}}Mitigation"):
        desc = _join_text(mit.findall(f"./{{{CWE_NS}}}Description"))
        if desc:
            parts.append(desc)
    return "\n".join(parts)


def _extract_consequences(weakness: ElementTree.Element) -> str:
    parts: list[str] = []
    for con in weakness.findall(f".//{{{CWE_NS}}}Common_Consequences/{{{CWE_NS}}}Consequence"):
        for impact in con.findall(f"./{{{CWE_NS}}}Impact"):
            text = _element_text(impact)
            if text:
                parts.append(text)
    return ", ".join(parts)


def _extract_languages(weakness: ElementTree.Element) -> list[str]:
    langs: list[str] = []
    for lang_el in weakness.findall(f".//{{{CWE_NS}}}Applicable_Platforms/{{{CWE_NS}}}Language"):
        name = lang_el.get("Name")
        if name:
            langs.append(name)
    return langs


def _extract_related(weakness: ElementTree.Element) -> list[int]:
    related: list[int] = []
    for rel in weakness.findall(f".//{{{CWE_NS}}}Related_Weaknesses/{{{CWE_NS}}}Related_Weakness"):
        cwe_id = rel.get("CWE_ID")
        if cwe_id:
            try:
                related.append(int(cwe_id))
            except ValueError:
                pass
    return related


class _OWASPParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.docs: list[KnowledgeDoc] = []
        self._in_h2 = False
        self._in_h3 = False
        self._current_title = ""
        self._current_content: list[str] = []
        self._capture = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "h2":
            self._in_h2 = True
            self._flush()
        elif tag == "h3":
            self._in_h3 = True
            self._flush()
        elif tag in ("p", "li", "td"):
            self._capture = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "h2":
            self._in_h2 = False
        elif tag == "h3":
            self._in_h3 = False
        elif tag in ("p", "li", "td"):
            self._capture = False

    def handle_data(self, data: str) -> None:
        stripped = data.strip()
        if not stripped:
            return
        if self._in_h2 or self._in_h3:
            self._current_title = stripped
        elif self._capture:
            self._current_content.append(stripped)

    def _flush(self) -> None:
        if self._current_title and self._current_content:
            doc_id = re.sub(r"[^A-Za-z0-9]", "-", self._current_title)[:50]
            self.docs.append(KnowledgeDoc(
                doc_id=f"OWASP-{doc_id}",
                source="owasp",
                title=self._current_title,
                text="\n".join(self._current_content),
                metadata={},
            ))
        self._current_title = ""
        self._current_content = []
