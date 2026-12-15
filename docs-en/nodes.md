# IndexTTS 2.5 T8 · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### T8star-Aix/Audio/IndexTTS 2.5

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [IndexTTS 2.5 ASR 自动校对 · T8star-Aix](ports-01.md#node-1) | `T8_IndexTTS25_ASRProofread` | 7 / 0 | `STRING` · `BOOLEAN` · `FLOAT` … |
| [IndexTTS 2.5 audio.cpp 实验生成 · T8star-Aix](ports-01.md#node-2) | `T8_IndexTTS25_AudioCppGenerate` | 8 / 1 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 Merge Voice Emotions · T8star-Aix](ports-01.md#node-3) | `T8_IndexTTS25_MergeVoiceEmotions` | 1 / 0 | `T8_INDEXTTS25_ROLE_LIBRARY` · `STRING` |
| [IndexTTS 2.5 上下文逐句情感建议 · T8star-Aix](ports-01.md#node-4) | `T8_IndexTTS25_DialogueEmotionSuggest` | 4 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` |
| [IndexTTS 2.5 人声后处理 · T8star-Aix](ports-01.md#node-5) | `T8_IndexTTS25_AudioPostProcess` | 4 / 0 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 分段与停顿预览 · T8star-Aix](ports-01.md#node-6) | `T8_IndexTTS25_TextPreview` | 3 / 1 | `STRING` |
| [IndexTTS 2.5 参考音频质量检测 · T8star-Aix](ports-01.md#node-7) | `T8_IndexTTS25_ReferenceQuality` | 4 / 0 | `AUDIO` · `STRING` · `IMAGE` |
| [IndexTTS 2.5 发音控制 · T8star-Aix](ports-01.md#node-8) | `T8_IndexTTS25_Pronunciation` | 4 / 0 | `STRING` |
| [IndexTTS 2.5 可视化时间轴编辑 · T8star-Aix](ports-01.md#node-9) | `T8_IndexTTS25_TimelineEditor` | 2 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` · `IMAGE` |
| [IndexTTS 2.5 多角色 / SRT 生成 · T8star-Aix](ports-01.md#node-10) | `T8_IndexTTS25_DialogueGenerate` | 20 / 1 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 字幕自动回写 · T8star-Aix](ports-02.md#node-11) | `T8_IndexTTS25_SubtitleRewrite` | 5 / 0 | `STRING` |
| [IndexTTS 2.5 已保存音色 · T8star-Aix](ports-02.md#node-12) | `T8_IndexTTS25_SavedVoice` | 4 / 0 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 情感控制 · T8star-Aix](ports-02.md#node-13) | `T8_IndexTTS25_EmotionControl` | 1 / 0 | `T8_INDEXTTS25_EMOTION` · `STRING` |
| [IndexTTS 2.5 批量台词 / SRT · T8star-Aix](ports-02.md#node-14) | `T8_IndexTTS25_DialogueScript` | 4 / 0 | `T8_INDEXTTS25_DIALOGUE_SCRIPT` · `STRING` |
| [IndexTTS 2.5 检查更新 · T8star-Aix](ports-02.md#node-15) | `T8_IndexTTS25_UpdateCheck` | 2 / 0 | `STRING` |
| [IndexTTS 2.5 模型、显存与参考缓存管理 · T8star-Aix](ports-02.md#node-16) | `T8_IndexTTS25_MemoryControl` | 2 / 0 | `STRING` |
| [IndexTTS 2.5 模型加载器 · T8star-Aix](ports-02.md#node-17) | `T8_IndexTTS25_ModelLoader` | 13 / 1 | `T8_INDEXTTS25_MODEL` · `STRING` |
| [IndexTTS 2.5 环境与可选加速 · T8star-Aix](ports-02.md#node-18) | `T8_IndexTTS25_Environment` | 1 / 0 | `STRING` |
| [IndexTTS 2.5 真实性能基准 · T8star-Aix](ports-02.md#node-19) | `T8_IndexTTS25_RuntimeBenchmark` | 8 / 2 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 角色音色 / 情感合并 · T8star-Aix](ports-02.md#node-20) | `T8_IndexTTS25_RoleLibrary` | 1 / 0 | `T8_INDEXTTS25_ROLE_LIBRARY` · `STRING` |
| [IndexTTS 2.5 角色音色 · T8star-Aix](ports-03.md#node-21) | `T8_IndexTTS25_VoiceProfile` | 3 / 1 | `T8_INDEXTTS25_VOICE` · `STRING` |
| [IndexTTS 2.5 语音生成 · T8star-Aix](ports-03.md#node-22) | `T8_IndexTTS25_Generate` | 15 / 4 | `AUDIO` · `STRING` |
| [IndexTTS 2.5 采样设置 · T8star-Aix](ports-03.md#node-23) | `T8_IndexTTS25_SamplingConfig` | 19 / 0 | `T8_INDEXTTS25_SAMPLING` · `STRING` |
