# Security

Just Enough Tools is a list of links, a dependency-free picker script and a static website. The things that can go wrong are:

- **A link points somewhere harmful** (a hijacked domain, a deleted repo re-registered by someone else, a malicious fork).
- **A listed project helps people break a provider's terms** (account pooling, reselling subscriptions, CAPTCHA solving). These are removed on sight.
- **The build or website gets tampered with.**

To report any of these, open an issue. If it's sensitive, use GitHub's private vulnerability reporting under the Security tab.

How the repo protects itself:

- `scripts/validate.py` rejects non-http(s) URLs, URLs with quotes, spaces or brackets, script-like markup and duplicates.
- The website escapes all text, only renders `http(s)` links (`rel="noopener noreferrer"`), and sets a strict Content-Security-Policy.
- GitHub Actions are pinned to commit SHAs (Dependabot bumps them). Pull requests run with read-only permissions, and the write-enabled build job never runs on forks.
- A weekly star refresh flags deleted or renamed repos. A monthly link check opens an issue listing broken links.
