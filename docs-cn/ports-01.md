# comfyui-indextts25-t8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [IndexTTS 2.5 ASR 自动校对 · T8star-Aix](#node-1) | `T8_IndexTTS25_ASRProofread` | 7 / 0 | `STRING` · `BOOLEAN` · `FLOAT` … |
| [IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix](#node-2) | `T8_IndexTTS25_AudioCppGenerate` | 8 / 1 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 Merge Voice Emotions · T8star-Aix](#node-3) | `T8_IndexTTS25_MergeVoiceEmotions` | 1 / 0 | `T8_INDEXTTS25_ROLE_LIBRARY` · `STRING` |
| [IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix](#node-4) | `T8_IndexTTS25_DialogueEmotionSuggest` | 4 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` |
| [IndexTTS 2.5 人声后处理 · T8star-Aix](#node-5) | `T8_IndexTTS25_AudioPostProcess` | 4 / 0 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 分段与停顿预览 · T8star-Aix](#node-6) | `T8_IndexTTS25_TextPreview` | 3 / 1 | `STRING` |
| [IndexTTS 2.5 参考音频质量检测 · T8star-Aix](#node-7) | `T8_IndexTTS25_ReferenceQuality` | 4 / 0 | `AUDIO` · `STRING` · `IMAGE` |
| [IndexTTS 2.5 发音控制 · T8star-Aix](#node-8) | `T8_IndexTTS25_Pronunciation` | 4 / 0 | `STRING` |
| [IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix](#node-9) | `T8_IndexTTS25_TimelineEditor` | 2 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` · `IMAGE` |
| [IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix](#node-10) | `T8_IndexTTS25_DialogueGenerate` | 20 / 1 | `AUDIO` · `STRING` |

<a name="node-1"></a>

### IndexTTS 2.5 ASR 自动校对 · T8star-Aix

工作流标识 `T8_IndexTTS25_ASRProofread`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 ASR 自动校对 · T8star-Aix"]
    A["audio · AUDIO<br/>expected_text · STRING<br/>language · COMBO<br/>backend · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["识别文本 · STRING<br/>是否通过 · BOOLEAN<br/>相似度 · FLOAT<br/>词级时间戳 JSON · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `expected_text` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `识别文本` | `STRING` | 文本 |
| 输出 2 | `是否通过` | `BOOLEAN` | 布尔值 |
| 输出 3 | `相似度` | `FLOAT` | 浮点数 |
| 输出 4 | `词级时间戳 JSON` | `STRING` | 文本 |
| 输出 5 | `校对报告 JSON` | `STRING` | 文本 |
| 输出 6 | `波形与逐字时间轴` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix

工作流标识 `T8_IndexTTS25_AudioCppGenerate`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix"]
    A["executable_path · STRING<br/>gguf_model_path · STRING<br/>speaker_audio · AUDIO<br/>text · STRING<br/>另有 4 项"] -->|必填| N
    B["emotion · T8_INDEXTTS25_EMOTION"] -->|可选| N
    N -->|输出| Z["audio.cpp 生成音频 · AUDIO<br/>实验后端报告 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `executable_path` | `STRING` | 文本 |
| 必填 | `gguf_model_path` | `STRING` | 文本 |
| 必填 | `speaker_audio` | `AUDIO` | 音频 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `duration_factor` | `FLOAT` | 0.5 ～ 2.0 |
| 必填 | `memory_saver` | `BOOLEAN` | 布尔值 |
| 可选 | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| 输出 1 | `audio.cpp 生成音频` | `AUDIO` | 音频 |
| 输出 2 | `实验后端报告 JSON` | `STRING` | 文本 |

<a name="node-3"></a>

### IndexTTS 2.5 Merge Voice Emotions · T8star-Aix

工作流标识 `T8_IndexTTS25_MergeVoiceEmotions`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 Merge Voice Emotions · T8star-Aix"]
    A["voices · COMFY_AUTOGROW_V3"] -->|必填| N
    N -->|输出| Z["角色音色 / 情感库 · T8_INDEXTTS25_ROLE_LIBRARY<br/>角色与情感列表 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `voices` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `角色音色 / 情感库` | `T8_INDEXTTS25_ROLE_LIBRARY` | — |
| 输出 2 | `角色与情感列表` | `STRING` | 文本 |

<a name="node-4"></a>

### IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix

工作流标识 `T8_IndexTTS25_DialogueEmotionSuggest`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix"]
    A["model · T8_INDEXTTS25_MODEL<br/>dialogue_script · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>context_window · INT<br/>overwrite_existing · BOOLEAN"] -->|必填| N
    N -->|输出| Z["带建议的台词脚本 · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>可编辑建议 JSON · STRING<br/>分析摘要 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `T8_INDEXTTS25_MODEL` | — |
| 必填 | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 必填 | `context_window` | `INT` | 0 ～ 5 |
| 必填 | `overwrite_existing` | `BOOLEAN` | 布尔值 |
| 输出 1 | `带建议的台词脚本` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 输出 2 | `可编辑建议 JSON` | `STRING` | 文本 |
| 输出 3 | `分析摘要` | `STRING` | 文本 |

<a name="node-5"></a>

### IndexTTS 2.5 人声后处理 · T8star-Aix

工作流标识 `T8_IndexTTS25_AudioPostProcess`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 人声后处理 · T8star-Aix"]
    A["audio · AUDIO<br/>preset · COMBO<br/>strength · FLOAT<br/>target_peak_db · FLOAT"] -->|必填| N
    N -->|输出| Z["处理后音频 · AUDIO<br/>后处理报告 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `target_peak_db` | `FLOAT` | -12.0 ～ -0.1 |
| 输出 1 | `处理后音频` | `AUDIO` | 音频 |
| 输出 2 | `后处理报告 JSON` | `STRING` | 文本 |

<a name="node-6"></a>

### IndexTTS 2.5 分段与停顿预览 · T8star-Aix

工作流标识 `T8_IndexTTS25_TextPreview`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 分段与停顿预览 · T8star-Aix"]
    A["model · T8_INDEXTTS25_MODEL<br/>text · STRING<br/>language · COMBO"] -->|必填| N
    B["sampling · T8_INDEXTTS25_SAMPLING"] -->|可选| N
    N -->|输出| Z["原样文本 · STRING<br/>分段与停顿预览 JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `T8_INDEXTTS25_MODEL` | — |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 可选 | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| 输出 1 | `原样文本` | `STRING` | 文本 |
| 输出 2 | `分段与停顿预览 JSON` | `STRING` | 文本 |

<a name="node-7"></a>

### IndexTTS 2.5 参考音频质量检测 · T8star-Aix

工作流标识 `T8_IndexTTS25_ReferenceQuality`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 参考音频质量检测 · T8star-Aix"]
    A["audio · AUDIO<br/>auto_prepare · BOOLEAN<br/>maximum_seconds · FLOAT<br/>silence_padding_ms · INT"] -->|必填| N
    N -->|输出| Z["检测/优化后的参考音频 · AUDIO<br/>质量报告 JSON · STRING<br/>参考音频波形 · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `auto_prepare` | `BOOLEAN` | 布尔值 |
| 必填 | `maximum_seconds` | `FLOAT` | 3.0 ～ 30.0 |
| 必填 | `silence_padding_ms` | `INT` | 0 ～ 1000 |
| 输出 1 | `检测/优化后的参考音频` | `AUDIO` | 音频 |
| 输出 2 | `质量报告 JSON` | `STRING` | 文本 |
| 输出 3 | `参考音频波形` | `IMAGE` | 图像批次 |

<a name="node-8"></a>

### IndexTTS 2.5 发音控制 · T8star-Aix

工作流标识 `T8_IndexTTS25_Pronunciation`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 发音控制 · T8star-Aix"]
    A["text · STRING<br/>language · COMBO<br/>dictionary · STRING<br/>strict · BOOLEAN"] -->|必填| N
    N -->|输出| Z["发音标注文本 · STRING<br/>替换/校验报告 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `dictionary` | `STRING` | 文本 |
| 必填 | `strict` | `BOOLEAN` | 布尔值 |
| 输出 1 | `发音标注文本` | `STRING` | 文本 |
| 输出 2 | `替换/校验报告` | `STRING` | 文本 |

<a name="node-9"></a>

### IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix

工作流标识 `T8_IndexTTS25_TimelineEditor`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix"]
    A["dialogue_script · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>timeline_edits_json · STRING"] -->|必填| N
    N -->|输出| Z["编辑后的台词脚本 · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>时间轴预览 JSON · STRING<br/>可视化时间轴 · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 必填 | `timeline_edits_json` | `STRING` | 文本 |
| 输出 1 | `编辑后的台词脚本` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 输出 2 | `时间轴预览 JSON` | `STRING` | 文本 |
| 输出 3 | `可视化时间轴` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix

工作流标识 `T8_IndexTTS25_DialogueGenerate`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix"]
    A["model · T8_INDEXTTS25_MODEL<br/>role_library · T8_INDEXTTS25_ROLE_LIBRARY<br/>dialogue_script · T8_INDEXTTS25_DIALOGUE_SCRIPT<br/>seed · INT<br/>另有 16 项"] -->|必填| N
    B["sampling · T8_INDEXTTS25_SAMPLING"] -->|可选| N
    N -->|输出| Z["合并音频 · AUDIO<br/>逐句音频 · AUDIO<br/>生成报告 JSON · STRING<br/>自动回写 SRT · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `T8_INDEXTTS25_MODEL` | — |
| 必填 | `role_library` | `T8_INDEXTTS25_ROLE_LIBRARY` | — |
| 必填 | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `timeline_policy` | `COMBO` | 下拉选项 |
| 必填 | `fit_srt_slots` | `BOOLEAN` | 布尔值 |
| 必填 | `slot_duration_mode` | `COMBO` | 下拉选项 |
| 必填 | `fit_tolerance_ms` | `INT` | 0 ～ 2000 |
| 必填 | `batch_gap_ms` | `INT` | 0 ～ 5000 |
| 必填 | `postprocess_preset` | `COMBO` | 下拉选项 |
| 必填 | `postprocess_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `asr_enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `asr_backend` | `COMBO` | 下拉选项 |
| 必填 | `asr_model` | `COMBO` | 下拉选项 |
| 必填 | `asr_device` | `COMBO` | 下拉选项 |
| 必填 | `asr_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `subtitle_timing_mode` | `COMBO` | 下拉选项 |
| 必填 | `subtitle_text_mode` | `COMBO` | 下拉选项 |
| 必填 | `subtitle_include_role` | `BOOLEAN` | 布尔值 |
| 必填 | `asr_retry_count` | `INT` | 0 ～ 3 |
| 可选 | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| 输出 1 | `合并音频` | `AUDIO` | 音频 |
| 输出 2 | `逐句音频` | `AUDIO` | 列表 |
| 输出 3 | `生成报告 JSON` | `STRING` | 文本 |
| 输出 4 | `自动回写 SRT` | `STRING` | 文本 |
| 输出 5 | `可视化时间轴 JSON` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
