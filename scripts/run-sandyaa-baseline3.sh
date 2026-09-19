#!/usr/bin/env bash
set -euo pipefail

ROOT="${AGENTAUDIT_ROOT:-/mnt/e/Code/semester6/AgentAudit/1/AgentAudit}"
RUN_ID="${1:-$(date +%Y%m%d-%H%M%S)}"
OUT="$ROOT/experiments/results/baselines/sandyaa-official/$RUN_ID"

command -v node >/dev/null || {
  echo "Node.js is missing in Ubuntu WSL. Install Node 22 first." >&2
  exit 2
}
command -v claude >/dev/null || {
  echo "Claude Code is missing. Install @anthropic-ai/claude-code first." >&2
  exit 2
}
command -v sandyaa >/dev/null || {
  echo "Sandyaa CLI is missing. Run npm link in the official Sandyaa repository." >&2
  exit 2
}
: "${ANTHROPIC_AUTH_TOKEN:?Set ANTHROPIC_AUTH_TOKEN to the DeepSeek API key.}"
: "${ANTHROPIC_BASE_URL:?Set ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic.}"

if [[ "$ANTHROPIC_BASE_URL" != "https://api.deepseek.com/anthropic" ]]; then
  echo "Refusing non-official provider: ANTHROPIC_BASE_URL=$ANTHROPIC_BASE_URL" >&2
  exit 2
fi

names=(
  express-patched
  express-vulnerable
  django-patched
  django-vulnerable
  gogs-patched
  gogs-vulnerable
)

mkdir -p "$OUT"
printf 'run_id=%s\nprovider=DeepSeek official\nbase_url=%s\nmodel=%s\n' \
  "$RUN_ID" "$ANTHROPIC_BASE_URL" "${ANTHROPIC_MODEL:-deepseek-v4-pro[1m]}" \
  > "$OUT/run-config.txt"

for name in "${names[@]}"; do
  target="$ROOT/datasets/ground-truth/checkouts/$name"
  target_out="$OUT/$name"
  config="$target_out/config.yaml"
  mkdir -p "$target_out/findings"
  [[ -d "$target" ]] || {
    echo "Missing target: $target" >&2
    exit 3
  }

  cat > "$config" <<EOF
target:
  path: $target
  language: auto
provider:
  primary: claude
  fallback: none
  autoSwitch: false
  models:
    claude: opus
analysis:
  chunk_size: 15
  depth: maximum
  incremental: false
detection:
  min_severity: medium
  exploitability_threshold: 0.7
  validate_findings: true
recursive:
  enabled: true
  max_depth: 5
  refinement_iterations: 3
  strategies:
    - call-chain-tracing
    - data-flow-expansion
    - self-verification
    - vulnerability-chaining
    - poc-refinement
    - contradiction-detection
poc:
  generate: true
  validate: false
  max_poc_runtime: 60
output:
  findings_dir: $target_out/findings
  checkpoint_file: $target_out/checkpoint.json
  verbose: true
EOF

  echo "=== Sandyaa official: $name ==="
  started_at="$(date -Iseconds)"
  start_epoch="$(date +%s)"

  set +e
  sandyaa --fresh --model opus -c "$config" "$target" \
    2>&1 | tee "$target_out/stdout.log"
  exit_code=${PIPESTATUS[0]}
  set -e

  ended_at="$(date -Iseconds)"
  end_epoch="$(date +%s)"
  duration_seconds=$((end_epoch - start_epoch))

  printf \
    '{"target":"%s","exit_code":%d,"provider":"DeepSeek official","model":"deepseek-v4-pro[1m]","claude_tier":"opus","started_at":"%s","ended_at":"%s","duration_seconds":%d}\n' \
    "$name" \
    "$exit_code" \
    "$started_at" \
    "$ended_at" \
    "$duration_seconds" \
    > "$target_out/run-result.json"
done

echo "Sandyaa baseline output: $OUT"
