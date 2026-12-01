# Prosaic Castle

Prosaic Castle provides scoped, read-only memory backed by LanceDB. For the
Python API and CLI changes in 4.0.0, see
[Import namespace compatibility](#import-namespace-compatibility). The optional
Lab host adapter is `b3-prosaic-memory-castle`. See the Integration Lab's
[pipeline walkthrough](https://github.com/B3Cognition/prosaic-integration-lab/blob/main/docs/castle-pipeline-patterns.md)
for an end-to-end example using separate worker and host environments.

## Repository and unpublished pilot

CI retains pilot builds as workflow artifacts. The pilot remains unpublished.
The [release guide](https://github.com/B3Cognition/prosaic-castle/blob/main/docs/RELEASING.md)
covers PyPI releases of the worker and host adapter. Memory and SUE are
independently disabled in the consumer by default. SUE remains experimental and
cannot replace the protected canonical critic review. The latest cycle guard
is opt-in.

The pinned pilot bundle below predates the namespace migration. For current
builds, see [Install and run](#install-and-run). Keep the pinned worker in its
dedicated environment because its Python package and CLI overlap with the
original Cognitive Castle distribution.

Repository formatting corrections preserve the parsed code but change SUE's
exact-byte identity. The new manifest identifies that candidate explicitly.
Resume an older saved review with its original pinned engine wheel; do not
rewrite saved identity or silently adopt this candidate. Previous wheels and
failed review evidence remain preserved.

There are three independently installable distributions:

| Path | Distribution | Role |
| --- | --- | --- |
| repository root | `prosaic-castle==3.4.2` | Separate read worker |
| `adapters/prosaic` | `b3-prosaic-memory-castle==0.1.0` | Host adapter |
| `packages/sue` | `cognitive-castle-sue==0.1.0` | Pure experimental SUE engine |

These retained candidate version numbers are not an instruction to install
arbitrary same-version wheels. Use only the matching hashes in
[`pilot/candidate.json`](pilot/candidate.json). Historical bundles remain
immutable. A future published release needs a distinct version and its own
approval; publishing is outside the pilot.

Obtain the matching wheel/sdist bundle from the maintainer and verify it before
installing. `BUNDLE` must contain the `worker/`, `adapter/` and `sue/` directories
listed in the manifest. A newly built CI artifact has its own qualification.json
hashes; it is not silently equivalent to this pinned pilot bundle.

Run the smoke scripts below from the qualified artifact source revision
`e87fb9dc40ac9ff1d2c4628737b431edad3b46f9` so they match the pinned wheels.

```sh
export BUNDLE=/absolute/path/to/pilot-bundle
python3.12 scripts/verify_pilot_bundle.py "$BUNDLE"
python3.12 -m venv .venv-castle-worker
python3.12 -m venv .venv-castle-host
.venv-castle-worker/bin/python -m pip install \
  "lancedb==0.40.0" "pyarrow==26.0.0" "PyYAML==6.0.3"
.venv-castle-worker/bin/python -m pip install --no-deps \
  "$BUNDLE/worker/prosaic_castle-3.4.2-py3-none-any.whl"
.venv-castle-host/bin/python -m pip install "b3-prosaic-runtime==0.9.8"
.venv-castle-host/bin/python -m pip install --no-deps \
  "$BUNDLE/adapter/b3_prosaic_memory_castle-0.1.0-py3-none-any.whl"
.venv-castle-worker/bin/python -m pip check
.venv-castle-host/bin/python -m pip check
.venv-castle-worker/bin/python -I scripts/ci_installed_smoke.py --component provider
.venv-castle-host/bin/python -I adapters/prosaic/scripts/wheel_smoke.py --host-only
```

The smoke commands use synthetic data and Python isolated mode to test the
installed environment. Legacy ingestion
still needs separately provisioned optional dependencies; FTS reading alone
does not promise a model-free import path. Current support is the host snapshot
API; model-facing tools require a separately qualified Runtime capability.

To rebuild candidates, install `build`, `hatchling`, `setuptools>=77` and `wheel`
in a build environment, then run for each of `.`, `adapters/prosaic` and
`packages/sue` with a fresh output directory:

```sh
SOURCE_DATE_EPOCH=1700000000 python scripts/ci_build_artifacts.py \
  --project . --output /absolute/new/worker-build
```

The builder checks the complete wheel payload against a rebuild from its sdist
and writes `qualification.json`. Compare its hashes to the pinned pilot
manifest; do not regenerate the manifest to hide a mismatch. Dependency locks
and native CI evidence are platform-specific. Do not infer a native Linux
qualification from local macOS or a PostgreSQL container alone.

Continue with the [real-world memory pilot](docs/pilot/README.md). Its sixteen
task prompts and blank private diary are preparation, not measured results.
SUE is not needed for the memory pilot and should remain uninstalled/disabled.

## Preserved fork and compatibility

Prosaic Castle is an independent local fork of Cognitive Castle at commit
`53637196cc215e9bd5b85b9253b3430b2781b884`. This checkout and its local artifacts
are not a release or publication of the original project. No backports or pushes
to the original project are part of this fork.

The distribution is `prosaic-castle` and its import namespace is
`prosaic_castle`. It exposes `prosaic-castle`, `prosaic-castle-mcp`, and
`prosaic-castle-provider` as console commands.

## Install and run

Install the locally built wheel in a Python environment:

```sh
python -m venv .venv
.venv/bin/python -m pip install /absolute/path/to/prosaic_castle-4.0.0-py3-none-any.whl
.venv/bin/prosaic-castle --help
.venv/bin/prosaic-castle-provider --help
```

The base dependencies are LanceDB, PyArrow and YAML (plus `tomli` on Python
3.10). The default `memory-fts-v1` provider uses full-text retrieval and does
not require model downloads, sentence-transformers, spaCy, PyTorch or SOAR.
The worker requires an absolute palace path, a host-supplied config file,
namespace and allowed wings. It opens the palace read-only. It does not grant
itself permission to access any source or execute any workflow.

Dense retrieval remains available only by installing the `dense` extra and
explicitly choosing the legacy `memory-v1` profile. The `legacy` extra supplies
sentence-transformers and spaCy for retained historical tools. GPU acceleration
extras retain their upstream meaning. Optional extras do not authorize model
execution. Use `prosaic-castle` for local mining, search, and maintenance and
`prosaic-castle-provider` for the scoped worker. For MCP, see the
[client setup guide](docs/MCP_CLIENTS.md).

## Import namespace compatibility

Current `prosaic-castle` builds can share a Python environment with
`cognitive-castle`. Update fork integrations to import `prosaic_castle`, invoke
the new commands, and register extensions under `prosaic_castle.backends` or
`prosaic_castle.sources`. Reinstall the fork's Codex or Claude Code plugin under
the `prosaic-castle` name when updating a previously installed fork plugin. Its
MCP server uses the `prosaic-castle` registration and serves `castle_*` tools.

If an environment previously contained both distributions before the migration,
create a fresh environment so each installer writes its own files. If you are
replacing a same-version fork wheel in an environment that only contained
Prosaic Castle, use pip's `--force-reinstall` option with the new wheel.

The palace format and stored identities remain compatible. Both distributions
can use the same `~/.castle` defaults, so select an explicit `--palace` when you
want a separate store. The scoped provider takes explicit `--palace` and
`--config` paths. SUE remains the separate `cognitive-castle-sue` distribution
with the `castle_sue` import and its own engine identity.

## Provenance and verification

The upstream [README](README.md), license, historic evidence and legacy tests
remain in this repository. Upstream branding in retained files identifies their
origin; it does not identify a new upstream release. See [fork provenance](docs/PROSAIC_FORK_PROVENANCE.md)
for the fork boundary and local build instructions.
