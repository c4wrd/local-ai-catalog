# Editorial audit of the first published site

Compared against GitHub Pages commit 77faa3b. The first pass examined the main region of every route for depth, practical instructions, dependence on off-site resources and overlap with its source template. The second pass checks the same paths against the new build. Counts approximate visible words including code and labels, excluding the sidebar, section contents navigation and expandable raw listings. They indicate scale only.

The highest priority was a reader without an ML stack or web access. Next came label alignment and data leakage in training, model-specific compatibility and storage traps, then evaluation and diagnosis for each task. The new start, glossary and troubleshooting pages have no original route.

| Original path | Before | After | Initial gap → editorial response |
| --- | ---: | ---: | --- |
| /archive/ | 208 | 447 | Raw links → disconnected setup and SQL example |
| /catalog/ | 157 | 336 | Hidden selection semantics → budget, export and unknown-size instructions |
| /evaluation/benchmark-design/ | 84 | 313 | Brief sketch → Specify the decision before collecting scores and Work a confusion matrix |
| /evaluation/ | 12 | 111 | Bare list → section orientation and selection guidance |
| /evaluation/regression-testing/ | 89 | 329 | Brief sketch → Build a release fixture and Locate the first divergence |
| /examples/ | 556 | 771 | External script files → inline sources and test status |
| /foundations/attention/ | 98 | 376 | Brief sketch → Work through one head and Connect the calculation to an implementation |
| /foundations/embeddings/ | 95 | 321 | Brief sketch → Which representation should you save? and A pooling calculation |
| /foundations/ | 12 | 171 | Bare list → section orientation and selection guidance |
| /foundations/tokenization/ | 96 | 337 | Brief sketch → Follow text through the pipeline and Inspect a saved tokenizer |
| /foundations/transformers/ | 107 | 363 | Brief sketch → Trace one forward pass and Choose the information flow |
| /hardware/cpu-inference/ | 83 | 286 | Brief sketch → Separate two workloads and Benchmark thread count |
| /hardware/gpu-selection/ | 100 | 332 | Brief sketch → Turn a use case into a memory budget and Inspect a PyTorch installation |
| /hardware/ | 16 | 161 | Bare list → section orientation and selection guidance |
| /hardware/kv-cache/ | 97 | 321 | Brief sketch → Account for every dimension and Allocation policy changes the measured result |
| /hardware/multiple-gpus/ | 77 | 295 | Brief sketch → Map the bottleneck before splitting and Plan for asymmetry |
| / | 82 | 114 | No starting point without packages → standalone count model |
| /inference/exllama/ | 83 | 301 | Brief sketch → Identify the checkpoint contract and Compare conversions |
| /inference/gguf/ | 89 | 312 | Brief sketch → Read the container from the outside in and Distinguish shards from variants |
| /inference/ | 18 | 257 | Bare list → section orientation and selection guidance |
| /inference/llama.cpp/ | 94 | 300 | Brief sketch → Establish a CPU reference and Tune one constraint at a time |
| /inference/mlx-on-apple-silicon/ | 87 | 291 | Brief sketch → Plan around a shared pool and Try it locally |
| /inference/ollama/ | 88 | 270 | Brief sketch → Build a reproducible local model and Interpret timings |
| /inference/transformers/ | 84 | 308 | Brief sketch → Choose the correct head and Run a CPU completion |
| /inference/vllm/ | 78 | 283 | Brief sketch → Understand the scheduler and Exercise a private endpoint |
| /language/base-and-chat-models/ | 98 | 346 | Brief sketch → Decide what counts as a valid input and Save a prompt fixture |
| /language/coding-models/ | 94 | 349 | Brief sketch → Construct a reproducible repair problem and Interpret attempts |
| /language/context-windows/ | 99 | 332 | Brief sketch → Build a budget from the rendered input and Measure effective reach |
| /language/ | 22 | 214 | Bare list → section orientation and selection guidance |
| /language/model-families/ | 98 | 301 | Brief sketch → Read a family tree and Compare without confounding variables |
| /language/multilingual-models/ | 91 | 309 | Brief sketch → Measure cost per useful answer and Build a small language panel |
| /language/reasoning-evaluation/ | 88 | 279 | Brief sketch → Separate solving from formatting and Compare compute budgets |
| /library/ | 211 | 275 | Unordered list → section paths and prerequisite links |
| /models/ | 70 | 204 | Bare list → section orientation and selection guidance |
| /models/record-1/ | 144 | 451 | Generic task description → BAAI/bge-reranker-v2-m3 compatibility, tree and digest coverage |
| /models/record-10/ | 132 | 446 | Generic task description → google-bert/bert-base-uncased compatibility, tree and digest coverage |
| /models/record-11/ | 127 | 432 | Generic task description → sentence-transformers/all-MiniLM-L6-v2 compatibility, tree and digest coverage |
| /models/record-12/ | 137 | 464 | Generic task description → hexgrad/Kokoro-82M compatibility, tree and digest coverage |
| /models/record-13/ | 141 | 449 | Generic task description → facebook/musicgen-medium compatibility, tree and digest coverage |
| /models/record-14/ | 142 | 461 | Generic task description → argmaxinc/whisperkit-coreml compatibility, tree and digest coverage |
| /models/record-15/ | 138 | 446 | Generic task description → ai-coustics/quail-voice-focus compatibility, tree and digest coverage |
| /models/record-16/ | 139 | 450 | Generic task description → laion/clap-htsat-fused compatibility, tree and digest coverage |
| /models/record-17/ | 143 | 450 | Generic task description → LiquidAI/d1-Omni-2B-GGUF compatibility, tree and digest coverage |
| /models/record-18/ | 136 | 437 | Generic task description → pyannote/segmentation-3.0 compatibility, tree and digest coverage |
| /models/record-19/ | 140 | 459 | Generic task description → depth-anything/Depth-Anything-V2-Small-hf compatibility, tree and digest coverage |
| /models/record-2/ | 136 | 466 | Generic task description → w11wo/indonesian-roberta-base-posp-tagger compatibility, tree and digest coverage |
| /models/record-20/ | 137 | 450 | Generic task description → google/vit-base-patch16-224 compatibility, tree and digest coverage |
| /models/record-21/ | 137 | 454 | Generic task description → microsoft/table-transformer-structure-recognition compatibility, tree and digest coverage |
| /models/record-22/ | 136 | 472 | Generic task description → mattmdjaga/segformer_b2_clothes compatibility, tree and digest coverage |
| /models/record-23/ | 139 | 449 | Generic task description → Comfy-Org/Qwen-Image-2.1 compatibility, tree and digest coverage |
| /models/record-24/ | 136 | 441 | Generic task description → zai-org/GLM-OCR compatibility, tree and digest coverage |
| /models/record-25/ | 140 | 446 | Generic task description → unsloth/Qwen-Image-Edit-2511-GGUF compatibility, tree and digest coverage |
| /models/record-26/ | 135 | 450 | Generic task description → Comfy-Org/Wan-2.2 compatibility, tree and digest coverage |
| /models/record-27/ | 138 | 440 | Generic task description → Comfy-Org/RelayVSR compatibility, tree and digest coverage |
| /models/record-28/ | 135 | 442 | Generic task description → facebook/vjepa2-vitl-fpc64-256 compatibility, tree and digest coverage |
| /models/record-29/ | 143 | 492 | Generic task description → AtomicChat/Qwen4-35B-A3B-Pi-LoRA compatibility, tree and digest coverage |
| /models/record-3/ | 141 | 450 | Generic task description → google/tapas-base-finetuned-wtq compatibility, tree and digest coverage |
| /models/record-30/ | 133 | 457 | Generic task description → bageldotcom/worlddit compatibility, tree and digest coverage |
| /models/record-31/ | 139 | 438 | Generic task description → autogluon/mitra-classifier-2 compatibility, tree and digest coverage |
| /models/record-32/ | 135 | 425 | Generic task description → autogluon/mitra-regressor compatibility, tree and digest coverage |
| /models/record-33/ | 132 | 442 | Generic task description → cross-encoder/ms-marco-MiniLM-L6-v2 compatibility, tree and digest coverage |
| /models/record-34/ | 139 | 435 | Generic task description → autogluon/chronos-2 compatibility, tree and digest coverage |
| /models/record-35/ | 136 | 462 | Generic task description → QuantStack/Wan2.2-TI2V-5B-GGUF compatibility, tree and digest coverage |
| /models/record-36/ | 140 | 463 | Generic task description → unsloth/Qwen4-35B-A3B-GGUF compatibility, tree and digest coverage |
| /models/record-37/ | 142 | 465 | Generic task description → Novice25/Qwen-Image-Edit-Rapid-AIO-GGUF compatibility, tree and digest coverage |
| /models/record-38/ | 140 | 519 | Generic task description → MiniMaxAI/MiniMax-H3 compatibility, tree and digest coverage |
| /models/record-39/ | 140 | 445 | Generic task description → Salesforce/blip-vqa-base compatibility, tree and digest coverage |
| /models/record-4/ | 141 | 451 | Generic task description → deepset/roberta-base-squad2 compatibility, tree and digest coverage |
| /models/record-40/ | 142 | 460 | Generic task description → impira/layoutlm-document-qa compatibility, tree and digest coverage |
| /models/record-41/ | 129 | 440 | Generic task description → openai/clip-vit-base-patch32 compatibility, tree and digest coverage |
| /models/record-42/ | 139 | 439 | Generic task description → eremeev-d/graphpfn-1.3 compatibility, tree and digest coverage |
| /models/record-43/ | 141 | 449 | Generic task description → facebook/sam3 compatibility, tree and digest coverage |
| /models/record-44/ | 139 | 450 | Generic task description → IDEA-Research/grounding-dino-base compatibility, tree and digest coverage |
| /models/record-45/ | 137 | 442 | Generic task description → microsoft/TRELLIS-text-xlarge compatibility, tree and digest coverage |
| /models/record-46/ | 134 | 437 | Generic task description → microsoft/TRELLIS.2-4B compatibility, tree and digest coverage |
| /models/record-47/ | 139 | 444 | Generic task description → facebook/dinov2-base compatibility, tree and digest coverage |
| /models/record-48/ | 135 | 442 | Generic task description → tencent/WeMM-Video-35BA3B-GGUF compatibility, tree and digest coverage |
| /models/record-49/ | 139 | 448 | Generic task description → usyd-community/vitpose-base-simple compatibility, tree and digest coverage |
| /models/record-5/ | 134 | 446 | Generic task description → facebook/bart-large-mnli compatibility, tree and digest coverage |
| /models/record-50/ | 138 | 458 | Generic task description → jinaai/jina-embeddings-v4 compatibility, tree and digest coverage |
| /models/record-51/ | 153 | 456 | Generic task description → google/gemma-4-E4B-it compatibility, tree and digest coverage |
| /models/record-52/ | 138 | 496 | Generic task description → Efficient-Large-Model/Open-H3-Regenerate-2K compatibility, tree and digest coverage |
| /models/record-53/ | 128 | 447 | Generic task description → Qwen/Qwen2.5-0.5B-Instruct compatibility, tree and digest coverage |
| /models/record-54/ | 126 | 449 | Generic task description → Qwen/Qwen2.5-Coder-7B-Instruct compatibility, tree and digest coverage |
| /models/record-55/ | 126 | 451 | Generic task description → Qwen/Qwen3-4B-Instruct-2507 compatibility, tree and digest coverage |
| /models/record-56/ | 124 | 493 | Generic task description → mistralai/Mistral-7B-v0.1 compatibility, tree and digest coverage |
| /models/record-57/ | 125 | 474 | Generic task description → meta-llama/Llama-3.2-3B-Instruct compatibility, tree and digest coverage |
| /models/record-58/ | 126 | 445 | Generic task description → openai/whisper-tiny compatibility, tree and digest coverage |
| /models/record-59/ | 128 | 464 | Generic task description → google/ddpm-cat-256 compatibility, tree and digest coverage |
| /models/record-6/ | 138 | 461 | Generic task description → google-t5/t5-small compatibility, tree and digest coverage |
| /models/record-60/ | 129 | 460 | Generic task description → stabilityai/stable-diffusion-xl-base-1.0 compatibility, tree and digest coverage |
| /models/record-61/ | 128 | 448 | Generic task description → HuggingFaceTB/SmolVLM-256M-Instruct compatibility, tree and digest coverage |
| /models/record-62/ | 126 | 438 | Generic task description → HuggingFaceTB/SmolLM2-135M compatibility, tree and digest coverage |
| /models/record-7/ | 132 | 444 | Generic task description → facebook/bart-large-cnn compatibility, tree and digest coverage |
| /models/record-8/ | 134 | 445 | Generic task description → BAAI/bge-small-en-v1.5 compatibility, tree and digest coverage |
| /models/record-9/ | 139 | 448 | Generic task description → openai-community/gpt2 compatibility, tree and digest coverage |
| /post-training/adapter-merging/ | 89 | 358 | Brief sketch → Decide whether to merge and Verify a PEFT export |
| /post-training/direct-preference-optimization/ | 107 | 387 | Brief sketch → Compute one pair by hand and Verify a training run |
| /post-training/distillation/ | 89 | 319 | Brief sketch → Match the student&rsquo;s output space and Different tokenizers |
| /post-training/ | 24 | 321 | Bare list → section orientation and selection guidance |
| /post-training/lora/ | 108 | 414 | Brief sketch → Follow one update through the layer and Plan an experiment |
| /post-training/policy-optimization/ | 93 | 326 | Brief sketch → Understand one clipped update and Keep two comparisons separate |
| /post-training/preference-datasets/ | 93 | 314 | Brief sketch → Annotate a concrete pair and Detect shortcuts |
| /post-training/qlora/ | 101 | 337 | Brief sketch → Trace storage and computation separately and Isolate an out-of-memory failure |
| /post-training/sample-packing/ | 97 | 303 | Brief sketch → Draw the attention boundary and Calculate the gain |
| /post-training/supervised-fine-tuning/ | 96 | 365 | Brief sketch → Build labels you can inspect and Prevent subtle boundary errors |
| /preservation/dependency-preservation/ | 94 | 309 | Brief sketch → Prepare a disconnected installation and Prove it works |
| /preservation/disaster-recovery/ | 97 | 341 | Brief sketch → Write a recovery target and Rehearse from a blank machine |
| /preservation/ | 23 | 255 | Bare list → section orientation and selection guidance |
| /preservation/integrity-checks/ | 94 | 317 | Brief sketch → Verify an Atlas export locally and Establish a local baseline |
| /preservation/license-review/ | 90 | 317 | Brief sketch → Create a decision record and Try it locally |
| /preservation/private-buckets/ | 88 | 316 | Brief sketch → Organize access around restoration and Inspect an existing bucket |
| /preservation/repository-snapshots/ | 99 | 347 | Brief sketch → Read the directory before selecting files and Find missing weight shards |
| /preservation/s3-storage-classes/ | 95 | 315 | Brief sketch → Build a cost worksheet and Compare two hypothetical offers |
| /quantization/awq/ | 75 | 283 | Brief sketch → Why activation magnitude matters and Design a calibration check |
| /quantization/fp8-and-int8/ | 82 | 288 | Brief sketch → Compare two eight-bit representations and Separate the operations |
| /quantization/gptq/ | 86 | 300 | Brief sketch → Why nearest rounding can be suboptimal and Read conversion settings |
| /quantization/ | 15 | 157 | Bare list → section orientation and selection guidance |
| /quantization/precision-budgets/ | 90 | 279 | Brief sketch → Include block metadata and Try it locally |
| /retrieval/ | 15 | 142 | Bare list → section orientation and selection guidance |
| /retrieval/local-agents/ | 93 | 338 | Brief sketch → Model a tool call as a state transition and Exercise failure paths |
| /retrieval/retrieval-augmented-generation/ | 94 | 339 | Brief sketch → Trace a question through the system and Diagnose a wrong answer |
| /retrieval/vector-indexes/ | 89 | 351 | Brief sketch → Build an exact reference first and Choose an index |
| /tasks/any-to-any/ | 104 | 328 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/audio-classification/ | 94 | 324 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/audio-text-to-text/ | 95 | 327 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/audio-to-audio/ | 95 | 323 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/automatic-speech-recognition/ | 100 | 341 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/depth-estimation/ | 100 | 335 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/document-question-answering/ | 98 | 338 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/feature-extraction/ | 104 | 332 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/fill-mask/ | 95 | 318 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/graph-ml/ | 100 | 326 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-classification/ | 106 | 336 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-feature-extraction/ | 96 | 317 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-segmentation/ | 92 | 317 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-text-to-image/ | 94 | 317 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-text-to-text/ | 91 | 326 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-text-to-video/ | 91 | 309 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-to-3d/ | 86 | 306 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-to-image/ | 94 | 328 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-to-text/ | 91 | 307 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/image-to-video/ | 87 | 312 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/ | 110 | 174 | Bare list → section orientation and selection guidance |
| /tasks/keypoint-detection/ | 93 | 316 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/mask-generation/ | 95 | 321 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/object-detection/ | 94 | 328 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/question-answering/ | 98 | 324 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/reinforcement-learning/ | 99 | 328 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/robotics/ | 94 | 314 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/sentence-similarity/ | 95 | 307 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/summarization/ | 95 | 316 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/table-question-answering/ | 100 | 322 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/tabular-classification/ | 97 | 318 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/tabular-regression/ | 90 | 302 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-classification/ | 105 | 323 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-generation/ | 101 | 328 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-ranking/ | 93 | 314 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-to-3d/ | 90 | 310 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-to-audio/ | 100 | 323 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-to-image/ | 90 | 329 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-to-speech/ | 94 | 315 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/text-to-video/ | 89 | 310 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/time-series-forecasting/ | 103 | 327 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/token-classification/ | 96 | 319 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/translation/ | 100 | 333 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/unconditional-image-generation/ | 92 | 316 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/video-classification/ | 89 | 310 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/video-text-to-text/ | 88 | 308 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/video-to-video/ | 91 | 307 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/visual-document-retrieval/ | 94 | 322 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/visual-question-answering/ | 99 | 316 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/voice-activity-detection/ | 99 | 319 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/zero-shot-classification/ | 94 | 321 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/zero-shot-image-classification/ | 96 | 321 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /tasks/zero-shot-object-detection/ | 94 | 320 | Unscored exercise → task-specific pipeline, metric, failure cases and alternatives |
| /training/architecture-selection/ | 92 | 322 | Brief sketch → Estimate a decoder before allocating weights and When to change the formula |
| /training/checkpoint-recovery/ | 100 | 346 | Brief sketch → Define a consistent save boundary and Resume rehearsal |
| /training/dataset-preparation/ | 97 | 344 | Brief sketch → Keep provenance through every transformation and Audit the actual training distribution |
| /training/distributed-training/ | 99 | 333 | Brief sketch → Choose which state to split and Check the arithmetic |
| /training/gradient-accumulation/ | 92 | 314 | Brief sketch → Derive the weighting and Try it locally |
| /training/ | 19 | 219 | Bare list → section orientation and selection guidance |
| /training/pretraining/ | 96 | 362 | Brief sketch → Trace the training signal and Follow the tiny decoder experiment |
| /workshop/ | 643 | 1290 | Missing grading step → executable evaluation helper |
