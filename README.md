# Example Secrets Repo (Fake data for testing)

This repository contains **fake** secrets designed to trigger secret scanners like **TruffleHog**.
Nothing here is valid or usable in the real world.

## What’s inside
- AWS-style keys
- GitHub token string
- Google API key-looking string
- Stripe test key
- Slack webhook URLs
- Hardcoded passwords
- Private key blocks
- `.env` variables

## Safety
- All values are fabricated for testing.
- If you use this on GitHub, consider using a **private repo** to avoid noisy alerts.

## Example scan
```bash
# scan the working directory (filesystem mode)
trufflehog filesystem --no-update .

# or scan the git history
trufflehog git --no-update .
```