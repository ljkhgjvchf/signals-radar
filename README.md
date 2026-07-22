<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/banner-light.svg">
  <img alt="Signals Radar" src="docs/banner-light.svg">
</picture>

![License](https://img.shields.io/badge/license-MIT-0080FF) ![Cost](https://img.shields.io/badge/cost-%240%20to%20run-0080FF) ![Live](https://img.shields.io/badge/live-convertleads.pro-0080FF)

# Signals Radar

A free, keyless scraper that sweeps five corners of AI every other morning:
**GitHub Trending, Reddit, YouTube, the MCP server registry, and (optionally) X**,
dedupes, reads the top items in full, and renders a single self-contained
`dashboard.html`. No server, no build step, no API keys, **$0 to run.**

**Live example:** [convertleads.pro/tools/signals-radar-gitHub-reddit-youtube-x](https://convertleads.pro/tools/signals-radar-gitHub-reddit-youtube-x/)

Built by [Nicola Da Dalto](https://convertleads.pro), AI marketing automation
and growth systems.

## What it does

- **GitHub Trending**: repos gaining stars today, filtered to your keywords
- **Reddit**: top posts of the day across your subreddits (public RSS)
- **YouTube**: latest uploads per channel + caption transcripts (via `yt-dlp`)
- **MCP registry**: newly listed MCP servers
- **X / Twitter**: optional, needs your own login (off by default)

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
channels, X accounts (all optional; GitHub + Reddit + MCP need zero setup).

## Files

| File | What it is |
|---|---|
| `research_signals.py` | The scraper |
| `signals-watchlist.yaml` | What to watch, edit this first |
| `build_dashboard.py` | Generates `dashboard.html` from the latest sweep |
| `DASHBOARD-SPEC.md` | The design/behavior spec the dashboard is built from |
| `com.you.signals-radar.plist` | Optional macOS launchd auto-scheduler |
| `example-dashboard.html` | A real, working output, open it in a browser |

## Why it's $0

- GitHub Trending, Reddit, the MCP registry: public pages, no accounts
- YouTube: `yt-dlp`, free and open-source, no key
- Deep-reads use [r.jina.ai](https://r.jina.ai): free public reader, no key
- X is the only source needing your own login, and it's off by default

No credentials are shipped or required by anything in this repo.

## License

MIT, do whatever you want with it.
