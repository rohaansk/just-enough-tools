# Releasing to PyPI

The package is `just-enough-tools`; it installs the `toolpick` command. Releases are published by
`.github/workflows/release.yml` with [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/),
so no API token is stored in the repo or in GitHub secrets.

## One-time setup (by hand, before the first release)

1. Sign in at <https://pypi.org> (enable 2FA if you haven't).
2. Go to **Your account → Publishing → Add a new pending publisher** (<https://pypi.org/manage/account/publishing/>) and fill in:
   - PyPI project name: `just-enough-tools`
   - Owner: `rohaansk`
   - Repository name: `just-enough-tools`
   - Workflow name: `release.yml`
   - Environment name: `pypi`
3. In GitHub, open **Settings → Environments → New environment**, name it `pypi`. Optionally add yourself as a
   required reviewer so every publish waits for your click.

## Each release

1. Bump `version` in `pyproject.toml` (e.g. `0.1.0` → `0.1.1`) and commit.
2. Run the checks: `python3 scripts/validate.py && python3 -m unittest discover tests && python3 scripts/build.py`.
3. Tag and push:
   ```bash
   git tag v0.1.1
   git push origin v0.1.1
   ```
4. Watch the **Release to PyPI** workflow. It fails fast if the tag doesn't match the version.
5. Check: `pipx install just-enough-tools && toolpick task "refactor auth and write tests"`.

The catalog data in the wheel is a snapshot taken at release time. Cut a release now and then so `pipx install`
users get fresh rules; `pipx run --spec git+https://github.com/rohaansk/just-enough-tools toolpick ...` always uses `main`.
