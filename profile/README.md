<p align="center">
  <img src="dahara-banner.png" alt="Dahara Labs: Exploring the latent space" width="100%">
</p>

**Dahara Labs is an independent AI research lab from the northeast of India, started by two brothers from Agartala, Tripura.**

We are working towards frontier-scale language models built around India: its languages, its knowledge and its points of view. We start with the languages today's models serve least, including those of our home state. It is early, and we work in the open, including the results that don't go our way.

## What we research

- **Low-resource Indic languages.** Datasets, tokenizers and translation, starting with Kokborok, Chakma, Mog and the Bengali dialects around Tripura.
- **Model building.** Pretraining data, attention, mixture-of-experts and training at small scale, so that we know what to scale.
- **Fine-tuning.** Adapting open models to new languages and knowledge on a small budget.
- **LLM inference.** Serving engines, quantization and the real cost of a token.

## Projects

### India and its languages

| Project | What it is | Status |
| --- | --- | --- |
| [bharat-data-atlas](https://github.com/daharalabs/bharat-data-atlas) | A measured data recipe for an India-first 40B model | Research and planning |
| [shoonya-tp-studio](https://github.com/sourav-dhar/shoonya-tp-studio) and [shoonya-tp-core](https://github.com/sourav-dhar/shoonya-tp-core) | An annotation platform for building datasets in Tripura's languages, forked from [AI4Bharat's Shoonya](https://github.com/AI4Bharat/Shoonya) | In development |

### Model building and fine-tuning

| Project | What it is | Status |
| --- | --- | --- |
| [era-v5-lab](https://github.com/daharalabs/era-v5-lab) | Our fork of [The School of AI's ERA V5 lab](https://github.com/theschoolofai/era-v5-lab), a shared effort to train a 120B mixture-of-experts model, which Sourav contributes to | In progress, led by The School of AI |
| [moe-lab](https://github.com/daharalabs/moe-lab) | Turning a dense GPT into a mixture of experts, then balancing, growing and dissecting it | Results published |
| [attention-variants-lab](https://github.com/daharalabs/attention-variants-lab) | The major attention mechanisms since 2017, written from scratch and tested | Code ready, GPU comparisons to come |
| [MEMo](https://github.com/daharalabs/MEMo) | A low-cost reproduction of *Memory as a Model*, using LoRA to train a small model as memory | First results |
| [system-one-from-scratch](https://github.com/daharalabs/system-one-from-scratch) | A fast decision model that returns calibrated probabilities in one pass | First findings |

### Inference

| Project | What it is | Status |
| --- | --- | --- |
| [nanoserve](https://github.com/daharalabs/nanoserve) | A small PyTorch serving engine with a paged KV cache and continuous batching | Engine working, GPU benchmarks to come |
| [serve-glm-5-2](https://github.com/daharalabs/serve-glm-5-2) | When does speculative decoding stop paying for itself? | Study design |
| [gemma-4-local-m6](https://github.com/daharalabs/gemma-4-local-m6) | Gemma 4 quantized and benchmarked on an Apple M6 laptop | In progress |
| [slm-ocr-pipeline](https://github.com/daharalabs/slm-ocr-pipeline) | Self-hosted document parsing with small open-weight models | Under construction |

We also build [Occasio](https://github.com/daharalabs/occasio), an open-source platform for running events.

## The name

**दहर** (*dahara*) means small, or subtle. The Chandogya Upanishad speaks of a tiny space within the heart, and says that heaven and earth, sun and moon are all held inside it. Latent space is the modern version of that idea: a large world folded into a small one.

## Work with us

If you speak, teach or study a low-resource Indian language, we would love to hear from you. Open an issue on any project, or reach us through our profiles: [Sourav Dhar](https://github.com/sourav-dhar) and [Sanit Dhar](https://github.com/Sanitdhar).
