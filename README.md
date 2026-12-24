<p align="center">
  <a href="https://khang99kl.github.io/ai-video/">
    <img src="docs/assets/banner.svg" alt="AI Video" width="840">
  </a>
</p>

<a href="https://khang99kl.github.io/ai-video/">⬆️ Open the AI Video website</a>

<h1 align="center">AI Video</h1>

<p align="center"><em>AI video toolkit in pure Python: turn a topic into a shot list, scene prompts and a storyboard CSV — no API key.</em></p>

---

## What it is

**一站式 AI 短视频生成工具** — 只需提供视频主题或关键词，即可自动生成视频脚本、匹配素材、生成字幕和背景音乐，并合成高清短视频。

AI video toolkit: give it a topic or keyword and it produces a script, matches footage, generates subtitles and background music, then assembles an HD short video.

## What's inside

- Script generation — topic / keyword → scene-by-scene script
- Footage matching — clips by scene keyword
- Subtitles — TTS voiceover + word-level subtitles
- Background music, transitions, 9:16 and 16:9 resolutions
- Web UI and API modes

## Quick start

```bash
git clone https://github.com/khang99kl/ai-video
cd ai-video
python -m ai_video plan --topic "ai agents" --seconds 60
```

## FAQ

**What is this?** — A topic-to-short-video generator: script, footage, subtitles, music, render.
**Do I need API keys?** — For online footage and TTS, yes — the planner runs locally without keys.
**What resolutions are supported?** — Vertical 9:16 and landscape 16:9 at up to 1080p.
