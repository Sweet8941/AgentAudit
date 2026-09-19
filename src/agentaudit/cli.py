from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .agents.orchestrator import OrchestratorAgent
from .agents.review import create_review_agent
from .batch import run_batch as run_batch_job
from .config import load_llm_config
from .llm import LLMError, OpenAICompatibleClient
from .models import BudgetConfig
from .modes import resolve_mode
from .progress import console_progress
from .repo_fetcher import resolve_repository_target
from .report import write_audit_result
from .scanners.runner import scanner_choices
from .web import serve_reports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentaudit",
        description="Audit an open-source project and generate security findings.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan = subparsers.add_parser("scan", help="Scan a local project directory.")
    scan.add_argument("target", help="Local project directory to scan.")
    scan.add_argument(
        "--out",
        default="reports",
        help="Output directory for JSON and Markdown reports.",
    )
    scan.add_argument(
        "--scanner",
        action="append",
        choices=scanner_choices(),
        help=(
            "Scanner to run. Repeat this option for multiple scanners. "
            "Defaults to rules. Use 'all' for every registered scanner."
        ),
    )
    scan.add_argument(
        "--review",
        action="store_true",
        help="Run the heuristic verification agent after scanning. Enabled by default in audit modes.",
    )
    scan.add_argument(
        "--validate",
        action="store_true",
        help="Generate safe local validation artifacts for findings. Enabled by default in audit modes.",
    )
    scan.add_argument(
        "--mode",
        choices=["fast", "standard", "deep", "ci", "research", "manual"],
        default="standard",
        help="Audit mode used by the orchestrator.",
    )
    scan.add_argument(
        "--no-review",
        action="store_true",
        help="Skip the verifier agent.",
    )
    scan.add_argument(
        "--no-validate",
        action="store_true",
        help="Skip safe PoC and validation artifact generation.",
    )
    scan.add_argument(
        "--llm",
        action="store_true",
        help="Use the configured real LLM verifier. Reads .env or AGENTAUDIT_LLM_* environment variables.",
    )
    scan.add_argument(
        "--llm-profile",
        choices=["xfyun", "siliconflow", "deepseek", "aihubmix", "default"],
        default=None,
        help="LLM profile to use when --llm is enabled. Defaults to xfyun.",
    )
    scan.add_argument(
        "--llm-rounds",
        type=int,
        default=1,
        help="Number of complete Critic/Judge refinement cycles after the Auditor pass. One cycle runs Auditor -> Critic -> Judge.",
    )
    scan.add_argument(
        "--llm-top-n",
        type=int,
        default=20,
        help="Only send the top N highest-risk findings to the real LLM. Heuristic review still covers all findings.",
    )
    scan.add_argument(
        "--runtime-execute",
        action="store_true",
        help="Build the generated Docker image, start the target service, run harmless HTTP probes, collect logs, and stop the container.",
    )
    scan.add_argument(
        "--budget-iterations",
        type=int,
        default=None,
        help="Max iterations per finding in the evidence-driven loop. Default depends on mode (3 for standard, 5 for deep, 8 for research).",
    )
    scan.add_argument(
        "--budget-total",
        type=int,
        default=None,
        help="Max total iterations across all findings. Default depends on mode.",
    )
    scan.add_argument(
        "--search",
        choices=["beam", "mcts", "none"],
        default=None,
        help="Search strategy for complex candidate vulnerabilities. Default depends on mode (beam for standard, mcts for deep/research).",
    )
    scan.add_argument(
        "--resume",
        action="store_true",
        help="Resume a previously interrupted audit from the last checkpoint.",
    )
    scan.add_argument(
        "--include-tests",
        action="store_true",
        help="Include findings from test, example, and vendor directories (filtered by default).",
    )
    scan.add_argument(
        "--budget-soft",
        type=float,
        default=None,
        help="Soft budget limit in CNY for LLM calls (default: 120).",
    )
    scan.add_argument(
        "--budget-hard",
        type=float,
        default=None,
        help="Hard budget limit in CNY for LLM calls (default: 150).",
    )
    scan.add_argument(
        "--budget-ledger",
        default=None,
        help="Shared JSONL ledger for a multi-command LLM campaign. Defaults beside the output directory.",
    )

    runtime_smoke = subparsers.add_parser(
        "runtime-smoke",
        help="Only detect, build, start, health-check, and clean up a target runtime.",
    )
    runtime_smoke.add_argument("target", help="Local project directory to start.")
    runtime_smoke.add_argument("--out", default="reports/runtime-smoke", help="Runtime artifact directory.")
    runtime_smoke.add_argument(
        "--wait",
        type=int,
        default=600,
        help="Maximum service readiness wait in seconds (default: 600).",
    )

    batch = subparsers.add_parser("batch", help="Run scans from a target manifest.")
    batch.add_argument("manifest", help="JSON target manifest to evaluate.")
    batch.add_argument(
        "--out",
        default="reports/batch",
        help="Output directory for batch summary and per-target reports.",
    )
    batch.add_argument(
        "--mode",
        choices=["fast", "standard", "deep", "ci", "research", "manual"],
        default="standard",
        help="Unified orchestrator mode for every target. Use research for the formal LLM-20 experiment.",
    )
    batch.add_argument(
        "--scanner",
        action="append",
        choices=scanner_choices(),
        help=(
            "Scanner to run for each local target. Repeat this option for multiple scanners. "
            "Defaults to rules."
        ),
    )
    batch.add_argument(
        "--review",
        action="store_true",
        help="Run the heuristic verification agent for each scanned target.",
    )
    batch.add_argument(
        "--validate",
        action="store_true",
        help="Generate safe local validation artifacts for each scanned target.",
    )
    batch.add_argument(
        "--runtime-execute",
        action="store_true",
        help="For each target, attempt Docker runtime execution and harmless HTTP probes after validation artifacts are generated.",
    )
    batch.add_argument(
        "--llm",
        action="store_true",
        help="Use the configured real LLM verifier for top-ranked findings in each target.",
    )
    batch.add_argument(
        "--llm-profile",
        choices=["xfyun", "siliconflow", "deepseek", "aihubmix", "default"],
        default=None,
        help="LLM profile to use when --llm is enabled. Defaults to xfyun.",
    )
    batch.add_argument(
        "--llm-rounds",
        type=int,
        default=1,
        help="Number of complete Critic/Judge refinement cycles after the Auditor pass for selected findings.",
    )
    batch.add_argument(
        "--llm-top-n",
        type=int,
        default=10,
        help="Only send the top N highest-risk findings per target to the real LLM.",
    )
    batch.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Only scan the first N targets from the manifest.",
    )
    batch.add_argument("--budget-soft", type=float, default=120.0, help="Campaign soft LLM budget in CNY.")
    batch.add_argument("--budget-hard", type=float, default=150.0, help="Campaign hard LLM budget in CNY.")
    batch.add_argument("--budget-ledger", default=None, help="Shared JSONL ledger for this batch campaign.")
    batch.add_argument("--budget-iterations", type=int, default=None, help="Override evidence-loop iterations per finding.")
    batch.add_argument("--budget-total", type=int, default=None, help="Override evidence-loop iterations per target.")
    batch.add_argument("--search", choices=["beam", "mcts", "none"], default=None, help="Override candidate verification search strategy.")

    campaign_worker = subparsers.add_parser(
        "campaign-worker",
        help="Run or resume one persistent Deep-5 campaign in a detached worker process.",
    )
    campaign_worker.add_argument("--campaign-dir", required=True, help="Persistent campaign state directory.")
    campaign_worker.add_argument("--project-root", required=True, help="AgentAudit project root.")

    llm_check = subparsers.add_parser("llm-check", help="Check configured LLM connectivity.")
    llm_check.add_argument(
        "--no-request",
        action="store_true",
        help="Only check local configuration, do not call the provider.",
    )
    llm_check.add_argument(
        "--profile",
        choices=["xfyun", "siliconflow", "deepseek", "aihubmix", "default"],
        default=None,
        help="LLM profile to check. Defaults to xfyun.",
    )

    serve = subparsers.add_parser("serve", help="Serve generated reports over a local web UI.")
    serve.add_argument(
        "--dir",
        default="reports",
        help="Report directory to serve.",
    )
    serve.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host to bind.",
    )
    serve.add_argument(
        "--port",
        type=int,
        default=8765,
        help="Port to bind.",
    )
    api = subparsers.add_parser("api", help="Start the legacy HTTP API (prefer api-fastapi).")
    api.add_argument("--host", default="127.0.0.1", help="Host to bind.")
    api.add_argument("--port", type=int, default=8765, help="Port to bind.")
    api.add_argument("--workdir", default="reports/api", help="Directory used for task state and reports.")
    api_fast = subparsers.add_parser("api-fastapi", help="Start the FastAPI backend API with Pydantic models, CORS, and WebSocket progress.")
    api_fast.add_argument("--host", default="127.0.0.1", help="Host to bind.")
    api_fast.add_argument("--port", type=int, default=8766, help="Port to bind.")
    api_fast.add_argument("--workdir", default="reports/api", help="Directory used for task state and reports.")

    knowledge = subparsers.add_parser("knowledge", help="Manage the security knowledge base.")
    knowledge_sub = knowledge.add_subparsers(dest="knowledge_action", required=True)
    kb_build = knowledge_sub.add_parser("build", help="Build the FAISS index from CWE/OWASP knowledge data.")
    kb_build.add_argument("--data", default=None, help="Path to knowledge data directory. Defaults to data/knowledge/.")
    kb_build.add_argument("--out", default=None, help="Output directory for the index. Defaults to data/knowledge/index/.")
    kb_build.add_argument("--model", default="BAAI/bge-small-en-v1.5", help="Embedding model name.")
    kb_query = knowledge_sub.add_parser("query", help="Query the knowledge base index.")
    kb_query.add_argument("text", help="Query text.")
    kb_query.add_argument("--top-k", type=int, default=5, help="Number of results to return.")
    kb_query.add_argument("--index", default=None, help="Path to index directory. Defaults to data/knowledge/index/.")

    db = subparsers.add_parser("db", help="Query the audit result database.")
    db_sub = db.add_subparsers(dest="db_action", required=True)
    db_list = db_sub.add_parser("list", help="List past audits.")
    db_list.add_argument("--limit", type=int, default=20, help="Max audits to show.")
    db_list.add_argument("--db", default=None, help="Path to audit.db. Auto-discovers under reports/.")
    db_show = db_sub.add_parser("show", help="Show audit details.")
    db_show.add_argument("audit_id", help="Audit ID to show.")
    db_show.add_argument("--db", default=None, help="Path to audit.db.")
    db_findings = db_sub.add_parser("findings", help="Query findings across audits.")
    db_findings.add_argument("--severity", default=None, help="Filter by severity (Critical/High/Medium/Low/Info).")
    db_findings.add_argument("--category", default=None, help="Filter by category.")
    db_findings.add_argument("--audit-id", default=None, help="Filter by audit ID.")
    db_findings.add_argument("--limit", type=int, default=50, help="Max findings to show.")
    db_findings.add_argument("--db", default=None, help="Path to audit.db.")
    db_export = db_sub.add_parser("export", help="Export audit as JSON.")
    db_export.add_argument("audit_id", help="Audit ID to export.")
    db_export.add_argument("--db", default=None, help="Path to audit.db.")

    return parser


def _build_budget(
    mode: str,
    budget_iterations: int | None,
    budget_total: int | None,
    search_mode: str | None,
) -> BudgetConfig:
    profile = resolve_mode(mode)
    return profile.to_budget_config(
        iterations_override=budget_iterations,
        total_override=budget_total,
        search_override=search_mode,
    )


def run_scan(
    target: str,
    output_dir: str,
    scanner_names: list[str] | None = None,
    review: bool = True,
    validate: bool = True,
    mode: str = "standard",
    use_llm: bool | None = None,
    llm_profile: str | None = None,
    llm_rounds: int = 1,
    llm_top_n: int = 20,
    runtime_execute: bool = False,
    budget_iterations: int | None = None,
    budget_total: int | None = None,
    search_mode: str | None = None,
    resume: bool = False,
    include_tests: bool = False,
    budget_soft: float = 120.0,
    budget_hard: float = 150.0,
    budget_ledger_path: str | None = None,
) -> int:
    resolved_target = resolve_repository_target(target)
    output_path = Path(output_dir)

    budget = _build_budget(mode, budget_iterations, budget_total, search_mode)

    from agentaudit.modes import resolve_mode
    mode_profile = resolve_mode(mode)
    reward_log_path = output_path / "rewards.jsonl" if mode_profile.log_rewards_jsonl else None

    confirm = None
    if mode_profile.interactive:
        def confirm(prompt: str, ctx: dict) -> bool:
            return input(f"[manual] {prompt} (ctx={ctx}) [y/N]: ").strip().lower() == "y"

    retriever = None
    if mode_profile.enable_rag:
        from agentaudit.knowledge.faiss_retriever import FaissRetriever, is_available as _faiss_available
        index_path = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "index"
        if _faiss_available() and (index_path / "meta.json").exists():
            try:
                retriever = FaissRetriever(index_path)
            except Exception:
                pass

    from agentaudit.budget import LLMBudgetLedger
    campaign_ledger_path = Path(budget_ledger_path) if budget_ledger_path else output_path.parent / "llm-campaign-usage.jsonl"
    llm_budget_ledger = LLMBudgetLedger(
        soft_limit_cny=budget_soft,
        hard_limit_cny=budget_hard,
        log_path=campaign_ledger_path,
    )

    audit = OrchestratorAgent(
        review_agent=create_review_agent(use_llm, llm_profile, llm_rounds, llm_top_n, budget_ledger=llm_budget_ledger),
        progress=console_progress(Path(target).name or "scan"),
        budget=budget,
        reward_log_path=reward_log_path,
        confirm=confirm,
        retriever=retriever,
        checkpoint_dir=output_path / "checkpoints",
        budget_soft=budget_soft,
        budget_hard=budget_hard,
        llm_budget_ledger=llm_budget_ledger,
    ).audit(
        resolved_target.path,
        scanner_names=scanner_names,
        mode=mode,
        review=review,
        validate=validate,
        output_dir=output_path,
        runtime_execute=runtime_execute,
        llm_available=bool(use_llm),
        resume=resume,
        include_tests=include_tests,
    )
    report_paths = write_audit_result(audit, output_path)

    print(f"Target: {target}")
    print(f"Target resolution: {resolved_target.message}")
    print(f"Audit mode: {audit.mode}")
    print(f"Scanned: {audit.profile.root}")
    print(f"Source files: {len(audit.profile.source_files)}")
    print(f"Entry points: {len(audit.profile.entry_points)}")
    print(f"Frameworks: {', '.join(audit.profile.frameworks) if audit.profile.frameworks else 'none'}")
    runtime = audit.profile.runtime or {}
    print(f"Runtime: {runtime.get('kind', 'unknown')} / {runtime.get('framework', 'unknown')}")
    print(f"Runtime command: {runtime.get('start_command') or 'not detected'}")
    print(f"Findings: {len(audit.findings)}")
    if audit.filtering_stats:
        stats = audit.filtering_stats
        print(f"Filtering: Raw={stats.get('raw', '?')}, Filtered={stats.get('after_filter', '?')}, "
              f"Deduped={stats.get('after_dedup', '?')}, Security={stats.get('security', '?')}, "
              f"Quality={stats.get('quality', '?')}")
    if audit.quality_findings:
        print(f"Quality findings: {len(audit.quality_findings)}")
    print(f"Reviews: {len(audit.reviews)}")
    print(f"Validations: {len(audit.validations)}")
    print(f"Runtime execution: {'enabled' if runtime_execute else 'disabled'}")
    print(f"Evidence graphs: {len(audit.evidence_graphs)}")
    print(f"Evidence ledger entries: {len(audit.evidence_ledger)}")
    print(f"Iterations: {len(audit.iterations)}")
    print(f"Search results: {len(audit.search_results)}")
    print(f"LLM campaign ledger: {campaign_ledger_path}")
    print(f"LLM campaign cost: CNY {audit.llm_budget.get('total_cost_cny', 0.0)} / CNY {budget_hard}")
    if audit.reviews:
        print(f"Verifier: {audit.reviews[0].reviewer}")
    for result in audit.scanner_results:
        print(
            f"Scanner {result.name}: {result.status} "
            f"({len(result.findings)} finding(s), {result.duration_seconds:.2f}s)"
        )
    print(f"JSON report: {report_paths.json_path}")
    print(f"Markdown report: {report_paths.markdown_path}")
    print(f"HTML report: {report_paths.html_path}")
    if report_paths.pdf_path:
        print(f"PDF report: {report_paths.pdf_path}")
    if report_paths.sarif_path:
        print(f"SARIF report: {report_paths.sarif_path}")
    return 0


def run_batch(
    manifest: str,
    output_dir: str,
    scanner_names: list[str] | None = None,
    review: bool = False,
    validate: bool = False,
    runtime_execute: bool = False,
    limit: int | None = None,
    use_llm: bool = False,
    llm_profile: str | None = None,
    llm_rounds: int = 1,
    llm_top_n: int = 10,
    budget_soft: float = 120.0,
    budget_hard: float = 150.0,
    budget_ledger_path: str | None = None,
    mode: str = "standard",
    budget_iterations: int | None = None,
    budget_total: int | None = None,
    search_mode: str | None = None,
) -> int:
    result = run_batch_job(
        manifest_path=Path(manifest),
        output_dir=Path(output_dir),
        scanner_names=scanner_names,
        review=review,
        validate=validate,
        runtime_execute=runtime_execute,
        limit=limit,
        use_llm=use_llm,
        llm_profile=llm_profile,
        llm_rounds=llm_rounds,
        llm_top_n=llm_top_n,
        budget_soft=budget_soft,
        budget_hard=budget_hard,
        budget_ledger_path=Path(budget_ledger_path) if budget_ledger_path else Path(output_dir) / "llm-campaign-usage.jsonl",
        mode=mode,
        budget_iterations=budget_iterations,
        budget_total=budget_total,
        search_mode=search_mode,
    )

    print(f"Batch manifest: {result.manifest_path}")
    print(f"Targets: {result.total_targets}")
    print(f"Scanned: {result.scanned_targets}")
    print(f"Skipped: {result.skipped_targets}")
    print(f"Failed: {result.failed_targets}")
    print(f"Findings: {result.total_findings}")
    print(f"LLM campaign cost: CNY {result.llm_budget.get('total_cost_cny', 0.0)} / CNY {budget_hard}")
    print(f"JSON report: {Path(result.output_dir) / 'batch-report.json'}")
    print(f"Markdown report: {Path(result.output_dir) / 'batch-report.md'}")
    print(f"HTML report: {Path(result.output_dir) / 'batch-report.html'}")
    return 0


def run_runtime_smoke(target: str, output_dir: str, wait_seconds: int = 600) -> int:
    from agentaudit.repository import analyze_repository
    from agentaudit.runtime import RuntimeProbeExecutor

    resolved_target = resolve_repository_target(target)
    output_path = Path(output_dir)
    profile = analyze_repository(resolved_target.path)
    runtime = profile.runtime or {}
    if runtime.get("kind") == "unknown":
        print("Runtime smoke: no executable runtime was detected")
        return 2

    executor = RuntimeProbeExecutor(
        timeout_seconds=max(240, wait_seconds),
        health_wait_seconds=max(1, wait_seconds),
    )
    executor.execute(profile, [], output_path)
    execution_path = output_path / "runtime" / "runtime-execution.json"
    if not execution_path.exists():
        print("Runtime smoke: execution artifact was not generated")
        return 1

    events = json.loads(execution_path.read_text(encoding="utf-8"))
    service_ready = any(
        event.get("step") == "wait-service-health" and bool(event.get("ready"))
        for event in events
    )
    cleanup_ok = any(
        event.get("step") in {"docker-rm", "docker-compose-down"} and event.get("returncode") == 0
        for event in events
    )
    print(f"Target: {resolved_target.path}")
    print(f"Runtime: {runtime.get('kind')} / {runtime.get('framework')}")
    print(f"Runtime command: {runtime.get('start_command')}")
    print(f"Runtime adapter: {runtime.get('runtime_adapter') or 'none'}")
    print(f"HTTP service ready: {service_ready}")
    print(f"Container cleanup: {cleanup_ok}")
    print(f"Execution events: {execution_path}")
    print(f"Container logs: {output_path / 'runtime' / 'docker-logs.txt'}")
    return 0 if service_ready and cleanup_ok else 1


def run_llm_check(no_request: bool = False, profile: str | None = None) -> int:
    config = load_llm_config(enabled=True, profile=profile)
    print(f"Profile: {config.profile}")
    print(f"Provider: {config.provider}")
    print(f"Base URL: {config.base_url or '(missing)'}")
    print(f"Model: {config.model or '(missing)'}")
    print(f"API key: {'configured' if config.api_key else '(missing)'}")
    if not config.is_ready:
        print("LLM status: configuration incomplete")
        return 2
    if no_request:
        print("LLM status: configuration looks complete")
        return 0

    try:
        response = OpenAICompatibleClient(config).chat_json(
            system_prompt="You are a connectivity checker. Return strict JSON only.",
            user_prompt='Return exactly this JSON object: {"status":"ok"}',
        )
    except LLMError as exc:
        print(f"LLM status: request failed ({exc})")
        return 1

    print(f"LLM status: request succeeded")
    print(f"Response model: {response.model}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "scan":
        review = (args.review or args.mode not in {"fast", "ci"}) and not args.no_review
        validate = (args.validate or args.mode in {"standard", "deep", "research", "manual"}) and not args.no_validate
        return run_scan(
            args.target,
            args.out,
            args.scanner,
            review,
            validate,
            args.mode,
            True if args.llm else False,
            args.llm_profile,
            args.llm_rounds,
            args.llm_top_n,
            args.runtime_execute,
            args.budget_iterations,
            args.budget_total,
            args.search,
            args.resume,
            args.include_tests,
            args.budget_soft if args.budget_soft is not None else 120.0,
            args.budget_hard if args.budget_hard is not None else 150.0,
            args.budget_ledger,
        )
    if args.command == "batch":
        return run_batch(
            args.manifest,
            args.out,
            args.scanner,
            args.review,
            args.validate,
            args.runtime_execute,
            args.limit,
            True if args.llm else False,
            args.llm_profile,
            args.llm_rounds,
            args.llm_top_n,
            args.budget_soft,
            args.budget_hard,
            args.budget_ledger,
            args.mode,
            args.budget_iterations,
            args.budget_total,
            args.search,
        )
    if args.command == "campaign-worker":
        from .campaign_worker import run_campaign_worker

        return run_campaign_worker(Path(args.campaign_dir), Path(args.project_root))
    if args.command == "runtime-smoke":
        return run_runtime_smoke(args.target, args.out, args.wait)
    if args.command == "llm-check":
        return run_llm_check(args.no_request, args.profile)
    if args.command == "serve":
        return serve_reports(Path(args.dir), args.host, args.port)
    if args.command == "api":
        from .api import serve_api

        return serve_api(Path(args.workdir), args.host, args.port)
    if args.command == "api-fastapi":
        try:
            from .api_fastapi import serve_fastapi_api
        except ImportError as exc:
            print(f"Error: FastAPI dependencies not installed. Install with: pip install agentaudit[server]\n  ({exc})", file=sys.stderr)
            return 1

        return serve_fastapi_api(Path(args.workdir), args.host, args.port)
    if args.command == "knowledge":
        return run_knowledge(args)
    if args.command == "db":
        return run_db(args)

    parser.error(f"Unknown command: {args.command}")
    return 2


def run_knowledge(args) -> int:
    from agentaudit.knowledge.parsers import load_all_knowledge
    from agentaudit.knowledge.chunker import chunk_documents

    default_data = Path(__file__).resolve().parents[2] / "data" / "knowledge"

    if args.knowledge_action == "build":
        data_dir = Path(args.data) if args.data else default_data
        out_dir = Path(args.out) if args.out else data_dir / "index"
        docs = load_all_knowledge(data_dir)
        print(f"Loaded {len(docs)} knowledge documents.")
        chunks = chunk_documents(docs)
        print(f"Created {len(chunks)} chunks.")

        from agentaudit.knowledge.faiss_retriever import FaissRetriever, is_available as _faiss_available
        if not _faiss_available():
            print("Error: faiss-cpu and fastembed must be installed. Run: pip install faiss-cpu fastembed")
            return 1

        FaissRetriever.build(chunks, out_dir, model_name=args.model)
        print(f"Index built at {out_dir}")
        return 0

    if args.knowledge_action == "query":
        index_dir = Path(args.index) if args.index else default_data / "index"
        from agentaudit.knowledge.faiss_retriever import FaissRetriever, is_available as _faiss_available
        if not _faiss_available():
            print("Error: faiss-cpu and fastembed must be installed.")
            return 1
        if not (index_dir / "meta.json").exists():
            print(f"Error: Index not found at {index_dir}. Run 'agentaudit knowledge build' first.")
            return 1

        retriever = FaissRetriever(index_dir)
        results = retriever.query(args.text, top_k=args.top_k)
        for i, result in enumerate(results, 1):
            print(f"\n[{i}] {result.chunk.doc_id} (score={result.score:.4f})")
            print(f"    {result.chunk.text[:200]}...")
        return 0

    return 1


def _resolve_db_path(args: Any) -> Path:
    if hasattr(args, "db") and args.db:
        return Path(args.db)
    candidates = [
        Path("reports") / "audit.db",
        Path("reports") / "api" / "audit.db",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    for candidate in candidates:
        if candidate.parent.exists():
            return candidate
    return candidates[0]


def run_db(args: Any) -> int:
    from agentaudit.storage import AuditStorage

    db_path = _resolve_db_path(args)
    if not db_path.exists() and getattr(args, "db_action", None) != "list":
        print(f"Error: Database not found at {db_path}. Run a scan first.")
        return 1

    storage = AuditStorage(db_path)

    if args.db_action == "list":
        audits = storage.list_audits(limit=args.limit)
        if not audits:
            print("No audits found.")
            return 0
        print(f"{'ID':<14} {'Target':<40} {'Mode':<10} {'Date':<22} {'Findings':>8} {'C':>3} {'H':>3} {'M':>3} {'L':>3}")
        print("-" * 110)
        for a in audits:
            print(
                f"{a['id']:<14} {a['target'][:40]:<40} {a['mode']:<10} "
                f"{a['created_at'][:19]:<22} {a['findings_count']:>8} "
                f"{a['critical']:>3} {a['high']:>3} {a['medium']:>3} {a['low']:>3}"
            )
        return 0

    if args.db_action == "show":
        data = storage.export_json(args.audit_id)
        if not data:
            print(f"Audit {args.audit_id} not found.")
            return 1
        repo = data.get("repository", {})
        summary = data.get("summary", {})
        print(f"Audit ID:  {args.audit_id}")
        print(f"Target:    {repo.get('root', 'unknown')}")
        print(f"Mode:      {data.get('mode', 'unknown')}")
        print(f"Date:      {data.get('generated_at', 'unknown')}")
        print(f"Files:     {repo.get('source_file_count', 0)}")
        print(f"Findings:  {summary.get('total', 0)}")
        print(f"  Critical={summary.get('critical',0)} High={summary.get('high',0)} "
              f"Medium={summary.get('medium',0)} Low={summary.get('low',0)} Info={summary.get('info',0)}")
        print(f"Confirmed: {summary.get('confirmed',0)} | Needs Verification: {summary.get('needs_verification',0)} | Rejected: {summary.get('rejected',0)}")
        return 0

    if args.db_action == "findings":
        findings = storage.query_findings(
            severity=args.severity,
            category=args.category,
            audit_id=getattr(args, "audit_id", None),
            limit=args.limit,
        )
        if not findings:
            print("No findings match the filter criteria.")
            return 0
        print(f"{'Severity':<10} {'Category':<25} {'File':<40} {'Line':>5} {'Title':<40}")
        print("-" * 125)
        for f in findings:
            print(f"{f.severity:<10} {f.category:<25} {f.file_path[:40]:<40} {f.line:>5} {f.title[:40]:<40}")
        print(f"\nTotal: {len(findings)} finding(s)")
        return 0

    if args.db_action == "export":
        data = storage.export_json(args.audit_id)
        if not data:
            print(f"Audit {args.audit_id} not found.")
            return 1
        import json as _json
        print(_json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    return 1
