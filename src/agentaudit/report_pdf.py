from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.flowables import HRFlowable

from agentaudit.models import (
    AgentStep,
    AuditResult,
    BeamSearchResult,
    EvidenceGraph,
    EvidenceLedgerEntry,
    Finding,
    FindingReview,
    IterationRecord,
    RepositoryProfile,
    ScannerResult,
    ValidationResult,
)

# ---------------------------------------------------------------------------
# Colour palette
# ---------------------------------------------------------------------------

SEVERITY_COLORS: dict[str, colors.Color] = {
    "Critical": colors.HexColor("#8f1f2c"),
    "High": colors.HexColor("#c43825"),
    "Medium": colors.HexColor("#a86700"),
    "Low": colors.HexColor("#3f7d4a"),
    "Info": colors.HexColor("#4d6378"),
}

ACCENT = colors.HexColor("#0f6b74")
DARK_BG = colors.HexColor("#202a33")
LIGHT_BG = colors.HexColor("#f0f3f6")
BORDER = colors.HexColor("#d9e0e6")

# ---------------------------------------------------------------------------
# Chinese font registration
# ---------------------------------------------------------------------------

_CN_FONT_NAME = "SimHei"
_CN_FONT_REGISTERED = False


def _register_chinese_fonts() -> str:
    """Try to register SimHei for Chinese text. Returns the font name to use."""
    global _CN_FONT_REGISTERED
    if _CN_FONT_REGISTERED:
        return _CN_FONT_NAME

    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    candidates = [
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/msyh.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    ]
    for path in candidates:
        try:
            pdfmetrics.registerFont(TTFont(_CN_FONT_NAME, path))
            _CN_FONT_REGISTERED = True
            return _CN_FONT_NAME
        except Exception:
            continue

    return "Helvetica"


# ---------------------------------------------------------------------------
# Style helpers
# ---------------------------------------------------------------------------

def _build_styles() -> dict[str, ParagraphStyle]:
    cn = _register_chinese_fonts()
    base = getSampleStyleSheet()

    styles: dict[str, ParagraphStyle] = {
        "cover_title": ParagraphStyle(
            "cover_title", parent=base["Title"], fontName=cn, fontSize=28,
            leading=34, textColor=colors.white, alignment=TA_CENTER,
        ),
        "cover_sub": ParagraphStyle(
            "cover_sub", parent=base["Normal"], fontName=cn, fontSize=14,
            leading=20, textColor=colors.HexColor("#d2dbe3"), alignment=TA_CENTER,
        ),
        "h1": ParagraphStyle(
            "h1", parent=base["Heading1"], fontName=cn, fontSize=18,
            leading=24, textColor=ACCENT, spaceAfter=10, spaceBefore=16,
        ),
        "h2": ParagraphStyle(
            "h2", parent=base["Heading2"], fontName=cn, fontSize=14,
            leading=20, textColor=DARK_BG, spaceAfter=8, spaceBefore=12,
        ),
        "h3": ParagraphStyle(
            "h3", parent=base["Heading3"], fontName=cn, fontSize=12,
            leading=16, textColor=DARK_BG, spaceAfter=6, spaceBefore=8,
        ),
        "body": ParagraphStyle(
            "body", parent=base["Normal"], fontName=cn, fontSize=10,
            leading=14, spaceAfter=4,
        ),
        "code": ParagraphStyle(
            "code", parent=base["Code"], fontName="Courier", fontSize=9,
            leading=12, backColor=colors.HexColor("#18212a"),
            textColor=colors.HexColor("#f2f6f8"), leftIndent=6, rightIndent=6,
            spaceBefore=4, spaceAfter=4, borderPadding=6,
        ),
        "small": ParagraphStyle(
            "small", parent=base["Normal"], fontName=cn, fontSize=8,
            leading=10, textColor=colors.HexColor("#607080"),
        ),
        "table_header": ParagraphStyle(
            "table_header", parent=base["Normal"], fontName=cn, fontSize=9,
            leading=12, textColor=colors.white, alignment=TA_CENTER,
        ),
        "table_cell": ParagraphStyle(
            "table_cell", parent=base["Normal"], fontName=cn, fontSize=9,
            leading=12,
        ),
        "table_cell_center": ParagraphStyle(
            "table_cell_center", parent=base["Normal"], fontName=cn, fontSize=9,
            leading=12, alignment=TA_CENTER,
        ),
    }
    return styles


# ---------------------------------------------------------------------------
# Page templates
# ---------------------------------------------------------------------------

def _cover_page(canvas: Any, doc: Any) -> None:
    canvas.saveState()
    canvas.setFillColor(DARK_BG)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(ACCENT)
    canvas.rect(0, A4[1] - 8 * mm, A4[0], 8 * mm, fill=1, stroke=0)
    canvas.restoreState()


def _normal_page(canvas: Any, doc: Any) -> None:
    canvas.saveState()
    canvas.setFillColor(ACCENT)
    canvas.rect(0, A4[1] - 4 * mm, A4[0], 4 * mm, fill=1, stroke=0)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#607080"))
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.drawString(2 * cm, 1.2 * cm, "AgentAudit-LookSec")
    canvas.restoreState()


def _build_doc(output_path: Path) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2.5 * cm,
        bottomMargin=2 * cm,
    )

    cover_frame = Frame(
        2 * cm, 2 * cm, A4[0] - 4 * cm, A4[1] - 4 * cm,
        id="cover_frame",
    )
    normal_frame = Frame(
        2 * cm, 2.5 * cm, A4[0] - 4 * cm, A4[1] - 5 * cm,
        id="normal_frame",
    )

    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover_frame], onPage=_cover_page),
        PageTemplate(id="normal", frames=[normal_frame], onPage=_normal_page),
    ])
    return doc


# ---------------------------------------------------------------------------
# Content builders
# ---------------------------------------------------------------------------

def _esc(text: Any) -> str:
    """Escape XML special characters for Paragraph."""
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _severity_badge(severity: str, styles: dict[str, ParagraphStyle]) -> Paragraph:
    color = SEVERITY_COLORS.get(severity, colors.HexColor("#607080"))
    return Paragraph(
        f'<font color="white"><b>{_esc(severity)}</b></font>',
        ParagraphStyle(
            f"badge_{severity}", parent=styles["table_cell_center"],
            backColor=color, borderPadding=(2, 4, 2, 4),
        ),
    )


def _build_cover(audit: AuditResult, styles: dict[str, ParagraphStyle]) -> list[Any]:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    repo = audit.profile
    summary = _build_summary(audit.findings, audit.evidence_graphs)

    elements: list[Any] = [
        Spacer(1, 6 * cm),
        Paragraph("AgentAudit-LookSec", styles["cover_title"]),
        Spacer(1, 0.5 * cm),
        Paragraph("Security Audit Report", styles["cover_sub"]),
        Spacer(1, 2 * cm),
        Paragraph(_esc(str(repo.root)), styles["cover_sub"]),
        Spacer(1, 0.3 * cm),
        Paragraph(f"Audit Mode: {_esc(audit.mode)}", styles["cover_sub"]),
        Paragraph(f"Generated: {now}", styles["cover_sub"]),
        Spacer(1, 2 * cm),
        Paragraph(f"Source Files: {len(repo.source_files)}", styles["cover_sub"]),
        Paragraph(
            f"Findings: {len(audit.findings)}  |  "
            f"Critical: {summary['critical']}  |  High: {summary['high']}  |  "
            f"Medium: {summary['medium']}  |  Low: {summary['low']}  |  Info: {summary['info']}",
            styles["cover_sub"],
        ),
        Spacer(1, 1 * cm),
        Paragraph(
            f"Verified / Confirmed: {summary['verified'] + summary['confirmed']}  |  "
            f"Priority: {summary['priority']}  |  "
            f"Needs Verification: {summary['needs_verification']}  |  "
            f"Rejected: {summary['rejected']}",
            styles["cover_sub"],
        ),
        NextPageTemplate("normal"),
        PageBreak(),
    ]
    return elements


def _build_summary(
    findings: list[Finding],
    evidence_graphs: list[EvidenceGraph],
) -> dict[str, int]:
    summary: dict[str, int] = {
        "critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0,
        "verified": 0, "confirmed": 0, "needs_verification": 0, "rejected": 0,
        "priority": 0,
    }
    for finding in findings:
        key = finding.severity.lower()
        summary[key] = summary.get(key, 0) + 1
        if finding.metadata.get("triage_tier") == "priority":
            summary["priority"] += 1
    for graph in evidence_graphs:
        if graph.decision == "Verified":
            summary["verified"] += 1
        elif graph.decision == "Confirmed":
            summary["confirmed"] += 1
        elif graph.decision == "Needs Verification":
            summary["needs_verification"] += 1
        elif graph.decision == "Rejected":
            summary["rejected"] += 1
    return summary


def _build_project_overview(
    profile: RepositoryProfile, mode: str, styles: dict[str, ParagraphStyle],
) -> list[Any]:
    elements: list[Any] = [
        Paragraph("Project Overview", styles["h1"]),
        Spacer(1, 4),
    ]

    langs = ", ".join(f"{k}({v})" for k, v in profile.languages.items()) or "Unknown"
    frameworks = ", ".join(profile.frameworks) or "None detected"
    deps = ", ".join(profile.dependency_files) or "None found"

    data = [
        ["Project Path", str(profile.root)],
        ["Audit Mode", mode],
        ["Source Files", str(len(profile.source_files))],
        ["Languages", langs],
        ["Frameworks", frameworks],
        ["Dependency Files", deps],
        ["Entry Points", str(len(profile.entry_points))],
        ["Symbols", str(len(profile.symbols))],
    ]

    table = Table(data, colWidths=[4 * cm, 12 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#607080")),
        ("FONTNAME", (0, 0), (-1, -1), styles["body"].fontName),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))
    return elements


def _build_risk_summary(
    findings: list[Finding],
    evidence_graphs: list[EvidenceGraph],
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    summary = _build_summary(findings, evidence_graphs)
    elements: list[Any] = [
        Paragraph("Risk Summary", styles["h1"]),
        Paragraph(
            "Scanner outputs are candidate risks. Only evidence-supported Verified or Confirmed items "
            "should be treated as validated vulnerabilities.",
            styles["small"],
        ),
        Spacer(1, 4),
    ]

    data = [
        [Paragraph("Severity", styles["table_header"]),
         Paragraph("Count", styles["table_header"]),
         Paragraph("Evidence Decision", styles["table_header"]),
         Paragraph("Count", styles["table_header"])],
        [Paragraph("Critical", styles["table_cell"]),
         Paragraph(str(summary["critical"]), styles["table_cell_center"]),
         Paragraph("Verified / Confirmed", styles["table_cell"]),
         Paragraph(str(summary["verified"] + summary["confirmed"]), styles["table_cell_center"])],
        [Paragraph("High", styles["table_cell"]),
         Paragraph(str(summary["high"]), styles["table_cell_center"]),
         Paragraph("Needs Verification", styles["table_cell"]),
         Paragraph(str(summary["needs_verification"]), styles["table_cell_center"])],
        [Paragraph("Medium", styles["table_cell"]),
         Paragraph(str(summary["medium"]), styles["table_cell_center"]),
         Paragraph("Rejected", styles["table_cell"]),
         Paragraph(str(summary["rejected"]), styles["table_cell_center"])],
        [Paragraph("Low", styles["table_cell"]),
         Paragraph(str(summary["low"]), styles["table_cell_center"]),
         Paragraph("Priority Triage", styles["table_cell"]),
         Paragraph(str(summary["priority"]), styles["table_cell_center"])],
        [Paragraph("Info", styles["table_cell"]),
         Paragraph(str(summary["info"]), styles["table_cell_center"]),
         Paragraph("Total Findings", styles["table_cell"]),
         Paragraph(str(len(findings)), styles["table_cell_center"])],
    ]

    table = Table(data, colWidths=[4 * cm, 3 * cm, 5 * cm, 3 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8f9fa")]),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))
    return elements


def _build_scanner_status(
    scanner_results: list[ScannerResult],
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    if not scanner_results:
        return []
    elements: list[Any] = [
        Paragraph("Scanner Execution Status", styles["h1"]),
        Spacer(1, 4),
    ]

    data = [
        [Paragraph("Scanner", styles["table_header"]),
         Paragraph("Status", styles["table_header"]),
         Paragraph("Findings", styles["table_header"]),
         Paragraph("Duration", styles["table_header"]),
         Paragraph("Message", styles["table_header"])],
    ]
    for result in scanner_results:
        data.append([
            Paragraph(_esc(result.name), styles["table_cell"]),
            Paragraph(_esc(result.status), styles["table_cell_center"]),
            Paragraph(str(len(result.findings)), styles["table_cell_center"]),
            Paragraph(f"{result.duration_seconds:.2f}s", styles["table_cell_center"]),
            Paragraph(_esc(result.message[:80]), styles["table_cell"]),
        ])

    table = Table(data, colWidths=[3 * cm, 2.5 * cm, 2 * cm, 2.5 * cm, 6 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8f9fa")]),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))
    return elements


def _build_findings_table(
    findings: list[Finding],
    evidence_graphs: list[EvidenceGraph],
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    if not findings:
        return [Paragraph("No findings detected.", styles["body"])]

    elements: list[Any] = [
        Paragraph("Findings Summary", styles["h1"]),
        Spacer(1, 4),
    ]

    graph_by_id = {g.finding_id: g for g in evidence_graphs}

    data = [
        [Paragraph("#", styles["table_header"]),
         Paragraph("Severity", styles["table_header"]),
         Paragraph("Category", styles["table_header"]),
         Paragraph("File", styles["table_header"]),
         Paragraph("Line", styles["table_header"]),
         Paragraph("Title", styles["table_header"]),
         Paragraph("Decision", styles["table_header"]),
         Paragraph("Coverage", styles["table_header"])],
    ]
    for i, finding in enumerate(findings, 1):
        graph = graph_by_id.get(finding.finding_id)
        data.append([
            Paragraph(str(i), styles["table_cell_center"]),
            _severity_badge(finding.severity, styles),
            Paragraph(_esc(finding.category), styles["table_cell"]),
            Paragraph(_esc(finding.file_path), styles["table_cell"]),
            Paragraph(str(finding.line), styles["table_cell_center"]),
            Paragraph(_esc(finding.title[:50]), styles["table_cell"]),
            Paragraph(_esc(graph.decision if graph else "N/A"), styles["table_cell_center"]),
            Paragraph(f"{graph.coverage:.2f}" if graph else "0.00", styles["table_cell_center"]),
        ])

    table = Table(data, colWidths=[1 * cm, 2 * cm, 2.5 * cm, 3 * cm, 1.2 * cm, 4 * cm, 2.3 * cm, 1.5 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8f9fa")]),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))
    return elements


def _build_finding_detail(
    finding: Finding,
    index: int,
    graph: EvidenceGraph | None,
    review: FindingReview | None,
    validation: ValidationResult | None,
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    elements: list[Any] = [
        Paragraph(f"Finding {index}: {_esc(finding.title)}", styles["h2"]),
        Spacer(1, 4),
    ]

    # Metadata grid
    meta_data = [
        [Paragraph("Severity", styles["small"]), _severity_badge(finding.severity, styles)],
        [Paragraph("Confidence", styles["small"]), Paragraph(_esc(finding.confidence), styles["table_cell"])],
        [Paragraph("Category", styles["small"]), Paragraph(_esc(finding.category), styles["table_cell"])],
        [Paragraph("Location", styles["small"]), Paragraph(_esc(f"{finding.file_path}:{finding.line}"), styles["table_cell"])],
        [Paragraph("Scanner", styles["small"]), Paragraph(_esc(finding.scanner), styles["table_cell"])],
    ]
    meta_table = Table(meta_data, colWidths=[3 * cm, 13 * cm])
    meta_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 8))

    # Code snippet
    if finding.snippet:
        snippet_text = _esc(finding.snippet.strip()[:500])
        elements.append(Paragraph("Code Snippet", styles["h3"]))
        elements.append(Paragraph(snippet_text, styles["code"]))
        elements.append(Spacer(1, 6))

    # Evidence and recommendation
    elements.append(Paragraph("Evidence", styles["h3"]))
    elements.append(Paragraph(_esc(finding.evidence), styles["body"]))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph("Recommendation", styles["h3"]))
    elements.append(Paragraph(_esc(finding.recommendation), styles["body"]))
    elements.append(Spacer(1, 6))

    # Evidence obligation graph
    if graph:
        elements.append(Paragraph("Evidence Obligation Graph", styles["h3"]))
        graph_meta = [
            [Paragraph("Decision", styles["small"]), Paragraph(_esc(graph.decision), styles["table_cell"])],
            [Paragraph("Coverage", styles["small"]), Paragraph(f"{graph.coverage:.2f}", styles["table_cell"])],
            [Paragraph("Missing", styles["small"]), Paragraph(_esc("; ".join(graph.missing_nodes) if graph.missing_nodes else "None"), styles["table_cell"])],
        ]
        graph_table = Table(graph_meta, colWidths=[3 * cm, 13 * cm])
        graph_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
            ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
        ]))
        elements.append(graph_table)
        elements.append(Spacer(1, 4))

        if graph.nodes:
            node_data = [
                [Paragraph("Node", styles["table_header"]),
                 Paragraph("Status", styles["table_header"]),
                 Paragraph("Source", styles["table_header"]),
                 Paragraph("Detail", styles["table_header"])],
            ]
            for node in graph.nodes:
                node_data.append([
                    Paragraph(_esc(node.label), styles["table_cell"]),
                    Paragraph(_esc(node.status), styles["table_cell_center"]),
                    Paragraph(_esc(node.source or "-"), styles["table_cell"]),
                    Paragraph(_esc(node.detail or "-"), styles["table_cell"]),
                ])
            node_table = Table(node_data, colWidths=[3.5 * cm, 2.5 * cm, 3 * cm, 7 * cm])
            node_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), DARK_BG),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8f9fa")]),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
            ]))
            elements.append(node_table)
        elements.append(Spacer(1, 6))

    # Review
    if review:
        elements.append(Paragraph("Review Conclusion", styles["h3"]))
        review_data = [
            [Paragraph("Reviewer", styles["small"]), Paragraph(_esc(review.reviewer), styles["table_cell"])],
            [Paragraph("Verdict", styles["small"]), Paragraph(_esc(review.verdict), styles["table_cell"])],
            [Paragraph("Confidence", styles["small"]), Paragraph(_esc(review.confidence), styles["table_cell"])],
            [Paragraph("Rationale", styles["small"]), Paragraph(_esc(review.rationale), styles["table_cell"])],
            [Paragraph("Risk Adjustment", styles["small"]), Paragraph(_esc(review.risk_adjustment), styles["table_cell"])],
        ]
        review_table = Table(review_data, colWidths=[3 * cm, 13 * cm])
        review_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
            ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
        ]))
        elements.append(review_table)

        if review.evidence_chain:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("Evidence Chain:", styles["small"]))
            for item in review.evidence_chain:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))

        if review.validation_plan:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("Validation Plan:", styles["small"]))
            for item in review.validation_plan:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))

        if review.false_positive_notes:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("False Positive Conditions:", styles["small"]))
            for item in review.false_positive_notes:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))
        elements.append(Spacer(1, 6))

    # Validation
    if validation:
        elements.append(Paragraph("Validation Artifacts", styles["h3"]))
        val_data = [
            [Paragraph("Status", styles["small"]), Paragraph(_esc(validation.status), styles["table_cell"])],
            [Paragraph("Type", styles["small"]), Paragraph(_esc(validation.validation_type), styles["table_cell"])],
            [Paragraph("Safety Level", styles["small"]), Paragraph(_esc(validation.safety_level), styles["table_cell"])],
            [Paragraph("Summary", styles["small"]), Paragraph(_esc(validation.summary), styles["table_cell"])],
        ]
        val_table = Table(val_data, colWidths=[3 * cm, 13 * cm])
        val_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
            ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
        ]))
        elements.append(val_table)

        if validation.steps:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("Steps:", styles["small"]))
            for item in validation.steps:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))

        if validation.payloads:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("Safe Payloads:", styles["small"]))
            for item in validation.payloads:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))

        if validation.artifacts:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("Artifacts:", styles["small"]))
            for item in validation.artifacts:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))

        if validation.limitations:
            elements.append(Spacer(1, 4))
            elements.append(Paragraph("Limitations:", styles["small"]))
            for item in validation.limitations:
                elements.append(Paragraph(f"  - {_esc(item)}", styles["body"]))
        elements.append(Spacer(1, 6))

    elements.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    elements.append(Spacer(1, 8))
    return elements


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def write_pdf_report(audit: AuditResult, output_path: Path) -> Path:
    """Generate a professional PDF audit report and return the output path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    styles = _build_styles()
    doc = _build_doc(output_path)

    # Build all content
    story: list[Any] = []

    # Cover page
    story.extend(_build_cover(audit, styles))

    # Project overview
    story.extend(_build_project_overview(audit.profile, audit.mode, styles))

    # Risk summary
    story.extend(_build_risk_summary(audit.findings, audit.evidence_graphs, styles))

    # Scanner status
    story.extend(_build_scanner_status(audit.scanner_results, styles))

    # Findings summary table
    story.extend(_build_findings_table(audit.findings, audit.evidence_graphs, styles))

    # Per-finding details
    graph_by_id = {g.finding_id: g for g in audit.evidence_graphs}
    review_by_id = {r.finding_id: r for r in audit.reviews}
    validation_by_id = {v.finding_id: v for v in audit.validations}

    for i, finding in enumerate(audit.findings, 1):
        story.extend(_build_finding_detail(
            finding=finding,
            index=i,
            graph=graph_by_id.get(finding.finding_id),
            review=review_by_id.get(finding.finding_id),
            validation=validation_by_id.get(finding.finding_id),
            styles=styles,
        ))

    # If no findings, add a note
    if not audit.findings:
        story.append(Paragraph("No findings were detected during this audit.", styles["body"]))

    doc.build(story)
    return output_path
