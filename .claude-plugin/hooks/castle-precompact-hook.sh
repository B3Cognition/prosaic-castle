#!/bin/bash
# Prosaic Castle PreCompact Hook. The hook logic lives in prosaic_castle.hooks_cli.
run_castle_hook() {
  if command -v prosaic-castle >/dev/null 2>&1; then
    prosaic-castle hook run "$@"
    return $?
  fi
  if command -v python3 >/dev/null 2>&1 && python3 -c "import prosaic_castle" >/dev/null 2>&1; then
    python3 -m prosaic_castle hook run "$@"
    return $?
  fi
  if command -v python >/dev/null 2>&1 && python -c "import prosaic_castle" >/dev/null 2>&1; then
    python -m prosaic_castle hook run "$@"
    return $?
  fi
  echo "Prosaic Castle hook error: could not find a runnable prosaic-castle command or prosaic_castle module" >&2
  return 1
}

run_castle_hook --hook precompact --harness claude-code
