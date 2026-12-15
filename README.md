# IndexTTS 2.5 T8

简体中文 · [English](README.en.md)

## 简介

用 IndexTTS 2.5 制作多角色配音。

**主要功能**

- 按角色管理音色，支持脚本默认角色和语言
- 按 SRT 时间段调整台词时长，可设置毫秒级容差
- 同时导出整轨、逐句音频和带时间戳的校对报告

<a name="catalog"></a>

[查看全部 23 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>为多角色对白配音并校对</summary>

先按角色拆分对白，为每个角色指定音色，再逐句调整情绪。合成后将录音转成文字，与原稿对照，找出漏读或读错的台词。

相关节点　[IndexTTS 2.5 批量台词 / SRT · T8star-Aix](docs-cn/ports-02.md#node-14) · [IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix](docs-cn/ports-02.md#node-20) · [IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix](docs-cn/ports-01.md#node-10) · [IndexTTS 2.5 ASR 自动校对 · T8star-Aix](docs-cn/ports-01.md#node-1)

![为多角色对白配音并校对](docs-cn/art/workflow.svg)

![IndexTTS 2.5 批量台词 / SRT · T8star-Aix 接线图](docs-cn/art/node-014.svg)

</details>

<details>
<summary>解析双语旁白</summary>

按 `batch` 格式解析两行旁白，每行分别标注角色、台词、语言和时长系数。

示例节点　[IndexTTS 2.5 批量台词 / SRT · T8star-Aix](docs-cn/ports-02.md#node-14)

![解析双语旁白](docs-cn/art/node-014.svg)

</details>

## ComfyUI 工作流

[解析双语旁白 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/144-parse-dialogue.json)

预览文本应包含 `第二行`。

[对比同一句话的三种语速 · JSON](example_workflows/ui/02_speed_comparison.json) · [用 SRT 字幕合成多角色对白 · JSON](example_workflows/ui/13_srt_multi_role.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-indextts25-t8-offline@0.23.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
