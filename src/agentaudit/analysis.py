from __future__ import annotations

import ast
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from agentaudit.models import SourceFile


SOURCE_NAMES = {
    "request.args",
    "request.form",
    "request.json",
    "request.values",
    "request.get_json",
    "input",
    "sys.argv",
    "os.environ",
}

SINK_NAMES = {
    "os.system": "command_execution",
    "subprocess.run": "command_execution",
    "subprocess.call": "command_execution",
    "subprocess.Popen": "command_execution",
    "eval": "unsafe_evaluation",
    "exec": "unsafe_evaluation",
    "cursor.execute": "sql_execution",
    "execute": "sql_execution",
    "open": "file_access",
}


@dataclass
class FunctionContext:
    name: str
    file: str
    line: int
    args: list[str]
    assigned_sources: dict[str, str] = field(default_factory=dict)
    direct_sources: list[dict[str, Any]] = field(default_factory=list)
    sinks: list[dict[str, Any]] = field(default_factory=list)
    calls: list[dict[str, Any]] = field(default_factory=list)


def analyze_data_flows(root: Path, source_files: list[SourceFile]) -> list[dict[str, Any]]:
    flows: list[dict[str, Any]] = []
    for source_file in source_files:
        if source_file.language == "Python":
            flows.extend(_analyze_python_file(root, source_file))

    from agentaudit.analysis_ts import is_available as _ts_available, extract_flows_for_language, resolve_cross_file
    if _ts_available():
        for sf in source_files:
            if sf.language == "Python":
                continue
            path = root / sf.relative_path
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            flows.extend(extract_flows_for_language(sf, text))
    # The cross-function resolver also consumes Python AST call edges, so it
    # remains useful even when optional Tree-sitter grammars are unavailable.
    flows.extend(resolve_cross_file(root, source_files, flows))

    return flows[:1500]


def _analyze_python_file(root: Path, source_file: SourceFile) -> list[dict[str, Any]]:
    path = root / source_file.relative_path
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="ignore"))
    except (OSError, SyntaxError):
        return []

    flows: list[dict[str, Any]] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            context = FunctionContext(
                name=node.name,
                file=source_file.relative_path,
                line=node.lineno,
                args=[arg.arg for arg in node.args.args],
            )
            visitor = _PythonFunctionVisitor(context)
            visitor.visit(node)
            flows.extend(_flows_from_context(context))
    return flows


class _PythonFunctionVisitor(ast.NodeVisitor):
    def __init__(self, context: FunctionContext) -> None:
        self.context = context

    def visit_Assign(self, node: ast.Assign) -> None:
        source = _source_label(node.value)
        if source:
            for target in node.targets:
                for name in _target_names(target):
                    self.context.assigned_sources[name] = source
                    self.context.direct_sources.append(
                        {"kind": "source_assignment", "variable": name, "source": source, "line": node.lineno}
                    )
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        call_name = _call_name(node.func)
        if call_name:
            self.context.calls.append(
                {
                    "name": call_name,
                    "line": node.lineno,
                    "sources": _tainted_arguments(node, self.context),
                }
            )
        source = _source_label(node)
        if source:
            self.context.direct_sources.append({"kind": "source_call", "source": source, "line": node.lineno})
        sink_type = _sink_type(call_name)
        if sink_type:
            tainted_args = _tainted_arguments(node, self.context)
            self.context.sinks.append(
                {
                    "sink": call_name,
                    "sink_type": sink_type,
                    "line": node.lineno,
                    "tainted_arguments": tainted_args,
                    "argument_summary": _argument_summary(node),
                }
            )
        self.generic_visit(node)


def _flows_from_context(context: FunctionContext) -> list[dict[str, Any]]:
    flows: list[dict[str, Any]] = []
    for sink in context.sinks:
        if sink["tainted_arguments"]:
            flows.append(
                {
                    "type": "source_to_sink",
                    "file": context.file,
                    "function": context.name,
                    "function_line": context.line,
                    "sink": sink["sink"],
                    "sink_type": sink["sink_type"],
                    "sink_line": sink["line"],
                    "sources": sink["tainted_arguments"],
                    "summary": (
                        f"{context.file}:{sink['line']} 中 `{context.name}` 将 "
                        f"{', '.join(item['name'] for item in sink['tainted_arguments'])} "
                        f"传入 `{sink['sink']}`。"
                    ),
                }
            )
        else:
            flows.append(
                {
                    "type": "sink_observed",
                    "file": context.file,
                    "function": context.name,
                    "function_line": context.line,
                    "sink": sink["sink"],
                    "sink_type": sink["sink_type"],
                    "sink_line": sink["line"],
                    "sources": [],
                    "summary": f"{context.file}:{sink['line']} 中 `{context.name}` 调用了 `{sink['sink']}`。",
                }
            )
    for source in context.direct_sources:
        flows.append(
            {
                "type": "source_observed",
                "file": context.file,
                "function": context.name,
                "function_line": context.line,
                "source": source["source"],
                "source_line": source["line"],
                "summary": f"{context.file}:{source['line']} 中 `{context.name}` 读取了 `{source['source']}`。",
            }
        )
    for call in context.calls:
        if not call.get("sources"):
            continue
        flows.append(
            {
                "type": "call_edge",
                "file": context.file,
                "function": context.name,
                "function_line": context.line,
                "callee": call["name"],
                "call_line": call["line"],
                "sources": call["sources"],
                "summary": f"{context.file}:{call['line']} calls {call['name']} with externally influenced data.",
            }
        )
    return flows


def _target_names(node: ast.AST) -> list[str]:
    if isinstance(node, ast.Name):
        return [node.id]
    if isinstance(node, (ast.Tuple, ast.List)):
        names: list[str] = []
        for item in node.elts:
            names.extend(_target_names(item))
        return names
    return []


def _source_label(node: ast.AST) -> str | None:
    name = _call_name(node.func) if isinstance(node, ast.Call) else _call_name(node)
    if not name:
        return None
    if name in SOURCE_NAMES:
        return name
    for source_name in SOURCE_NAMES:
        if name.startswith(f"{source_name}.") or name == source_name:
            return source_name
    return None


def _sink_type(call_name: str | None) -> str | None:
    if not call_name:
        return None
    if call_name in SINK_NAMES:
        return SINK_NAMES[call_name]
    if call_name.endswith(".execute"):
        return "sql_execution"
    return None


def _tainted_arguments(node: ast.Call, context: FunctionContext) -> list[dict[str, str]]:
    tainted: list[dict[str, str]] = []
    for argument in list(node.args) + [keyword.value for keyword in node.keywords]:
        for name in sorted(_names_in_expression(argument)):
            if name in context.args:
                tainted.append({"name": name, "source": "function_parameter"})
            elif name in context.assigned_sources:
                tainted.append({"name": name, "source": context.assigned_sources[name]})
        source = _source_label(argument)
        if source:
            tainted.append({"name": source, "source": source})
    return _dedupe_tainted(tainted)


def _dedupe_tainted(items: list[dict[str, str]]) -> list[dict[str, str]]:
    seen: set[tuple[str, str]] = set()
    result: list[dict[str, str]] = []
    for item in items:
        key = (item["name"], item["source"])
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def _names_in_expression(node: ast.AST) -> set[str]:
    return {child.id for child in ast.walk(node) if isinstance(child, ast.Name)}


def _argument_summary(node: ast.Call) -> str:
    parts: list[str] = []
    for argument in node.args:
        parts.append(type(argument).__name__)
    for keyword in node.keywords:
        parts.append(f"{keyword.arg or 'kw'}={type(keyword.value).__name__}")
    return ", ".join(parts)


def _call_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = _call_name(node.value)
        return f"{parent}.{node.attr}" if parent else node.attr
    if isinstance(node, ast.Subscript):
        return _call_name(node.value)
    if isinstance(node, ast.Call):
        return _call_name(node.func)
    return None
