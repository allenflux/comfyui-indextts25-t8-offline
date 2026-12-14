# comfyui-indextts25-t8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `T8_IndexTTS25_SubtitleRewrite`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 字幕自动回写 · T8star-Aix"]
    A["dialogue_script · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>generation_report · STRING<br/>timing_mode · COMBO<br/>text_mode · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["回写 SRT · STRING<br/>回写报告 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 必填 | `generation_report` | `STRING` | 文本 |
| 必填 | `timing_mode` | `COMBO` | 下拉选项 |
| 必填 | `text_mode` | `COMBO` | 下拉选项 |
| 必填 | `include_role` | `BOOLEAN` | 布尔值 |
| 输出 1 | `回写 SRT` | `STRING` | 文本 |
| 输出 2 | `回写报告 JSON` | `STRING` | 文本 |

<a name="node-12"></a>

### IndexTTS 2.5 已保存音色 · T8star-Aix

工作流标识 `T8_IndexTTS25_SavedVoice`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 已保存音色 · T8star-Aix"]
    A["saved_voice · COMBO<br/>role_name_override · STRING<br/>language_override · COMBO<br/>refresh_token · INT"] -->|必填| N
    N -->|输出| Z["角色音色 · T8_INDEXTTS25_VOICE<br/>音色信息 · STRING<br/>音色报告 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `saved_voice` | `COMBO` | 下拉选项 |
| 必填 | `role_name_override` | `STRING` | 文本 |
| 必填 | `language_override` | `COMBO` | 下拉选项 |
| 必填 | `refresh_token` | `INT` | 整数 |
| 输出 1 | `角色音色` | `T8_INDEXTTS25_VOICE` | — |
| 输出 2 | `音色信息` | `STRING` | 文本 |
| 输出 3 | `音色报告 JSON` | `STRING` | 文本 |

<a name="node-13"></a>

### IndexTTS 2.5 情感控制 · T8star-Aix

工作流标识 `T8_IndexTTS25_EmotionControl`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 情感控制 · T8star-Aix"]
    A["mode · COMFY_DYNAMICCOMBO_V3"] -->|必填| N
    N -->|输出| Z["情感控制 · T8_INDEXTTS25_EMOTION<br/>情感信息 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| 输出 1 | `情感控制` | `T8_INDEXTTS25_EMOTION` | — |
| 输出 2 | `情感信息` | `STRING` | 文本 |

<a name="node-14"></a>

### IndexTTS 2.5 批量台词 / SRT · T8star-Aix

工作流标识 `T8_IndexTTS25_DialogueScript`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 批量台词 / SRT · T8star-Aix"]
    A["script_type · COMBO<br/>script · STRING<br/>default_role · STRING<br/>default_language · COMBO"] -->|必填| N
    N -->|输出| Z["台词脚本 · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>机器解析预览 JSON 无需手写 · STRING<br/>一行一句可编辑批量脚本 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `script_type` | `COMBO` | 下拉选项 |
| 必填 | `script` | `STRING` | 文本 |
| 必填 | `default_role` | `STRING` | 文本 |
| 必填 | `default_language` | `COMBO` | 下拉选项 |
| 输出 1 | `台词脚本` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 输出 2 | `机器解析预览 JSON（无需手写）` | `STRING` | 文本 |
| 输出 3 | `一行一句可编辑批量脚本` | `STRING` | 文本 |

<a name="node-15"></a>

### IndexTTS 2.5 检查更新 · T8star-Aix

工作流标识 `T8_IndexTTS25_UpdateCheck`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 检查更新 · T8star-Aix"]
    A["refresh_token · INT<br/>timeout_seconds · FLOAT"] -->|必填| N
    N -->|输出| Z["更新检查 JSON · STRING<br/>检查摘要 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `refresh_token` | `INT` | 0 ～ 1000000 |
| 必填 | `timeout_seconds` | `FLOAT` | 3.0 ～ 60.0 |
| 输出 1 | `更新检查 JSON` | `STRING` | 文本 |
| 输出 2 | `检查摘要` | `STRING` | 文本 |

<a name="node-16"></a>

### IndexTTS 2.5 模型、显存与参考缓存管理 · T8star-Aix

工作流标识 `T8_IndexTTS25_MemoryControl`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 模型 显存与参考缓存管理 · T8star-Aix"]
    A["action · COMBO<br/>idle_seconds · FLOAT"] -->|必填| N
    N -->|输出| Z["显存与模型缓存报告 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `action` | `COMBO` | 下拉选项 |
| 必填 | `idle_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 输出 1 | `显存与模型缓存报告 JSON` | `STRING` | 文本 |

<a name="node-17"></a>

### IndexTTS 2.5 模型加载器 · T8star-Aix

工作流标识 `T8_IndexTTS25_ModelLoader`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 模型加载器 · T8star-Aix"]
    A["model_name · COMBO<br/>device · COMBO<br/>precision · COMBO<br/>acceleration_mode · COMBO<br/>另有 9 项"] -->|必填| N
    B["custom_model_path · STRING"] -->|可选| N
    N -->|输出| Z["IndexTTS 2.5 模型 · T8_INDEXTTS25_MODEL<br/>模型信息 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `acceleration_mode` | `COMBO` | 下拉选项 |
| 必填 | `use_cuda_kernel` | `BOOLEAN` | 布尔值 |
| 必填 | `release_after_run` | `BOOLEAN` | 布尔值 |
| 必填 | `recycle_after_runs` | `INT` | 0 ～ 1000 |
| 必填 | `verify_hashes` | `BOOLEAN` | 布尔值 |
| 必填 | `reference_device` | `COMBO` | 下拉选项 |
| 必填 | `reuse_spk_cond_for_emo` | `BOOLEAN` | 布尔值 |
| 必填 | `persistent_reference_cache` | `BOOLEAN` | 布尔值 |
| 必填 | `download_missing` | `BOOLEAN` | 布尔值 |
| 必填 | `accept_model_license` | `BOOLEAN` | 布尔值 |
| 可选 | `custom_model_path` | `STRING` | 文本 |
| 输出 1 | `IndexTTS 2.5 模型` | `T8_INDEXTTS25_MODEL` | — |
| 输出 2 | `模型信息` | `STRING` | 文本 |

<a name="node-18"></a>

### IndexTTS 2.5 环境与可选加速 · T8star-Aix

工作流标识 `T8_IndexTTS25_Environment`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 环境与可选加速 · T8star-Aix"]
    A["device · COMBO"] -->|必填| N
    N -->|输出| Z["环境报告 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | 下拉选项 |
| 输出 1 | `环境报告 JSON` | `STRING` | 文本 |

<a name="node-19"></a>

### IndexTTS 2.5 真实性能基准 · T8star-Aix

工作流标识 `T8_IndexTTS25_RuntimeBenchmark`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 真实性能基准 · T8star-Aix"]
    A["model · T8_INDEXTTS25_MODEL<br/>speaker_audio · AUDIO<br/>text · STRING<br/>language · COMBO<br/>另有 4 项"] -->|必填| N
    B["emotion · T8_INDEXTTS25_EMOTION<br/>sampling · T8_INDEXTTS25_SAMPLING"] -->|可选| N
    N -->|输出| Z["最后一次测试音频 · AUDIO<br/>真实基准 JSON · STRING<br/>基准摘要 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `T8_INDEXTTS25_MODEL` | — |
| 必填 | `speaker_audio` | `AUDIO` | 音频 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `duration_factor` | `FLOAT` | 0.5 ～ 2.0 |
| 必填 | `repeat_count` | `INT` | 1 ～ 5 |
| 必填 | `warmup` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| 可选 | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| 输出 1 | `最后一次测试音频` | `AUDIO` | 音频 |
| 输出 2 | `真实基准 JSON` | `STRING` | 文本 |
| 输出 3 | `基准摘要` | `STRING` | 文本 |

<a name="node-20"></a>

### IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix

工作流标识 `T8_IndexTTS25_RoleLibrary`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix"]
    A["voices · COMFY_AUTOGROW_V3"] -->|必填| N
    N -->|输出| Z["角色音色库 · T8_INDEXTTS25_ROLE_LIBRARY<br/>角色列表 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `voices` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `角色音色库` | `T8_INDEXTTS25_ROLE_LIBRARY` | — |
| 输出 2 | `角色列表` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
