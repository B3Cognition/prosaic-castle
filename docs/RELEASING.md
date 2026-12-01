# Releasing Prosaic Castle

| PyPI project | Version | Source directory | GitHub environment |
| --- | --- | --- | --- |
| `prosaic-castle` | `4.0.0` | Repository root | `pypi-worker` |
| `b3-prosaic-memory-castle` | `0.1.1` | `adapters/prosaic` | `pypi-adapter` |

Both distributions are built from the same commit, tagged with the worker
version. SUE has its own distribution and release process. The Integration Lab
uses the adapter in the host environment and runs the worker separately.

## First-time PyPI setup

1. In GitHub's repository settings, create the two environments listed above
   and restrict deployment to `main`.
2. In [PyPI account publishing settings](https://pypi.org/manage/account/publishing/),
   add a [pending Trusted Publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
   for each project in the table. Use owner `B3Cognition`, repository
   `prosaic-castle`, workflow filename `publish.yml`, and the project's matching
   environment. The two environments give the new projects distinct identities
   during first publication. The workflow uses short-lived credentials.

## Build and publish

1. After release approval and merge, check that **Version Guard** passed on
   the release PR and **Installed artifacts** passed on the exact `main` commit
   for both native Linux architectures. Tag that commit `v4.0.0` and push the
   tag. Keep the tag on that commit when retrying a release.
2. In GitHub Actions, run **Publish Prosaic Castle to PyPI** from `main` with
   tag `v4.0.0` and leave **publish** unchecked. Each build job verifies the tag
   and package name, builds one wheel and sdist, checks wheel payload equality
   against a rebuild from the sdist, and runs strict Twine metadata checks.
   The workflow keeps the packages and SHA-256 qualification reports as
   separate downloadable artifacts.
3. Review the rehearsal. After confirming publication, dispatch the same workflow
   with the same tag and **publish** checked. This run rebuilds both distributions
   from the tagged commit. Each publish job downloads its distribution's
   artifacts from that run. Compare the published wheel and sdist hashes with
   the qualification reports from the publishing run.

If you configure environment reviewers, they can check the qualification
reports from the publishing run before approving the uploads. If one package
fails before uploading any files, rerun only failed jobs in that run so the
other package is left alone. If any file was uploaded before a failure, compare
the files on PyPI with the qualification report before retrying.

For version updates, keep the worker's `pyproject.toml`, Python version,
README badge, and plugin manifests in sync. Keep the adapter's
`pyproject.toml` aligned with `prosaic_memory_castle.__version__`. Preserve
the historical pilot bundle and its checksums.

The [historical Cognitive Castle release guide](https://github.com/B3Cognition/prosaic-castle/blob/35ae2128799dfb34a1ab214f71a650ddaa01c5d8/docs/RELEASING.md)
remains available at its original revision.
