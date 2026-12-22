<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.png">
    <img src="assets/hero.gif" width="100%" alt="Letters from Indian scripts drift like a galaxy, fold into a single point of light, and open into the Dahara Labs seal. Exploring the latent space.">
  </picture>
</p>

**Dahara Labs is an independent AI research lab from the northeast of India, started by two brothers from Agartala, Tripura.** We are working towards frontier-scale language models built around India, starting with the languages today's models serve least.

**दहर** (*dahara*) means small, or subtle. The Chandogya Upanishad speaks of a tiny space within the heart that holds heaven and earth, sun and moon. Latent space is the modern version of that idea: a large world folded into a small one.

## The languages we start with

<img src="assets/languages.svg" width="100%" alt="A map of fourteen languages of Tripura, including Kokborok, Chakma, Bishnupriya, Mog, Mizo and Garo, and seven regional varieties of Bengali, all flowing into the Dahara seal.">

Few of these languages have the data a modern model needs. So we begin at the beginning: a place for speakers to collect, check and label real sentences.

<img src="assets/bytes.svg" width="100%" alt="The name Kokborok takes 8 bytes in Latin letters and 15 in Bengali letters. Chakma, in its own script, takes 24.">

## Where we are, drawn to scale

<img src="assets/scale.svg" width="100%" alt="Three circles with areas in proportion to model size: 120 billion parameters for the shared ERA V5 model led by The School of AI, 40 billion for the India-first model we are planning data for, and 21 million for the model we trained in moe-lab, which appears as a dot.">

We are early, and we would rather show it than hide it. Small models are where we learn what is worth scaling.

## How we get there

<img src="assets/path.svg" width="100%" alt="Five steps. Listen: collect and check real sentences. Measure: decide what a model should read. Build: learn what is worth scaling. Adapt: teach it new knowledge cheaply. Serve: answer fast, on small machines.">

## Inside the work

**Half the experts were asleep.** A mixture-of-experts model splits its work among many small experts. Left alone, about half of ours barely took part. A balancer woke most of them up. This is real training data from [moe-lab](https://github.com/daharalabs/moe-lab).

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/experts-still.png">
  <img src="assets/experts.gif" width="100%" alt="Two grids of 768 experts during training on 30 million tokens. Without balancing, about 390 experts stay nearly idle. With a balancer, about 60 do.">
</picture>

<sub>Each row is one of 12 layers and each column one of 64 experts. Bright means busy. "Nearly idle" means under a tenth of an even share.</sub>

**What if a model read less?** Every new word can look back at all the words before it, or at a chosen few. [attention-variants-lab](https://github.com/daharalabs/attention-variants-lab) rebuilds the major answers since 2017 from scratch.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/attention-still.png">
  <img src="assets/attention.gif" width="100%" alt="Four attention patterns over 24 tokens. Full attention needs 300 lookups, the Sparse Transformer 156, a sliding window 110, and StreamingLLM 147.">
</picture>

## Projects

<p align="center">
  <a href="https://github.com/sourav-dhar/shoonya-tp-studio"><img src="assets/card-shoonya.svg" width="49%" alt="Shoonya TP"></a>
  <a href="https://github.com/daharalabs/bharat-data-atlas"><img src="assets/card-atlas.svg" width="49%" alt="bharat-data-atlas"></a>
  <a href="https://github.com/daharalabs/era-v5-lab"><img src="assets/card-era.svg" width="49%" alt="era-v5-lab"></a>
  <a href="https://github.com/daharalabs/moe-lab"><img src="assets/card-moe.svg" width="49%" alt="moe-lab"></a>
  <a href="https://github.com/daharalabs/attention-variants-lab"><img src="assets/card-attention.svg" width="49%" alt="attention-variants-lab"></a>
  <a href="https://github.com/daharalabs/MEMo"><img src="assets/card-memo.svg" width="49%" alt="MEMo"></a>
  <a href="https://github.com/daharalabs/system-one-from-scratch"><img src="assets/card-system.svg" width="49%" alt="system-one-from-scratch"></a>
  <a href="https://github.com/daharalabs/nanoserve"><img src="assets/card-nanoserve.svg" width="49%" alt="nanoserve"></a>
  <a href="https://github.com/daharalabs/serve-glm-5-2"><img src="assets/card-glm.svg" width="49%" alt="serve-glm-5-2"></a>
  <a href="https://github.com/daharalabs/gemma-4-local-m6"><img src="assets/card-gemma.svg" width="49%" alt="gemma-4-local-m6"></a>
  <a href="https://github.com/daharalabs/slm-ocr-pipeline"><img src="assets/card-ocr.svg" width="49%" alt="slm-ocr-pipeline"></a>
  <a href="https://github.com/daharalabs/occasio"><img src="assets/card-occasio.svg" width="49%" alt="Occasio"></a>
</p>

<details>
<summary>The same list as text</summary>
<br>

- [Shoonya TP](https://github.com/sourav-dhar/shoonya-tp-studio): an annotation platform for Tripura's languages, forked from [AI4Bharat's Shoonya](https://github.com/AI4Bharat/Shoonya) ([web app](https://github.com/sourav-dhar/shoonya-tp-studio), [backend](https://github.com/sourav-dhar/shoonya-tp-core)). In development.
- [bharat-data-atlas](https://github.com/daharalabs/bharat-data-atlas): a measured data recipe for an India-first 40B model. Research and planning.
- [era-v5-lab](https://github.com/daharalabs/era-v5-lab): our fork of [The School of AI's ERA V5 lab](https://github.com/theschoolofai/era-v5-lab), a shared effort to train a 120B mixture-of-experts model. In progress.
- [moe-lab](https://github.com/daharalabs/moe-lab): a dense GPT turned into a mixture of experts, then balanced, grown and dissected. Results published.
- [attention-variants-lab](https://github.com/daharalabs/attention-variants-lab): the major attention mechanisms since 2017, from scratch. Code ready, GPU comparisons next.
- [MEMo](https://github.com/daharalabs/MEMo): a low-cost reproduction of *Memory as a Model*. First results.
- [system-one-from-scratch](https://github.com/daharalabs/system-one-from-scratch): a fast decision model with calibrated probabilities. First findings.
- [nanoserve](https://github.com/daharalabs/nanoserve): a small PyTorch serving engine with continuous batching. Engine works, GPU benchmarks next.
- [serve-glm-5-2](https://github.com/daharalabs/serve-glm-5-2): when does speculative decoding stop paying for itself? Study design.
- [gemma-4-local-m6](https://github.com/daharalabs/gemma-4-local-m6): Gemma 4 quantized and measured on an Apple M6 laptop. In progress.
- [slm-ocr-pipeline](https://github.com/daharalabs/slm-ocr-pipeline): self-hosted document parsing with small models. Under construction.
- [Occasio](https://github.com/daharalabs/occasio): an open-source platform for running events. In development.

</details>

## Work with us

If you speak, teach or study a low-resource Indian language, we would love to hear from you. Open an issue on any project, or write to us through our profiles: [Sourav Dhar](https://github.com/sourav-dhar) and [Sanit Dhar](https://github.com/Sanitdhar).
