---
title: Seven calculations for local AI projects
---
These worksheets run entirely in your browser. Edit any value, change one variable at a time and reset each example independently. They make simplified engineering assumptions explicit. The examples use illustrative values, with no live hardware queries, network calls or saved form data.

## Will the model fit?

Start with the effective weight precision including scale metadata. For seven billion parameters at 4.25 bits, the stored weight payload is about 3.46 GiB. A conventional 32-layer decoder using eight cached heads, 128 entries per head and two bytes per entry uses another 1 GiB for one 8,192-token request. The two GiB allowance is a placeholder. Measure your runner's overhead before relying on the balance.

{{< experiment "memory" >}}

Change the request count to four. Weights remain shared but separate caches can consume four GiB. Then reduce tokens to 2,048. The cache returns to the original total because the product of length and concurrency is unchanged. This model misses prefix sharing, partially filled cache blocks, sliding windows and mixed layer types. See [KV cache](../../hardware/kv-cache/) for the full derivation.

## Why does sampling look deterministic?

{{< experiment "sample" >}}

Set the temperature to 0.2. The leading token becomes so dominant that a 90% nucleus needs only that token. Increase top-p to one and the other tokens reappear with very small probabilities. Raising temperature spreads mass across them. These are conditional probabilities for one step. A single choice changes the prefix and therefore the entire next distribution. [Run the selection algorithm in Python](../../tasks/text-generation/).

## How much of the training batch matters?

{{< experiment "training" >}}

In assistant-only training the question contributes computation even when only the answer contributes direct targets. If the typical answer becomes half as long, each step can deliver half as many targets while the machine stays equally busy. Record targets per second as well as total positions per second. A run measured on short examples may significantly overestimate long-context throughput. [Trace the gradient calculation](../../training/gradient-accumulation/).

## What does changing rank cost?

{{< experiment "rank" >}}

The fraction shown is relative to the projections you selected. A claim about the entire network needs a different denominator. Suppose each of 32 layers has one query projection of 4,096 × 4,096 and a smaller value projection of 4,096 × 1,024. With rank eight the two updates train 65,536 and 40,960 values per layer. Together they use 3,407,872 values across the model. Try both inputs separately with one projection per layer. [Read the LoRA derivation](../../post-training/lora/).

## Did the policy prefer the better answer more often?

{{< experiment "preference" >}}

Set both policy values equal to their corresponding references. The loss becomes about 0.693 regardless of the original preference margin. Now subtract five from both policy scores. Both completions are less probable under the policy, yet their relative margin stays the same. Pairwise loss alone cannot show whether the generator still produces good answers. Inspect actual responses and a separate general-quality set. [Study DPO](../../post-training/direct-preference-optimization/).

## Which errors cost the most?

{{< experiment "confusion" >}}

Under the default cost ratio, accepting four more false alarms in exchange for catching one more missed case reduces cost by one unit. To model that change, move four cases from true negatives to false positives and one from false negatives to true positives. The total number of cases stays fixed. Changing the costs does not itself change model predictions. Obtain new counts by rescoring saved outputs at each threshold. [Design an evaluation](../../evaluation/benchmark-design/).

## Could the team recover in time?

{{< experiment "recovery" >}}

For 100 decimal GB at a sustained 100 Mbps, transmission alone takes at least 2.22 hours. A four-hour service target cannot absorb a four-hour retrieval queue even if the network is instantaneous. Compare a small warm baseline against restoring the entire archive. Use your actual billing units and retrieval quotes. Some charges apply per request or have minimum durations. [Compare the measured file sets](../storage-plan/).

## Connections

[Hardware planning](../../hardware/) · [A CPU training experiment](../train-a-decoder/) · [Storage classes](../../preservation/s3-storage-classes/)
