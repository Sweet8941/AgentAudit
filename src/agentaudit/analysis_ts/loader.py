from __future__ import annotations

from typing import Any

_LANG_MAP: dict[str, str] = {
    "JavaScript": "javascript",
    "TypeScript": "typescript",
    "PHP": "php",
    "Java": "java",
    "Go": "go",
    "C": "c",
    "C/C++": "cpp",
}

_AVAILABLE = False
_parsers: dict[str, Any] = {}

try:
    import tree_sitter_python as _ts_python
    import tree_sitter_javascript as _ts_js
    import tree_sitter_php as _ts_php
    import tree_sitter_java as _ts_java
    import tree_sitter_go as _ts_go
    import tree_sitter_c as _ts_c
    import tree_sitter_cpp as _ts_cpp
    from tree_sitter import Language, Parser
    _AVAILABLE = True

    _LANG_MODULES = {
        "JavaScript": _ts_js,
        "TypeScript": _ts_js,
        "PHP": _ts_php,
        "Java": _ts_java,
        "Go": _ts_go,
        "C": _ts_c,
        "C/C++": _ts_cpp,
    }
except ImportError:
    _LANG_MODULES = {}


def is_available() -> bool:
    return _AVAILABLE


def get_language_parser(language: str) -> Any | None:
    if not _AVAILABLE:
        return None
    if language in _parsers:
        return _parsers[language]

    module = _LANG_MODULES.get(language)
    if module is None:
        return None

    lang_func = getattr(module, "language", None)
    if lang_func is None:
        for attr_name in dir(module):
            if attr_name.startswith("language_"):
                lang_func = getattr(module, attr_name)
                break
    if lang_func is None:
        return None

    try:
        lang = Language(lang_func())
        parser = Parser(lang)
        _parsers[language] = parser
        return parser
    except Exception:
        return None
