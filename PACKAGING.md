# Packaging & Hardening Summary — `comfyui-indextts25-t8-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-indextts25-t8-offline` |
| Version | `0.23.2` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/T8mars/comfyui-indextts25-t8.git` (`unknown`) |
| Python Files Modified | `16` / `290` |
| OOM Preflight Call Sites Guarded | `0` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `13` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `12` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
