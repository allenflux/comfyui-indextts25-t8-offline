# IndexTTS 2.5 T8

[简体中文](README.md) · English

## About

Turn dialogue scripts into multi-speaker audio with IndexTTS 2.5. Assign voices and emotions per character, then transcribe the result to check the lines.

**Features**

- Manage voices by character with default speaker and language settings
- Fit lines to SRT cues with a tolerance in milliseconds
- Export a full mix, individual lines, and timestamped proofreading reports

<a name="catalog"></a>

[Browse all 23 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Voice and proofread a dialogue script</summary>

1. Organize dialogue by character.
2. Assign voices and emotions.
3. Synthesize each character's lines.
4. Check the transcript against the script.

Nodes · [IndexTTS 2.5 批量台词 / SRT · T8star-Aix](docs-en/ports-02.md#node-14) · [IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix](docs-en/ports-02.md#node-20) · [IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix](docs-en/ports-01.md#node-10) · [IndexTTS 2.5 ASR 自动校对 · T8star-Aix](docs-en/ports-01.md#node-1)

![Voice and proofread a dialogue script (Chinese diagram)](docs-cn/art/workflow.svg)

![IndexTTS 2.5 批量台词 / SRT · T8star-Aix wiring diagram](docs-cn/art/node-014.svg)

</details>

<details>
<summary>Parse bilingual narration</summary>

The `batch` parser reads two lines of narration with a speaker, text, language and duration factor on each line.

Example node · [IndexTTS 2.5 批量台词 / SRT · T8star-Aix](docs-en/ports-02.md#node-14)

![Parse bilingual narration](docs-cn/art/node-014.svg)

</details>

## ComfyUI workflow

[Parse bilingual narration · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/144-parse-dialogue.json)

The preview should contain `第二行`.

[Compare one line at three speaking rates · JSON](example_workflows/ui/02_speed_comparison.json) · [Voice multiple speakers from SRT subtitles · JSON](example_workflows/ui/13_srt_multi_role.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-indextts25-t8-offline@0.23.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
