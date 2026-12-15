# IndexTTS 2.5 T8 · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `T8_IndexTTS25_ASRProofread` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 ASR 自动校对 · T8star-Aix · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `expected_text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | Dropdown |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `识别文本` | `STRING` | Text |
| Output 2 | `是否通过` | `BOOLEAN` | Boolean |
| Output 3 | `相似度` | `FLOAT` | Float |
| Output 4 | `词级时间戳 JSON` | `STRING` | Text |
| Output 5 | `校对报告 JSON` | `STRING` | Text |
| Output 6 | `波形与逐字时间轴` | `IMAGE` | Image batch |

<a name="node-2"></a>

### IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix

Workflow ID `T8_IndexTTS25_AudioCppGenerate` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `executable_path` | `STRING` | Text |
| Required | `gguf_model_path` | `STRING` | Text |
| Required | `speaker_audio` | `AUDIO` | Audio |
| Required | `text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `duration_factor` | `FLOAT` | 0.5 to 2.0 |
| Required | `memory_saver` | `BOOLEAN` | Boolean |
| Optional | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| Output 1 | `audio.cpp 生成音频` | `AUDIO` | Audio |
| Output 2 | `实验后端报告 JSON` | `STRING` | Text |

<a name="node-3"></a>

### IndexTTS 2.5 Merge Voice Emotions · T8star-Aix

Workflow ID `T8_IndexTTS25_MergeVoiceEmotions` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 Merge Voice Emotions · T8star-Aix · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `voices` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `角色音色 / 情感库` | `T8_INDEXTTS25_ROLE_LIBRARY` | — |
| Output 2 | `角色与情感列表` | `STRING` | Text |

<a name="node-4"></a>

### IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix

Workflow ID `T8_IndexTTS25_DialogueEmotionSuggest` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `T8_INDEXTTS25_MODEL` | — |
| Required | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Required | `context_window` | `INT` | 0 to 5 |
| Required | `overwrite_existing` | `BOOLEAN` | Boolean |
| Output 1 | `带建议的台词脚本` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Output 2 | `可编辑建议 JSON` | `STRING` | Text |
| Output 3 | `分析摘要` | `STRING` | Text |

<a name="node-5"></a>

### IndexTTS 2.5 人声后处理 · T8star-Aix

Workflow ID `T8_IndexTTS25_AudioPostProcess` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 人声后处理 · T8star-Aix · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `target_peak_db` | `FLOAT` | -12.0 to -0.1 |
| Output 1 | `处理后音频` | `AUDIO` | Audio |
| Output 2 | `后处理报告 JSON` | `STRING` | Text |

<a name="node-6"></a>

### IndexTTS 2.5 分段与停顿预览 · T8star-Aix

Workflow ID `T8_IndexTTS25_TextPreview` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 分段与停顿预览 · T8star-Aix · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `T8_INDEXTTS25_MODEL` | — |
| Required | `text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Optional | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| Output 1 | `原样文本` | `STRING` | Text |
| Output 2 | `分段与停顿预览 JSON` | `STRING` | Text |

<a name="node-7"></a>

### IndexTTS 2.5 参考音频质量检测 · T8star-Aix

Workflow ID `T8_IndexTTS25_ReferenceQuality` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 参考音频质量检测 · T8star-Aix · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `auto_prepare` | `BOOLEAN` | Boolean |
| Required | `maximum_seconds` | `FLOAT` | 3.0 to 30.0 |
| Required | `silence_padding_ms` | `INT` | 0 to 1000 |
| Output 1 | `检测/优化后的参考音频` | `AUDIO` | Audio |
| Output 2 | `质量报告 JSON` | `STRING` | Text |
| Output 3 | `参考音频波形` | `IMAGE` | Image batch |

<a name="node-8"></a>

### IndexTTS 2.5 发音控制 · T8star-Aix

Workflow ID `T8_IndexTTS25_Pronunciation` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 发音控制 · T8star-Aix · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `dictionary` | `STRING` | Text |
| Required | `strict` | `BOOLEAN` | Boolean |
| Output 1 | `发音标注文本` | `STRING` | Text |
| Output 2 | `替换/校验报告` | `STRING` | Text |

<a name="node-9"></a>

### IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix

Workflow ID `T8_IndexTTS25_TimelineEditor` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Required | `timeline_edits_json` | `STRING` | Text |
| Output 1 | `编辑后的台词脚本` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Output 2 | `时间轴预览 JSON` | `STRING` | Text |
| Output 3 | `可视化时间轴` | `IMAGE` | Image batch |

<a name="node-10"></a>

### IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix

Workflow ID `T8_IndexTTS25_DialogueGenerate` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `T8_INDEXTTS25_MODEL` | — |
| Required | `role_library` | `T8_INDEXTTS25_ROLE_LIBRARY` | — |
| Required | `dialogue_script` | `T8_INDEXTTS25_DIALOGUE_SCRIPT` | — |
| Required | `seed` | `INT` | Integer |
| Required | `timeline_policy` | `COMBO` | Dropdown |
| Required | `fit_srt_slots` | `BOOLEAN` | Boolean |
| Required | `slot_duration_mode` | `COMBO` | Dropdown |
| Required | `fit_tolerance_ms` | `INT` | 0 to 2000 |
| Required | `batch_gap_ms` | `INT` | 0 to 5000 |
| Required | `postprocess_preset` | `COMBO` | Dropdown |
| Required | `postprocess_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `asr_enabled` | `BOOLEAN` | Boolean |
| Required | `asr_backend` | `COMBO` | Dropdown |
| Required | `asr_model` | `COMBO` | Dropdown |
| Required | `asr_device` | `COMBO` | Dropdown |
| Required | `asr_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `subtitle_timing_mode` | `COMBO` | Dropdown |
| Required | `subtitle_text_mode` | `COMBO` | Dropdown |
| Required | `subtitle_include_role` | `BOOLEAN` | Boolean |
| Required | `asr_retry_count` | `INT` | 0 to 3 |
| Optional | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| Output 1 | `合并音频` | `AUDIO` | Audio |
| Output 2 | `逐句音频` | `AUDIO` | List |
| Output 3 | `生成报告 JSON` | `STRING` | Text |
| Output 4 | `自动回写 SRT` | `STRING` | Text |
| Output 5 | `可视化时间轴 JSON` | `STRING` | Text |

[Node index](nodes.md) · [Next](ports-02.md)
