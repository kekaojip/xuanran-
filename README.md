# 好感修仙 · 渲染仓库

- `ep05/src/` 第 5 集《第二刀》画面和音效源码。`sets3.py` 是新场景，`film.py` 是镜头表，`sfx.py` 是音效。时间全部来自 `beats.json`，配音回来只改它和 `story.json`。
- **渲整片**：改一下 `ep05/整片.txt` 推到 main，三台机器同时渲，再接片、混音效。也可以在 Actions 里手动点 film。
- **渲单张或小段**：把命令写进 `ep05/job.sh` 推到 main。
- 结果在 `out` 分支，每次覆盖上一次：`film.mp4` 带字幕，`film_clean.mp4` 没有字幕，`voice.srt` 字幕文件。
