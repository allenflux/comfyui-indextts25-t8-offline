# comfyui-indextts25-t8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [IndexTTS 2.5 角色音色 · T8star-Aix](#node-21) | `T8_IndexTTS25_VoiceProfile` | 3 / 1 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 语音生成 · T8star-Aix](#node-22) | `T8_IndexTTS25_Generate` | 15 / 4 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 采样设置 · T8star-Aix](#node-23) | `T8_IndexTTS25_SamplingConfig` | 19 / 0 | `T8_INDEXTTS25_SAMPLING` · `STRING` |

<a name="node-21"></a>

### IndexTTS 2.5 角色音色 · T8star-Aix

工作流标识 `T8_IndexTTS25_VoiceProfile`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 角色音色 · T8star-Aix"]
    A["role_name · STRING<br/>speaker_audio · AUDIO<br/>language · COMBO"] -->|必填| N
    B["emotion · T8_INDEXTTS25_EMOTION"] -->|可选| N
    N -->|输出| Z["角色音色 · T8_INDEXTTS25_VOICE<br/>音色信息 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `role_name` | `STRING` | 文本 |
| 必填 | `speaker_audio` | `AUDIO` | 音频 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 可选 | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| 输出 1 | `角色音色` | `T8_INDEXTTS25_VOICE` | — |
| 输出 2 | `音色信息` | `STRING` | 文本 |

<a name="node-22"></a>

### IndexTTS 2.5 语音生成 · T8star-Aix

工作流标识 `T8_IndexTTS25_Generate`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 语音生成 · T8star-Aix"]
    A["model · T8_INDEXTTS25_MODEL<br/>speaker_audio · AUDIO<br/>text · STRING<br/>language · COMBO<br/>另有 11 项"] -->|必填| N
    B["whole_text · BOOLEAN<br/>stream_return · BOOLEAN<br/>emotion · T8_INDEXTTS25_EMOTION<br/>sampling · T8_INDEXTTS25_SAMPLING"] -->|可选| N
    N -->|输出| Z["生成音频 · AUDIO<br/>生成信息 · STRING<br/>全部候选音频 · AUDIO"]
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
| 必填 | `target_duration_mode` | `COMBO` | 下拉选项 |
| 必填 | `target_duration_seconds` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `postprocess_preset` | `COMBO` | 下拉选项 |
| 必填 | `postprocess_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `quality_retry_count` | `INT` | 0 ～ 3 |
| 必填 | `quality_asr_backend` | `COMBO` | 下拉选项 |
| 必填 | `quality_asr_model` | `COMBO` | 下拉选项 |
| 必填 | `quality_asr_device` | `COMBO` | 下拉选项 |
| 必填 | `quality_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `whole_text` | `BOOLEAN` | 布尔值 |
| 可选 | `stream_return` | `BOOLEAN` | 布尔值 |
| 可选 | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| 可选 | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| 输出 1 | `生成音频` | `AUDIO` | 音频 |
| 输出 2 | `生成信息` | `STRING` | 文本 |
| 输出 3 | `全部候选音频` | `AUDIO` | 列表 |

<a name="node-23"></a>

### IndexTTS 2.5 采样设置 · T8star-Aix

工作流标识 `T8_IndexTTS25_SamplingConfig`　·　菜单 `T8star-Aix/Audio/IndexTTS 2.5`

```mermaid
flowchart LR
    N["IndexTTS 2.5 采样设置 · T8star-Aix"]
    A["do_sample · BOOLEAN<br/>temperature · FLOAT<br/>top_p · FLOAT<br/>top_k · INT<br/>另有 15 项"] -->|必填| N
    N -->|输出| Z["采样设置 · T8_INDEXTTS25_SAMPLING<br/>采样信息 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `do_sample` | `BOOLEAN` | 布尔值 |
| 必填 | `temperature` | `FLOAT` | 0.1 ～ 2.0 |
| 必填 | `top_p` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `top_k` | `INT` | 0 ～ 200 |
| 必填 | `num_beams` | `INT` | 1 ～ 10 |
| 必填 | `repetition_penalty` | `FLOAT` | 0.1 ～ 20.0 |
| 必填 | `length_penalty` | `FLOAT` | -2.0 ～ 2.0 |
| 必填 | `max_mel_tokens` | `INT` | 256 ～ 4096 |
| 必填 | `diffusion_steps` | `INT` | 5 ～ 100 |
| 必填 | `inference_cfg_rate` | `FLOAT` | 0.0 ～ 1.5 |
| 必填 | `cfm_temperature` | `FLOAT` | 0.1 ～ 1.5 |
| 必填 | `segmentation_mode` | `COMBO` | 下拉选项 |
| 必填 | `max_text_tokens_per_segment` | `INT` | 20 ～ 300 |
| 必填 | `segment_silence_ms` | `INT` | 0 ～ 3000 |
| 必填 | `pause_preset` | `COMBO` | 下拉选项 |
| 必填 | `comma_pause_ms` | `INT` | 0 ～ 5000 |
| 必填 | `sentence_pause_ms` | `INT` | 0 ～ 5000 |
| 必填 | `paragraph_pause_ms` | `INT` | 0 ～ 5000 |
| 必填 | `text_normalization` | `BOOLEAN` | 布尔值 |
| 输出 1 | `采样设置` | `T8_INDEXTTS25_SAMPLING` | — |
| 输出 2 | `采样信息` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)
