#!/usr/bin/env bash
# Only this website's project-scoped key; never change the shared Lam identity.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"
config="$HOME/.lam/ssh_config_synthesis_frame"
if [[ ! -f "$config" ]]; then
  echo "Missing website-only SSH config. See records/MIGRATION.md; do not replace the shared Lam key." >&2
  exit 1
fi
export GIT_SSH_COMMAND="ssh -F \"$config\""
exec lam deploy
