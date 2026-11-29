# Local AI Research

An experimental lab for reproducible local LLM inference, GPU and memory optimisation, model architecture research and self-hosted AI infrastructure.

This is the dedicated public research repository. The latest reviewed benchmark summaries feed the [GitHub profile](https://github.com/samo2491). No benchmark results have been published yet.

![Latest local AI benchmark results](assets/benchmark-dashboard.svg)

[![Benchmark dashboard](https://github.com/samo2491/local-ai-research/actions/workflows/benchmark-dashboard.yml/badge.svg)](https://github.com/samo2491/local-ai-research/actions/workflows/benchmark-dashboard.yml)

## Test systems

| Host label | Hardware | Focus |
|---|---|---|
| dgx-spark | NVIDIA DGX Spark | Large models, unified memory and inference engines |
| desktop | RTX 4060 8 GB + GTX 1650 SUPER 4 GB, 32 GB DDR4 | Consumer GPU inference and SSD offload |

## Research tracks

- [Experiment plan](experiments/README.md)
- [Benchmark methodology](methodology.md)
- [Adaptive MoE research proposal](notes/adaptive-moe.md)
- [Published benchmark summaries](results/)
- [Benchmark collector](scripts/collect_llama_bench.py)

## First benchmark

Requires Python 3 and a locally installed, working CUDA-enabled llama.cpp build. No package installs, model downloads, service restarts, or uploads are performed by the collector.

Clone the repository, then run from its root on your chosen machine:

```bash
git clone https://github.com/samo2491/local-ai-research.git
cd local-ai-research
```

```bash
python3 scripts/collect_llama_bench.py \
  --host desktop \
  --bench "$HOME/AI/llama.cpp/build/bin/llama-bench" \
  --model "/path/to/your/model.gguf" \
  --model-id "Qwen3.5-9B-Q4_K_M" \
  --gpu-layers 99 --threads 8 --prompt 128 --generate 128 --repetitions 3
```

On DGX Spark, select `--host dgx-spark`, point `--bench` to its local llama-bench executable, and select a model in `~/Documents/AI-Models`. Use the same model artifact and test settings for comparable results. Set CUDA_VISIBLE_DEVICES explicitly on the desktop if testing the RTX 4060 only.

Review the output folder under `runs-local/`. It contains raw JSON, stderr, and a public-candidate summary. Local paths may appear in raw files. Never upload raw logs without reviewing them.

Once reviewed, copy only the summary to `results/` with a unique filename, then commit it. The research repository workflow regenerates the dashboard, which is displayed on the profile directly. Keep redacted raw evidence where feasible and link it from the run report; a summary alone is not independent verification.

For Ollama and InferSSD, see the experiment plan. This initial collector supports llama-bench only.
