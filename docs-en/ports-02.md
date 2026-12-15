# IndexTTS 2.5 T8 · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [IndexTTS 2.5 字幕自动回写 · T8star-Aix](#node-11) | `T8_IndexTTS25_SubtitleRewrite` | 5 / 0 | `STRING` |
| [IndexTTS 2.5 已保存音色 · T8star-Aix](#node-12) | `T8_IndexTTS25_SavedVoice` | 4 / 0 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 情感控制 · T8star-Aix](#node-13) | `T8_IndexTTS25_EmotionControl` | 1 / 0 | `T8_INDEXTTS25_EMOTION` · `STRING` |
| [IndexTTS 2.5 批量台词 / SRT · T8star-Aix](#node-14) | `T8_IndexTTS25_DialogueScript` | 4 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` |
| [IndexTTS 2.5 检查更新 · T8star-Aix](#node-15) | `T8_IndexTTS25_UpdateCheck` | 2 / 0 | `STRING` |
| [IndexTTS 2.5 模型、显存与参考缓存管理 · T8star-Aix](#node-16) | `T8_IndexTTS25_MemoryControl` | 2 / 0 | `STRING` |
| [IndexTTS 2.5 模型加载器 · T8star-Aix](#node-17) | `T8_IndexTTS25_ModelLoader` | 13 / 1 | `T8_INDEXTTS25_MODEL` · `STRING` |
| [IndexTTS 2.5 环境与可选加速 · T8star-Aix](#node-18) | `T8_IndexTTS25_Environment` | 1 / 0 | `STRING` |
| [IndexTTS 2.5 真实性能基准 · T8star-Aix](#node-19) | `T8_IndexTTS25_RuntimeBenchmark` | 8 / 2 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix](#node-20) | `T8_IndexTTS25_RoleLibrary` | 1 / 0 | `T8_INDEXTTS25_ROLE_LIBRARY` · `STRING` |

<a name="node-11"></a>

### IndexTTS 2.5 字幕自动回写 · T8star-Aix

Workflow ID `T8_IndexTTS25_SubtitleRewrite` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 字幕自动回写 · T8star-Aix · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Required | `generation_report` | `STRING` | Text |
| Required | `timing_mode` | `COMBO` | Dropdown |
| Required | `text_mode` | `COMBO` | Dropdown |
| Required | `include_role` | `BOOLEAN` | Boolean |
| Output 1 | `回写 SRT` | `STRING` | Text |
| Output 2 | `回写报告 JSON` | `STRING` | Text |

<a name="node-12"></a>

### IndexTTS 2.5 已保存音色 · T8star-Aix

Workflow ID `T8_IndexTTS25_SavedVoice` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 已保存音色 · T8star-Aix · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `saved_voice` | `COMBO` | Dropdown |
| Required | `role_name_override` | `STRING` | Text |
| Required | `language_override` | `COMBO` | Dropdown |
| Required | `refresh_token` | `INT` | Integer |
| Output 1 | `角色音色` | `T8_INDEXTTS25_VOICE` | — |
| Output 2 | `音色信息` | `STRING` | Text |
| Output 3 | `音色报告 JSON` | `STRING` | Text |

<a name="node-13"></a>

### IndexTTS 2.5 情感控制 · T8star-Aix

Workflow ID `T8_IndexTTS25_EmotionControl` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 情感控制 · T8star-Aix · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| Output 1 | `情感控制` | `T8_INDEXTTS25_EMOTION` | — |
| Output 2 | `情感信息` | `STRING` | Text |

<a name="node-14"></a>

### IndexTTS 2.5 批量台词 / SRT · T8star-Aix

Workflow ID `T8_IndexTTS25_DialogueScript` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 批量台词 / SRT · T8star-Aix · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `script_type` | `COMBO` | Dropdown |
| Required | `script` | `STRING` | Text |
| Required | `default_role` | `STRING` | Text |
| Required | `default_language` | `COMBO` | Dropdown |
| Output 1 | `台词脚本` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Output 2 | `机器解析预览 JSON（无需手写）` | `STRING` | Text |
| Output 3 | `一行一句可编辑批量脚本` | `STRING` | Text |

<a name="node-15"></a>

### IndexTTS 2.5 检查更新 · T8star-Aix

Workflow ID `T8_IndexTTS25_UpdateCheck` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 检查更新 · T8star-Aix · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `refresh_token` | `INT` | 0 to 1000000 |
| Required | `timeout_seconds` | `FLOAT` | 3.0 to 60.0 |
| Output 1 | `更新检查 JSON` | `STRING` | Text |
| Output 2 | `检查摘要` | `STRING` | Text |

<a name="node-16"></a>

### IndexTTS 2.5 模型、显存与参考缓存管理 · T8star-Aix

Workflow ID `T8_IndexTTS25_MemoryControl` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 模型、显存与参考缓存管理 · T8star-Aix · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `action` | `COMBO` | Dropdown |
| Required | `idle_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Output 1 | `显存与模型缓存报告 JSON` | `STRING` | Text |

<a name="node-17"></a>

### IndexTTS 2.5 模型加载器 · T8star-Aix

Workflow ID `T8_IndexTTS25_ModelLoader` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 模型加载器 · T8star-Aix · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `acceleration_mode` | `COMBO` | Dropdown |
| Required | `use_cuda_kernel` | `BOOLEAN` | Boolean |
| Required | `release_after_run` | `BOOLEAN` | Boolean |
| Required | `recycle_after_runs` | `INT` | 0 to 1000 |
| Required | `verify_hashes` | `BOOLEAN` | Boolean |
| Required | `reference_device` | `COMBO` | Dropdown |
| Required | `reuse_spk_cond_for_emo` | `BOOLEAN` | Boolean |
| Required | `persistent_reference_cache` | `BOOLEAN` | Boolean |
| Required | `download_missing` | `BOOLEAN` | Boolean |
| Required | `accept_model_license` | `BOOLEAN` | Boolean |
| Optional | `custom_model_path` | `STRING` | Text |
| Output 1 | `IndexTTS 2.5 模型` | `T8_INDEXTTS25_MODEL` | — |
| Output 2 | `模型信息` | `STRING` | Text |

<a name="node-18"></a>

### IndexTTS 2.5 环境与可选加速 · T8star-Aix

Workflow ID `T8_IndexTTS25_Environment` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 环境与可选加速 · T8star-Aix · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `device` | `COMBO` | Dropdown |
| Output 1 | `环境报告 JSON` | `STRING` | Text |

<a name="node-19"></a>

### IndexTTS 2.5 真实性能基准 · T8star-Aix

Workflow ID `T8_IndexTTS25_RuntimeBenchmark` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 真实性能基准 · T8star-Aix · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `T8_INDEXTTS25_MODEL` | — |
| Required | `speaker_audio` | `AUDIO` | Audio |
| Required | `text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `duration_factor` | `FLOAT` | 0.5 to 2.0 |
| Required | `repeat_count` | `INT` | 1 to 5 |
| Required | `warmup` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Optional | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| Optional | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| Output 1 | `最后一次测试音频` | `AUDIO` | Audio |
| Output 2 | `真实基准 JSON` | `STRING` | Text |
| Output 3 | `基准摘要` | `STRING` | Text |

<a name="node-20"></a>

### IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix

Workflow ID `T8_IndexTTS25_RoleLibrary` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `voices` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `角色音色库` | `T8_INDEXTTS25_ROLE_LIBRARY` | — |
| Output 2 | `角色列表` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
