from __future__ import annotations

from pathlib import Path
from typing import Any

from agentaudit.models import SourceFile


def resolve_cross_file(
    root: Path,
    source_files: list[SourceFile],
    flows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Join tainted call edges to parameter-to-sink flows across functions/files."""
    del root, source_files

    sink_flows = [
        flow
        for flow in flows
        if flow.get("type") == "source_to_sink"
        and _uses_function_parameter(flow.get("sources"))
        and str(flow.get("function", ""))
    ]
    call_edges = [flow for flow in flows if flow.get("type") == "call_edge" and flow.get("sources")]

    resolved: list[dict[str, Any]] = []
    seen: set[tuple[str, int, str, int, str]] = set()
    for sink_flow in sink_flows:
        sink_function = str(sink_flow.get("function"))
        for call_edge in call_edges:
            callee = str(call_edge.get("callee", ""))
            if not _calls_function(callee, sink_function):
                continue
            sink_file = str(sink_flow.get("file", ""))
            caller_file = str(call_edge.get("file", ""))
            sink_line = _as_int(sink_flow.get("sink_line"))
            call_line = _as_int(call_edge.get("call_line"))
            key = (sink_file, sink_line, caller_file, call_line, sink_function)
            if key in seen:
                continue
            seen.add(key)
            cross_file = sink_file != caller_file
            resolved.append(
                {
                    "type": "cross_file_source_to_sink" if cross_file else "cross_function_source_to_sink",
                    "file": sink_file,
                    "function": sink_function,
                    "function_line": sink_flow.get("function_line", 0),
                    "sink": sink_flow.get("sink", ""),
                    "sink_type": sink_flow.get("sink_type", ""),
                    "sink_line": sink_line,
                    "sources": call_edge.get("sources", []),
                    "source_file": caller_file,
                    "source_function": call_edge.get("function", ""),
                    "source_line": call_line,
                    "cross_file": cross_file,
                    "summary": (
                        f"{caller_file}:{call_line} passes externally influenced data from "
                        f"{call_edge.get('function', '<anonymous>')} into {sink_file}:{sink_line} "
                        f"{sink_function}(), reaching {sink_flow.get('sink', 'a security sink')}."
                    ),
                }
            )
    return resolved[:500]


def _uses_function_parameter(sources: Any) -> bool:
    return any(
        isinstance(source, dict) and source.get("source") == "function_parameter"
        for source in (sources or [])
    )


def _calls_function(callee: str, function: str) -> bool:
    return callee == function or callee.endswith(f".{function}")


def _as_int(value: Any) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0
