<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/banner-light.svg">
  <img alt="Signals Radar" src="docs/banner-light.svg">
</picture>

![License](https://img.shields.io/badge/license-MIT-0080FF) ![Cost](https://img.shields.io/badge/cost-%240%20to%20run-0080FF) ![Live](https://img.shields.io/badge/live-marketing.convertleads.xyz-0080FF)

# Signals Radar

A free, keyless scraper that sweeps four corners of AI every other morning:
**GitHub Trending, Reddit, YouTube, and the MCP server registry**,
dedupes, reads the top items in full, and renders a single self-contained
`dashboard.html`. No server, no build step, no API keys, **$0 to run.**

**Live example:** [marketing.convertleads.xyz/tools/signals-radar-gitHub-reddit-youtube-x](https://marketing.convertleads.xyz/tools/signals-radar-gitHub-reddit-youtube-x/)

Built by [Nicola Da Dalto](https://www.convertleads.xyz), AI marketing automation
and growth systems.

## What it does

- **GitHub Trending**: repos gaining stars today, filtered to your keywords
- **Reddit**: top posts per subreddit, one request each, merged round-robin so small subs are not drowned out by big ones (public RSS)
- **YouTube**: latest uploads per channel + caption transcripts + view counts (via `yt-dlp`)
- **MCP registry**: newly listed MCP servers

Deterministic, not "AI-powered": it scrapes, dedupes, and reads; you (or an
LLM) do the thinking when you read the finished dashboard.

## Quick start

```bash
pip install requests beautifulsoup4 defusedxml pyyaml
pip install yt-dlp                      # optional, YouTube source

python3 research_signals.py --print-only   # dry run, writes nothing
python3 research_signals.py --force        # real sweep
python3 build_dashboard.py                 # builds dashboard.html from the latest sweep
```

Edit `signals-watchlist.yaml` first: subreddits, GitHub keywords, YouTube
channels (all optional; GitHub + Reddit + MCP need zero setup).

## Files

| File | What it is |
|---|---|
| `research_signals.py` | The scraper |
| `requirements.txt` | Pinned Python dependencies |
| `signals-watchlist.yaml` | What to watch, edit this first |
| `build_dashboard.py` | Generates `dashboard.html` from the latest sweep |
| `DASHBOARD-SPEC.md` | The design/behavior spec the dashboard is built from |
| `com.you.signals-radar.plist` | Optional macOS launchd auto-scheduler |
| `example-dashboard.html` | A real, working output, open it in a browser |

## Why it's $0

- GitHub Trending, Reddit, the MCP registry: public pages, no accounts
- YouTube: `yt-dlp`, free and open-source, no key
- Deep-reads use [r.jina.ai](https://r.jina.ai): free public reader, no key
- No logins anywhere. X / Twitter was dropped: no free API, no public RSS,
  and a cookie workaround puts your account at risk for zero data

No credentials are shipped or required by anything in this repo.

## License

MIT, do whatever you want with it.
