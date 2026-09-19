#!/usr/bin/env bash
set -euo pipefail

export ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic
export ANTHROPIC_AUTH_TOKEN=sk-288687f1f56b4f20a9c3287a74a404b0
export ANTHROPIC_MODEL='deepseek-v4-pro[1m]'
export ANTHROPIC_DEFAULT_OPUS_MODEL='deepseek-v4-pro[1m]'
export ANTHROPIC_DEFAULT_SONNET_MODEL='deepseek-v4-pro[1m]'
export ANTHROPIC_DEFAULT_HAIKU_MODEL=deepseek-v4-flash
export CLAUDE_CODE_SUBAGENT_MODEL=deepseek-v4-flash
export CLAUDE_CODE_EFFORT_LEVEL=max

ROOT="/mnt/e/Code/semester6/AgentAudit/1/AgentAudit"
OUT="$ROOT/datasets/repos/sandyaa"
CHECKOUTS="$ROOT/datasets/ground-truth/checkouts"

command -v sandyaa >/dev/null || { echo "sandyaa CLI not found"; exit 2; }
command -v claude >/dev/null || { echo "claude CLI not found"; exit 2; }

TARGETS=(
  "django-vulnerable:Django-4.0.3-vulnerable"
  "django-patched:Django-4.0.4-patched"
  "express-vulnerable:Express-4.19.1-vulnerable"
  "express-patched:Express-4.19.2-patched"
  "gogs-vulnerable:Gogs-0.13.3-vulnerable"
  "gogs-patched:Gogs-0.13.4-patched"
)

mkdir -p "$OUT"

for entry in "${TARGETS[@]}"; do
  IFS=':' read -r checkout name <<< "$entry"
  target="$CHECKOUTS/$checkout"
  target_out="$OUT/$name"
  config="$target_out/config.yaml"

  [[ -d "$target" ]] || { echo "Missing: $target"; continue; }
  mkdir -p "$target_out/findings"

  cat > "$config" <<EOF
target:
  path: $target
  language: auto
analysis:
  chunk_size: 15
  depth: maximum
detection:
  min_severity: medium
  exploitability_threshold: 0.7
output:
  findings_dir: $target_out/findings
  generate_pocs: true
  validate_pocs: false
EOF

  echo "=== Sandyaa: $name ==="
  set +e
  sandyaa --fresh -c "$config" "$target" 2>&1 | tee "$target_out/stdout.log"
  exit_code=${PIPESTATUS[0]}
  set -e

  printf '{"target":"%s","exit_code":%d,"provider":"DeepSeek official","model":"deepseek-v4-pro"}\n' \
    "$name" "$exit_code" > "$target_out/run-result.json"
  echo "=== $name done (exit=$exit_code) ==="
done

echo "Sandyaa baseline complete. Output: $OUT"
