#!/bin/bash
# Serve Red Hat's 4-bit Qwen3.8-27B locally for tests. Port 8001, loopback only.
# Attention backend and sampler are left to vLLM's defaults (FlashInfer on this GPU/model).
export VLLM_SERVER_DEV_MODE=1          # exposes /sleep and /wake_up
export HF_HUB_OFFLINE=1                # never download at serve time
# FlashInfer compiles GPU kernels on first use. The machine has no system CUDA toolkit, so FlashInfer
# uses nvcc 13.0 from the micromamba env `cuda13` (matching PyTorch's CUDA 13.0 headers) together with
# the system gcc/g++ 11.4, so the built kernels link against the system libstdc++ that vLLM loads.
# The env is deliberately not activated: activation would switch the host compiler to conda's GCC 15.
export CUDA_HOME=$HOME/micromamba/envs/cuda13
export PATH=$HOME/vllm-env/bin:/usr/bin:/bin:$PATH
unset CC CXX NVCC_PREPEND_FLAGS NVCC_APPEND_FLAGS
MODEL=$HOME/.cache/huggingface/hub/models--RedHatAI--Qwen3.8-27B-INT4/snapshots/e45c27e8f463817db788d141a73a3c235a0a7c0c
# Record this process's own ID (it becomes the vLLM server via exec) so `kill -- -PID` stops it and its workers.
echo $$ > "$HOME/gpu-tests/serve_27b.pid"
exec $HOME/vllm-env/bin/vllm serve "$MODEL" \
  --served-model-name qwen3.8-27b-int4 \
  --host 127.0.0.1 --port 8001 \
  --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 \
  --enable-sleep-mode \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --max-model-len 114688 \
  --max-num-seqs 4 \
  --max-num-batched-tokens 2048 \
  --kv-cache-memory-bytes 4294967296   # fixed 4 GiB working memory (about 100k tokens), same every start; the inspector needs up to 98k context (18 Nov)
