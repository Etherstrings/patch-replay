# Patch Replay

Two merged contributions, one edge case. Play a short film and test how zero, missing data and fallback latency differ.

**[Open the demo](https://etherstrings.github.io/patch-replay/#lang=en)** · [中文演示](https://etherstrings.github.io/patch-replay/) · [All projects](https://etherstrings.github.io/engineering-replays/#lang=en)

两次合入的开源贡献，一组边界条件。播放英文短片或改动输入，观察零值、缺失值与备用耗时。

![Where did the zero go?](preview.png)

## Run locally

Open **index.html** in a modern browser, or use Node.js 24 with no package installation.

```sh
node run.mjs examples/1.json
node --test
```

## Watch, reproduce, inspect

[Download the 25-second silent walkthrough](zero.mp4). It uses on-screen English captions. The player is also embedded in the web demo.

1. [StaysUp/agentbus-cockpit #121](https://github.com/StaysUp/agentbus-cockpit/pull/121) fixed a missing zero output count. The example contrasts truthiness with an explicit numeric check.
2. [Obyflow/obyflow #253](https://github.com/Obyflow/obyflow/pull/253) added tests for latency handling and grouping. The fallback example here illustrates a test condition. It does not claim the upstream code had the illustrated bug.

The illustrative code and drawings are original. No third-party footage, audio or project source is bundled. To regenerate the film, run python3 render.py with Pillow, FFmpeg and the fonts listed in the script.

这是独立示意演示。第一个 PR 是显示逻辑修复，第二个 PR 是补测试。公开页面可打开两个原始 PR 核对。

## Inputs and limits

Use nonnegative integer counts and nonnegative durations in ms. Null represents missing data. The comparison uses a small independent model.

仅复现零值和缺失值的判断。计数为非负整数，耗时为非负毫秒，null 表示缺失。对照代码为独立教学实现。

The browser processes imported data on your device. Check identifiers and free text before sharing exports. Each sample uses invented data unless a source is explicitly linked. The CLI reads one JSON file (up to 8 MB). Invalid input exits 2. With `--strict` a report with `review: true` exits 1.

## Development

Edit the core in [analyze.mjs](analyze.mjs) and the presentation in [view.js](view.js). Run `node rebuild.mjs` and `node --test` before publishing. The rebuild packs the core, interface, and fixtures into the local page. Keep personal data out of the example files.
