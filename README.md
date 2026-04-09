# instaloader-v2

A maintained fork of [instaloader](https://github.com/instaloader/instaloader) with critical fixes for Instagram's anti-scraping measures.

## What's Fixed

The original instaloader is broken due to Instagram's recent changes:

- **TLS Fingerprinting (JA3)**: Instagram's WAF detects Python's `requests` library and returns 403/429
- **Revoked `doc_id`s**: The GraphQL `doc_id` for `get_posts()` was revoked, breaking post downloads
- **Broken Highlights**: GraphQL queries for highlights return 400 errors
- **Retry Storms**: iPhone API 403s cause hundreds of retries per profile

## Key Changes

### curl_cffi TLS Fingerprint Evasion (Auto-Enabled)
`curl_cffi` is a required dependency and auto-impersonates Chrome 131 by default. No extra flags needed — just install and run. You can override the browser fingerprint with `--impersonate`:

```bash
pip install -e .
instaloader profile_name  # auto-impersonates chrome_131
instaloader --impersonate safari_15_5 profile_name  # or pick a specific browser
```

### Centralized Endpoint Registry
All GraphQL `doc_id`s and `query_hash`es are in `instaloader/endpoints.py`. Override any endpoint at runtime without code changes:

```bash
export INSTALOADER_DOCID_USER_POSTS=99999999999999999
instaloader profile_name
```

### iPhone API for Highlights
Highlights now use the iPhone API as the primary path (more reliable), with GraphQL as fallback.

### Circuit Breaker
Per-endpoint circuit breaker prevents retry storms. After 5 consecutive failures, the endpoint is paused for 5 minutes.

## Installation

**Important:** Uninstall the original `instaloader` first to avoid conflicts (both packages use the same Python module name):

```bash
pip uninstall instaloader
pip install -e .
```

`curl_cffi` is installed automatically and TLS impersonation is enabled by default.

## Usage

```bash
# Basic usage
instaloader profile_name

# With TLS evasion (recommended for avoiding blocks)
instaloader --impersonate safari_15_5 profile_name

# With login
instaloader --impersonate safari_15_5 --login YOUR_USERNAME profile_name

# Download stories
instaloader --impersonate safari_15_5 --login YOUR_USERNAME --stories profile_name
```

## Programmatic Usage

```python
import instaloader

L = instaloader.Instaloader(impersonate="safari_15_5")
L.login("username", "password")

profile = instaloader.Profile.from_username(L.context, "target_profile")
for post in profile.get_posts():
    L.download_post(post, target=profile.username)
```

## Endpoint Override

When Instagram revokes an endpoint, you can fix it immediately via environment variables:

| Environment Variable | Endpoint |
|---|---|
| `INSTALOADER_DOCID_USER_POSTS` | Profile posts |
| `INSTALOADER_DOCID_SEARCH_USER` | Username search |
| `INSTALOADER_DOCID_USER_INFO` | Profile info |
| `INSTALOADER_DOCID_POST_BY_SHORTCODE` | Post by shortcode |
| `INSTALOADER_DOCID_USER_REELS` | User reels |
| `INSTALOADER_QUERYHASH_CURRENT_USER` | Current user (login test) |
| `INSTALOADER_QUERYHASH_STORIES_TRAY` | Stories tray |
| `INSTALOADER_QUERYHASH_FOLLOWERS` | Followers list |

## Credits

Based on [instaloader](https://github.com/instaloader/instaloader) by Alexander Graf and Andre Koch-Kramer. Incorporates fixes from community PRs #2663, #2672, and #2675.

## License

MIT
