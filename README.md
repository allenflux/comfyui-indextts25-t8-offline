<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="IndexTTS 2.5 T8 · 按角色分配音色和情绪并合成对白"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/144-parse-dialogue.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用 IndexTTS 2.5 制作多角色配音。先整理对白脚本，为角色分配音色和情绪，再合成语音并用语音识别结果校对台词。

## 使用示例

![整理多角色对白 → 分配音色与情绪 → 合成各角色语音 → 对照识别文本校对台词](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **0.23.5**　·　**23** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-indextts25-t8-offline@0.23.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **IndexTTS 2.5 ASR 自动校对 · T8star-Aix**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [IndexTTS 2.5 ASR 自动校对 · T8star-Aix](docs-cn/ports-01.md#node-1) | `T8_IndexTTS25_ASRProofread` | 7 / 0 | `STRING` · `BOOLEAN` · `FLOAT` … |
| [IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix](docs-cn/ports-01.md#node-2) | `T8_IndexTTS25_AudioCppGenerate` | 8 / 1 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 Merge Voice Emotions · T8star-Aix](docs-cn/ports-01.md#node-3) | `T8_IndexTTS25_MergeVoiceEmotions` | 1 / 0 | `T8_INDEXTTS25_ROLE_LIBRARY` · `STRING` |
| [IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix](docs-cn/ports-01.md#node-4) | `T8_IndexTTS25_DialogueEmotionSuggest` | 4 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` |
| [IndexTTS 2.5 人声后处理 · T8star-Aix](docs-cn/ports-01.md#node-5) | `T8_IndexTTS25_AudioPostProcess` | 4 / 0 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 分段与停顿预览 · T8star-Aix](docs-cn/ports-01.md#node-6) | `T8_IndexTTS25_TextPreview` | 3 / 1 | `STRING` |
| [IndexTTS 2.5 参考音频质量检测 · T8star-Aix](docs-cn/ports-01.md#node-7) | `T8_IndexTTS25_ReferenceQuality` | 4 / 0 | `AUDIO` · `STRING` · `IMAGE` |
| [IndexTTS 2.5 发音控制 · T8star-Aix](docs-cn/ports-01.md#node-8) | `T8_IndexTTS25_Pronunciation` | 4 / 0 | `STRING` |
| [IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix](docs-cn/ports-01.md#node-9) | `T8_IndexTTS25_TimelineEditor` | 2 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` · `IMAGE` |
| [IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix](docs-cn/ports-01.md#node-10) | `T8_IndexTTS25_DialogueGenerate` | 20 / 1 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 字幕自动回写 · T8star-Aix](docs-cn/ports-02.md#node-11) | `T8_IndexTTS25_SubtitleRewrite` | 5 / 0 | `STRING` |
| [IndexTTS 2.5 已保存音色 · T8star-Aix](docs-cn/ports-02.md#node-12) | `T8_IndexTTS25_SavedVoice` | 4 / 0 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 情感控制 · T8star-Aix](docs-cn/ports-02.md#node-13) | `T8_IndexTTS25_EmotionControl` | 1 / 0 | `T8_INDEXTTS25_EMOTION` · `STRING` |
| [IndexTTS 2.5 批量台词 / SRT · T8star-Aix](docs-cn/ports-02.md#node-14) | `T8_IndexTTS25_DialogueScript` | 4 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` |
| [IndexTTS 2.5 检查更新 · T8star-Aix](docs-cn/ports-02.md#node-15) | `T8_IndexTTS25_UpdateCheck` | 2 / 0 | `STRING` |
| [IndexTTS 2.5 模型、显存与参考缓存管理 · T8star-Aix](docs-cn/ports-02.md#node-16) | `T8_IndexTTS25_MemoryControl` | 2 / 0 | `STRING` |
| [IndexTTS 2.5 模型加载器 · T8star-Aix](docs-cn/ports-02.md#node-17) | `T8_IndexTTS25_ModelLoader` | 13 / 1 | `T8_INDEXTTS25_MODEL` · `STRING` |
| [IndexTTS 2.5 环境与可选加速 · T8star-Aix](docs-cn/ports-02.md#node-18) | `T8_IndexTTS25_Environment` | 1 / 0 | `STRING` |
| [IndexTTS 2.5 真实性能基准 · T8star-Aix](docs-cn/ports-02.md#node-19) | `T8_IndexTTS25_RuntimeBenchmark` | 8 / 2 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix](docs-cn/ports-02.md#node-20) | `T8_IndexTTS25_RoleLibrary` | 1 / 0 | `T8_INDEXTTS25_ROLE_LIBRARY` · `STRING` |
| [IndexTTS 2.5 角色音色 · T8star-Aix](docs-cn/ports-03.md#node-21) | `T8_IndexTTS25_VoiceProfile` | 3 / 1 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 语音生成 · T8star-Aix](docs-cn/ports-03.md#node-22) | `T8_IndexTTS25_Generate` | 15 / 4 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 采样设置 · T8star-Aix](docs-cn/ports-03.md#node-23) | `T8_IndexTTS25_SamplingConfig` | 19 / 0 | `T8_INDEXTTS25_SAMPLING` · `STRING` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-indextts25-t8-offline

Offline-ready, memory-guarded repackaging of [comfyui-indextts25-t8](https://github.com/T8mars/comfyui-indextts25-t8.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`0` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `13` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `12` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `1` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
