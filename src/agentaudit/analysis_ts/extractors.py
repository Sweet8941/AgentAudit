from __future__ import annotations

from typing import Any

from agentaudit.models import SourceFile
from agentaudit.analysis_ts.loader import get_language_parser

LANGUAGE_SINKS: dict[str, dict[str, str]] = {
    "JavaScript": {
        "eval": "unsafe_evaluation",
        "child_process.exec": "command_execution",
        "child_process.execSync": "command_execution",
        "fs.readFile": "file_access",
        "fs.readFileSync": "file_access",
    },
    "PHP": {
        "system": "command_execution",
        "shell_exec": "command_execution",
        "passthru": "command_execution",
        "exec": "command_execution",
        "mysql_query": "sql_execution",
        "mysqli_query": "sql_execution",
        "eval": "unsafe_evaluation",
    },
    "Java": {
        "Runtime.exec": "command_execution",
        "ProcessBuilder": "command_execution",
        "Statement.execute": "sql_execution",
        "Statement.executeQuery": "sql_execution",
    },
    "Go": {
        "exec.Command": "command_execution",
        "os/exec.Command": "command_execution",
        "sql.DB.Query": "sql_execution",
        "sql.DB.Exec": "sql_execution",
    },
    "C": {
        "system": "command_execution",
        "popen": "command_execution",
        "execl": "command_execution",
        "execv": "command_execution",
        "gets": "buffer_overflow",
        "strcpy": "buffer_overflow",
        "sprintf": "buffer_overflow",
    },
}

LANGUAGE_SOURCES: dict[str, set[str]] = {
    "JavaScript": {"req.query", "req.body", "req.params", "req.headers", "process.argv", "process.env"},
    "PHP": {"$_GET", "$_POST", "$_REQUEST", "$_COOKIE", "$_SERVER"},
    "Java": {"request.getParameter", "request.getHeader", "System.getenv"},
    "Go": {"r.URL.Query", "r.FormValue", "r.Header.Get", "os.Args", "os.Getenv"},
    "C": {"argv", "getenv", "fgets", "read"},
}


def extract_flows_for_language(
    source_file: SourceFile,
    source_text: str,
) -> list[dict[str, Any]]:
    language = source_file.language
    parser = get_language_parser(language)
    if parser is None:
        return []

    sinks = LANGUAGE_SINKS.get(language, {})
    sources = LANGUAGE_SOURCES.get(language, set())
    if not sinks and not sources:
        return []

    try:
        tree = parser.parse(source_text.encode("utf-8"))
    except Exception:
        return []

    flows: list[dict[str, Any]] = []
    root = tree.root_node

    for func_node in _find_functions(root, language):
        func_name = _function_name(func_node, language)
        func_line = func_node.start_point[0] + 1

        scope: dict[str, str] = {}
        for child in func_node.children:
            _track_assignments(child, language, sources, scope)

        for call_node in _find_calls(func_node):
            call_name = _call_name_from_node(call_node, language)
            if not call_name:
                continue

            sink_type = _match_sink(call_name, sinks)
            call_line = call_node.start_point[0] + 1

            if sink_type:
                tainted = _tainted_args(call_node, scope, sources, language)
                if tainted:
                    flows.append({
                        "type": "source_to_sink",
                        "file": source_file.relative_path,
                        "function": func_name,
                        "function_line": func_line,
                        "sink": call_name,
                        "sink_type": sink_type,
                        "sink_line": call_line,
                        "sources": tainted,
                        "summary": (
                            f"{source_file.relative_path}:{call_line} 中 `{func_name}` 将 "
                            f"{', '.join(t['name'] for t in tainted)} 传入 `{call_name}`。"
                        ),
                    })
                else:
                    flows.append({
                        "type": "sink_observed",
                        "file": source_file.relative_path,
                        "function": func_name,
                        "function_line": func_line,
                        "sink": call_name,
                        "sink_type": sink_type,
                        "sink_line": call_line,
                        "sources": [],
                        "summary": f"{source_file.relative_path}:{call_line} 中 `{func_name}` 调用了 `{call_name}`。",
                    })

            if not sink_type:
                tainted = _tainted_args(call_node, scope, sources, language)
                if tainted:
                    flows.append({
                        "type": "call_edge",
                        "file": source_file.relative_path,
                        "function": func_name,
                        "function_line": func_line,
                        "callee": call_name,
                        "call_line": call_line,
                        "sources": tainted,
                        "summary": f"{source_file.relative_path}:{call_line} calls {call_name} with externally influenced data.",
                    })

    return flows


def _find_functions(root, language: str) -> list:
    func_types = {
        "JavaScript": {"function_declaration", "arrow_function", "method_definition"},
        "TypeScript": {"function_declaration", "arrow_function", "method_definition"},
        "PHP": {"function_definition", "method_declaration"},
        "Java": {"method_declaration"},
        "Go": {"function_declaration", "method_declaration"},
        "C": {"function_definition"},
        "C/C++": {"function_definition"},
    }
    target_types = func_types.get(language, {"function_definition"})
    result = []
    _walk_collect(root, target_types, result)
    return result


def _walk_collect(node, target_types, result):
    if node.type in target_types:
        result.append(node)
        return
    for child in node.children:
        _walk_collect(child, target_types, result)


def _find_calls(func_node) -> list:
    result = []
    _walk_collect(func_node, {"call_expression"}, result)
    return result


def _function_name(func_node, language: str) -> str:
    for child in func_node.children:
        if child.type in ("identifier", "name", "property_identifier"):
            return child.text.decode("utf-8") if hasattr(child.text, "decode") else str(child.text)
        if child.type == "function_declarator":
            for sub in child.children:
                if sub.type in ("identifier", "name"):
                    return sub.text.decode("utf-8") if hasattr(sub.text, "decode") else str(sub.text)
        if child.type == "method_declarator":
            for sub in child.children:
                if sub.type in ("identifier", "name", "property_identifier"):
                    return sub.text.decode("utf-8") if hasattr(sub.text, "decode") else str(sub.text)
    return "<anonymous>"


def _call_name_from_node(call_node, language: str) -> str | None:
    func = call_node.child_by_field_name("function")
    if func is None:
        if call_node.children:
            func = call_node.children[0]
        else:
            return None
    return _resolve_name(func)


def _resolve_name(node) -> str | None:
    if node.type == "identifier":
        text = node.text.decode("utf-8") if hasattr(node.text, "decode") else str(node.text)
        return text
    if node.type == "member_expression":
        obj = node.child_by_field_name("object")
        prop = node.child_by_field_name("property")
        if obj and prop:
            obj_name = _resolve_name(obj)
            prop_text = prop.text.decode("utf-8") if hasattr(prop.text, "decode") else str(prop.text)
            if obj_name:
                return f"{obj_name}.{prop_text}"
    if node.type in ("parenthesized_expression",):
        for child in node.children:
            name = _resolve_name(child)
            if name:
                return name
    return None


def _match_sink(call_name: str, sinks: dict[str, str]) -> str | None:
    if call_name in sinks:
        return sinks[call_name]
    for sink_name, sink_type in sinks.items():
        if call_name.endswith(f".{sink_name}") or call_name == sink_name:
            return sink_type
    return None


def _track_assignments(node, language: str, sources: set[str], scope: dict[str, str]) -> None:
    if node.type in ("assignment_expression", "variable_declarator"):
        left = node.child_by_field_name("left") or node.children[0] if node.children else None
        right = node.child_by_field_name("right") or (node.children[1] if len(node.children) > 1 else None)
        if left and right:
            var_name = _resolve_name(left)
            if var_name:
                right_text = right.text.decode("utf-8") if hasattr(right.text, "decode") else str(right.text)
                for src in sources:
                    if src in right_text:
                        scope[var_name] = src


def _tainted_args(call_node, scope: dict[str, str], sources: set[str], language: str) -> list[dict[str, str]]:
    tainted: list[dict[str, str]] = []
    args_node = call_node.child_by_field_name("arguments")
    if args_node is None:
        for child in call_node.children:
            if child.type in ("argument_list", "arguments"):
                args_node = child
                break
    if args_node is None:
        return []

    for arg in args_node.children:
        if arg.type in ("(", ")", ",", ";"):
            continue
        arg_text = arg.text.decode("utf-8") if hasattr(arg.text, "decode") else str(arg.text)
        for src in sources:
            if src in arg_text:
                tainted.append({"name": src, "source": src})
        for var, src in scope.items():
            if var in arg_text:
                tainted.append({"name": var, "source": src})

    seen: set[tuple[str, str]] = set()
    deduped: list[dict[str, str]] = []
    for item in tainted:
        key = (item["name"], item["source"])
        if key not in seen:
            seen.add(key)
            deduped.append(item)
    return deduped
