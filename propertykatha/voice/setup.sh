#!/bin/sh
# sh setup.sh : installs Chirag's voice tool in the cloud container (never on a personal computer). About 6 GB, 10 minutes. Safe to run again.
# The environment's network must allow: github.com, pypi.org, files.pythonhosted.org, huggingface.co, us.aws.cdn.hf.co, eu.aws.cdn.hf.co, cdn-lfs-us-1.huggingface.co,
#   cas-bridge.xethub.hf.co, cas-server.xethub.hf.co, transfer.xethub.hf.co, download.pytorch.org, download-r2.pytorch.org
set -e
V=${PK_VOICE:-$HOME/pk-voice}; mkdir -p "$V"; cd "$V"
[ -d VoiceStudio ] || git clone -q https://github.com/debpalash/VoiceStudio.git
cd VoiceStudio; git checkout -q 421507c3f7ecb56f32946d4e4b70222e2682b3fa; command -v uv >/dev/null || pip install -q uv
uv sync --locked --no-default-groups --group cpu
.venv/bin/python - <<'P'
from huggingface_hub import snapshot_download as d
for m in ('k2-fsa/OmniVoice','eustlb/higgs-audio-v2-tokenizer'):print(d(m))
P
cd ..; [ -s speaker.onnx ] || curl -sfL -o speaker.onnx https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx
A=${PK_SOUNDS:-$HOME/pk-sounds}; mkdir -p "$A"; [ -d "$A/sherpa-onnx-whisper-turbo" ] || curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 | tar xj -C "$A"
[ -d "$A/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12" ] || curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12.tar.bz2 | tar xj -C "$A"   # hears Odia
pip install -q numpy sherpa-onnx 2>/dev/null || pip install -q --break-system-packages numpy sherpa-onnx
echo "ready. Next: $V/VoiceStudio/.venv/bin/python say.py script.json takes ; python3 pick.py script.json takes vo.mp3"
