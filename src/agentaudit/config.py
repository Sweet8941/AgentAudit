from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def load_env_file(path: Path | None = None) -> None:
    env_path = path or Path.cwd() / ".env"
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and (key not in os.environ or os.environ.get(key, "").strip() == ""):
            os.environ[key] = value


@dataclass(frozen=True)
class LLMConfig:
    profile: str
    provider: str
    base_url: str
    api_key: str
    model: str
    timeout_seconds: float = 60.0
    max_tokens: int = 1600
    temperature: float = 0.1
    enable_thinking: bool = False
    thinking_budget: int | None = None
    enabled: bool = False

    @property
    def is_ready(self) -> bool:
        return bool(self.enabled and self.base_url and self.api_key and self.model)


def load_llm_config(
    env_path: Path | None = None,
    enabled: bool | None = None,
    profile: str | None = None,
) -> LLMConfig:
    load_env_file(env_path)
    env_enabled = os.environ.get("AGENTAUDIT_LLM_ENABLED", "").lower() in {"1", "true", "yes", "on"}
    active_profile = (profile or _env_text("AGENTAUDIT_LLM_PROFILE", "xfyun")).lower()
    if active_profile == "aihubmix":
        return LLMConfig(
            profile="aihubmix",
            provider="openai-compatible",
            base_url=_env_text("AIHUBMIX_BASE_URL", "https://aihubmix.com/v1").rstrip("/"),
            api_key=_env_text("AIHUBMIX_API_KEY", ""),
            model=_env_text("AIHUBMIX_MODEL", "gpt-4o-mini"),
            timeout_seconds=_env_float("AIHUBMIX_TIMEOUT_SECONDS", _env_float("AGENTAUDIT_LLM_TIMEOUT_SECONDS", 60.0)),
            max_tokens=_env_int("AIHUBMIX_MAX_TOKENS", _env_int("AGENTAUDIT_LLM_MAX_TOKENS", 1600)),
            temperature=_env_float("AIHUBMIX_TEMPERATURE", _env_float("AGENTAUDIT_LLM_TEMPERATURE", 0.1)),
            enabled=env_enabled if enabled is None else enabled,
        )
    if active_profile == "xfyun":
        return LLMConfig(
            profile="xfyun",
            provider="openai-compatible",
            base_url=_env_text("XFYUN_BASE_URL", _env_text("AGENTAUDIT_LLM_BASE_URL", "https://maas-coding-api.cn-huabei-1.xf-yun.com/v2")).rstrip("/"),
            api_key=_env_text("XFYUN_API_KEY", _env_text("AGENTAUDIT_LLM_API_KEY", "")),
            model=_env_text("XFYUN_MODEL", _env_text("AGENTAUDIT_LLM_MODEL", "astron-code-latest")),
            timeout_seconds=_env_float("XFYUN_TIMEOUT_SECONDS", _env_float("AGENTAUDIT_LLM_TIMEOUT_SECONDS", 120.0)),
            max_tokens=_env_int("XFYUN_MAX_TOKENS", _env_int("AGENTAUDIT_LLM_MAX_TOKENS", 2000)),
            temperature=_env_float("XFYUN_TEMPERATURE", _env_float("AGENTAUDIT_LLM_TEMPERATURE", 0.1)),
            enabled=env_enabled if enabled is None else enabled,
        )
    if active_profile == "siliconflow":
        return LLMConfig(
            profile="siliconflow",
            provider="openai-compatible",
            base_url=_env_text("SILICONFLOW_BASE_URL", "https://api.siliconflow.cn/v1").rstrip("/"),
            api_key=_env_text("SILICONFLOW_API_KEY", ""),
            model=_env_text("SILICONFLOW_MODEL", "Qwen/Qwen3.5-397B-A17B"),
            timeout_seconds=_env_float("SILICONFLOW_TIMEOUT_SECONDS", _env_float("AGENTAUDIT_LLM_TIMEOUT_SECONDS", 120.0)),
            max_tokens=_env_int("SILICONFLOW_MAX_TOKENS", _env_int("AGENTAUDIT_LLM_MAX_TOKENS", 1600)),
            temperature=_env_float("SILICONFLOW_TEMPERATURE", _env_float("AGENTAUDIT_LLM_TEMPERATURE", 0.1)),
            enable_thinking=_env_bool("SILICONFLOW_ENABLE_THINKING", False),
            thinking_budget=_env_optional_int("SILICONFLOW_THINKING_BUDGET"),
            enabled=env_enabled if enabled is None else enabled,
        )
    if active_profile == "deepseek":
        return LLMConfig(
            profile="deepseek",
            provider="openai-compatible",
            base_url=_env_text("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/"),
            api_key=_env_text("DEEPSEEK_API_KEY", ""),
            model=_env_text("DEEPSEEK_MODEL", "deepseek-v4-pro"),
            timeout_seconds=_env_float("DEEPSEEK_TIMEOUT_SECONDS", _env_float("AGENTAUDIT_LLM_TIMEOUT_SECONDS", 120.0)),
            max_tokens=_env_int("DEEPSEEK_MAX_TOKENS", _env_int("AGENTAUDIT_LLM_MAX_TOKENS", 1600)),
            temperature=_env_float("DEEPSEEK_TEMPERATURE", _env_float("AGENTAUDIT_LLM_TEMPERATURE", 0.1)),
            enable_thinking=_env_bool("DEEPSEEK_ENABLE_THINKING", False),
            thinking_budget=_env_optional_int("DEEPSEEK_THINKING_BUDGET"),
            enabled=env_enabled if enabled is None else enabled,
        )
    return LLMConfig(
        profile=active_profile,
        provider=_env_text("AGENTAUDIT_LLM_PROVIDER", "openai-compatible"),
        base_url=_env_text("AGENTAUDIT_LLM_BASE_URL", "").rstrip("/"),
        api_key=_env_text("AGENTAUDIT_LLM_API_KEY", ""),
        model=_env_text("AGENTAUDIT_LLM_MODEL", ""),
        timeout_seconds=_env_float("AGENTAUDIT_LLM_TIMEOUT_SECONDS", 60.0),
        max_tokens=_env_int("AGENTAUDIT_LLM_MAX_TOKENS", 1600),
        temperature=_env_float("AGENTAUDIT_LLM_TEMPERATURE", 0.1),
        enabled=env_enabled if enabled is None else enabled,
    )


def load_role_llm_config(
    role: str,
    enabled: bool | None = None,
    fallback_profile: str | None = None,
) -> LLMConfig:
    load_env_file()
    role_key = role.upper().replace("-", "_")
    profile = _env_text(f"AGENTAUDIT_LLM_{role_key}_PROFILE", fallback_profile or _env_text("AGENTAUDIT_LLM_PROFILE", "xfyun"))
    explicit_base_url = _env_text(f"AGENTAUDIT_LLM_{role_key}_BASE_URL", "")
    explicit_api_key = _env_text(f"AGENTAUDIT_LLM_{role_key}_API_KEY", "")
    explicit_model = _env_text(f"AGENTAUDIT_LLM_{role_key}_MODEL", "")
    if explicit_base_url or explicit_api_key or explicit_model:
        base = load_llm_config(enabled=enabled, profile=profile)
        return LLMConfig(
            profile=f"{profile}:{role_key.lower()}",
            provider=_env_text(f"AGENTAUDIT_LLM_{role_key}_PROVIDER", base.provider),
            base_url=(explicit_base_url or base.base_url).rstrip("/"),
            api_key=explicit_api_key or base.api_key,
            model=explicit_model or base.model,
            timeout_seconds=_env_float(f"AGENTAUDIT_LLM_{role_key}_TIMEOUT_SECONDS", base.timeout_seconds),
            max_tokens=_env_int(f"AGENTAUDIT_LLM_{role_key}_MAX_TOKENS", base.max_tokens),
            temperature=_env_float(f"AGENTAUDIT_LLM_{role_key}_TEMPERATURE", base.temperature),
            enable_thinking=_env_bool(f"AGENTAUDIT_LLM_{role_key}_ENABLE_THINKING", base.enable_thinking),
            thinking_budget=_env_optional_int(f"AGENTAUDIT_LLM_{role_key}_THINKING_BUDGET", base.thinking_budget),
            enabled=base.enabled if enabled is None else enabled,
        )
    return load_llm_config(enabled=enabled, profile=profile)


def _env_text(name: str, default: str) -> str:
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        return default
    return value.strip()


def _env_float(name: str, default: float) -> float:
    value = _env_text(name, "")
    if not value:
        return default
    try:
        return float(value)
    except ValueError:
        return default


def _env_int(name: str, default: int) -> int:
    value = _env_text(name, "")
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def _env_optional_int(name: str, default: int | None = None) -> int | None:
    value = _env_text(name, "")
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def _env_bool(name: str, default: bool = False) -> bool:
    value = _env_text(name, "")
    if not value:
        return default
    return value.lower() in {"1", "true", "yes", "on"}
