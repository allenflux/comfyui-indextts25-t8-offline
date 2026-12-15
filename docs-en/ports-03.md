# IndexTTS 2.5 T8 · Node reference

[Node index](nodes.md) · [Previous](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [IndexTTS 2.5 角色音色 · T8star-Aix](#node-21) | `T8_IndexTTS25_VoiceProfile` | 3 / 1 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 语音生成 · T8star-Aix](#node-22) | `T8_IndexTTS25_Generate` | 15 / 4 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 采样设置 · T8star-Aix](#node-23) | `T8_IndexTTS25_SamplingConfig` | 19 / 0 | `T8_INDEXTTS25_SAMPLING` · `STRING` |

<a name="node-21"></a>

### IndexTTS 2.5 角色音色 · T8star-Aix

Workflow ID `T8_IndexTTS25_VoiceProfile` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 角色音色 · T8star-Aix · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `role_name` | `STRING` | Text |
| Required | `speaker_audio` | `AUDIO` | Audio |
| Required | `language` | `COMBO` | Dropdown |
| Optional | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| Output 1 | `角色音色` | `T8_INDEXTTS25_VOICE` | — |
| Output 2 | `音色信息` | `STRING` | Text |

<a name="node-22"></a>

### IndexTTS 2.5 语音生成 · T8star-Aix

Workflow ID `T8_IndexTTS25_Generate` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 语音生成 · T8star-Aix · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `T8_INDEXTTS25_MODEL` | — |
| Required | `speaker_audio` | `AUDIO` | Audio |
| Required | `text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `duration_factor` | `FLOAT` | 0.5 to 2.0 |
| Required | `target_duration_mode` | `COMBO` | Dropdown |
| Required | `target_duration_seconds` | `FLOAT` | 0.0 to 3600.0 |
| Required | `postprocess_preset` | `COMBO` | Dropdown |
| Required | `postprocess_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed` | `INT` | Integer |
| Required | `quality_retry_count` | `INT` | 0 to 3 |
| Required | `quality_asr_backend` | `COMBO` | Dropdown |
| Required | `quality_asr_model` | `COMBO` | Dropdown |
| Required | `quality_asr_device` | `COMBO` | Dropdown |
| Required | `quality_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `whole_text` | `BOOLEAN` | Boolean |
| Optional | `stream_return` | `BOOLEAN` | Boolean |
| Optional | `emotion` | `T8_INDEXTTS25_EMOTION` | — |
| Optional | `sampling` | `T8_INDEXTTS25_SAMPLING` | — |
| Output 1 | `生成音频` | `AUDIO` | Audio |
| Output 2 | `生成信息` | `STRING` | Text |
| Output 3 | `全部候选音频` | `AUDIO` | List |

<a name="node-23"></a>

### IndexTTS 2.5 采样设置 · T8star-Aix

Workflow ID `T8_IndexTTS25_SamplingConfig` · Menu `T8star-Aix/Audio/IndexTTS 2.5`

![IndexTTS 2.5 采样设置 · T8star-Aix · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `do_sample` | `BOOLEAN` | Boolean |
| Required | `temperature` | `FLOAT` | 0.1 to 2.0 |
| Required | `top_p` | `FLOAT` | 0.05 to 1.0 |
| Required | `top_k` | `INT` | 0 to 200 |
| Required | `num_beams` | `INT` | 1 to 10 |
| Required | `repetition_penalty` | `FLOAT` | 0.1 to 20.0 |
| Required | `length_penalty` | `FLOAT` | -2.0 to 2.0 |
| Required | `max_mel_tokens` | `INT` | 256 to 4096 |
| Required | `diffusion_steps` | `INT` | 5 to 100 |
| Required | `inference_cfg_rate` | `FLOAT` | 0.0 to 1.5 |
| Required | `cfm_temperature` | `FLOAT` | 0.1 to 1.5 |
| Required | `segmentation_mode` | `COMBO` | Dropdown |
| Required | `max_text_tokens_per_segment` | `INT` | 20 to 300 |
| Required | `segment_silence_ms` | `INT` | 0 to 3000 |
| Required | `pause_preset` | `COMBO` | Dropdown |
| Required | `comma_pause_ms` | `INT` | 0 to 5000 |
| Required | `sentence_pause_ms` | `INT` | 0 to 5000 |
| Required | `paragraph_pause_ms` | `INT` | 0 to 5000 |
| Required | `text_normalization` | `BOOLEAN` | Boolean |
| Output 1 | `采样设置` | `T8_INDEXTTS25_SAMPLING` | — |
| Output 2 | `采样信息` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-02.md)
