<p align="center">
  <a href="https://casoukmilert.github.io/downloader/">
    <img src="docs/assets/banner.svg" alt="Downloader" width="840">
  </a>
</p>

<a href="https://casoukmilert.github.io/downloader/">⬆️ Open the Downloader website</a>

<h1 align="center">Downloader</h1>

<p align="center"><em>Downloader toolkit: plan downloads (URL → format → filename), generate yt-dlp style command lines and track a queue.</em></p>

---

## What it is

**Downloader** — a feature-rich command-line audio/video downloader with support for thousands of sites.

Like the well-known open-source downloaders, it fetches media from URLs, picks the formats you want, and saves the result locally with optional metadata, subtitles and thumbnails.

## What's inside

- Supports thousands of sites through site extractors
- Format selection — best, audio-only, resolution caps
- Subtitles, thumbnails, metadata tags
- Batch URL lists + archive file to skip items you already downloaded

## Quick start

```bash
git clone https://github.com/casoukmilert/downloader
cd downloader
python -m downloader --help
```

## FAQ

**Which sites are supported?** — Anything a standard extractor supports; extend it with your own extractors.
**Can I download audio only?** — Yes — use the audio-only format selector.
**Is it legal?** — Only download content you have the right to download.
