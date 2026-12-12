from __future__ import annotations

import base64
from contextlib import closing

import numpy as np

from .audio_adapter import INDEXTTS_SAMPLE_RATE


class WorkflowAudioStream:
    """First-pass mono PCM preview, private to the client that submitted the prompt."""

    def __init__(self, send, client_id, prompt_id, node_id, list_index):
        self.send = send
        self.client_id = client_id
        self.identity = dict(prompt_id=prompt_id, node_id=node_id, list_index=list_index)
        self.sequence = 0
        self.frames = 0
        self.revision = 0

    @classmethod
    def for_current_prompt(cls):
        from comfy_execution.utils import get_executing_context
        from server import PromptServer

        server = PromptServer.instance
        context = get_executing_context()
        if context is None or not server.client_id:
            raise ValueError("启用逐段音频时，请在 POST /prompt 指定接收该任务的 client_id。")
        return cls(server.send_sync, server.client_id, context.prompt_id, context.node_id, context.list_index)

    def event(self, kind, **fields):
        data = dict(self.identity, revision=self.revision, **fields)
        self.send("indextts.audio." + kind, data, self.client_id)

    def emit(self, samples, block_index):
        pcm = np.asarray(samples, dtype="<i2").reshape(-1)
        if not pcm.size:
            return
        self.event(
            "chunk", sequence=self.sequence, start_frame=self.frames, block_index=block_index,
            sample_rate=INDEXTTS_SAMPLE_RATE, channels=1, format="s16le",
            frames=pcm.size, pcm_base64=base64.b64encode(pcm.tobytes()).decode("ascii"),
        )
        self.frames += pcm.size
        self.sequence += 1

    def silence(self, milliseconds, block_index):
        frames = round(milliseconds * INDEXTTS_SAMPLE_RATE / 1000)
        if frames > 0:
            self.emit(np.zeros(frames, dtype="<i2"), block_index)

    def generate(self, model, kwargs, block_index):
        with closing(model.infer(**kwargs, stream_return=True, return_stream_result=True)) as chunks:
            while True:
                try:
                    chunk = next(chunks)
                except StopIteration as done:
                    return done.value
                self.emit(chunk.detach().cpu().numpy(), block_index)

    def reset(self):
        if self.sequence:
            self.revision += 1
            self.event("reset")
            self.sequence = 0
            self.frames = 0

    def finish(self):
        self.event("end", chunks=self.sequence, frames=self.frames)
