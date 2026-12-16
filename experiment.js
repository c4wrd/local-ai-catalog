// Each entry holds visible units, defaults, constraints and a pure calculation.
// No remote evaluation or saved user data.
(() => {
  const GiB = 2 ** 30;
  const pretty = (n, d = 2) =>
    n.toLocaleString("en-US", { maximumFractionDigits: d });
  const percent = (v) => pretty(100 * v, 2) + "%";
  const memory = (n) => pretty(n, 3) + " GiB";
  const experiments = {
    memory: {
      title: "Inference memory",
      description:
        "Dense decoder weights and a conventional full KV cache. Budget runtime and device overhead separately.",
      inputs: [
        ["Parameters (billions)", 7, 0.001, 100000, 0.001],
        ["Effective weight bits", 4.25, 0.1, 64, 0.01],
        ["Layers", 32, 1, 1024],
        ["KV heads per layer", 8, 1, 512],
        ["Head width", 128, 1, 4096],
        ["Bytes per KV element", 2, 1, 8],
        ["Tokens per request", 8192, 1, 10000000],
        ["Simultaneous requests", 1, 1, 10000],
        ["Other allocations (GiB)", 2, 0, 100000, 0.1],
        ["Device budget (GiB)", 8, 0.1, 1000000, 0.1],
      ],
      run([
        b,
        bits,
        layers,
        heads,
        width,
        bytes,
        tokens,
        batch,
        other,
        budget,
      ]) {
        const weights = (b * 1e9 * bits) / 8 / GiB;
        const per = (2 * layers * heads * width * bytes) / GiB;
        const cache = per * tokens * batch;
        const used = weights + cache + other;
        const cap = Math.max(
          0,
          Math.floor((budget - weights - other) / per / batch),
        );
        return {
          rows: [
            ["Weights", memory(weights)],
            ["KV cache", memory(cache)],
            ["Total with other allocations", memory(used)],
            [
              used <= budget ? "Headroom" : "Shortfall",
              memory(Math.abs(budget - used)),
            ],
            ["Memory-only limit per request", pretty(cap) + " tokens"],
          ],
          bars: [
            ["Weights", weights],
            ["KV cache", cache],
            ["Other", other],
          ],
          base: Math.max(used, budget),
          note:
            "One more token per active request adds " +
            pretty(per * batch * 2 ** 20, 3) +
            " KiB. A context limit or kernel requirement can lower the usable maximum.",
        };
      },
    },
    sample: {
      title: "Choose the next token",
      description:
        "Four candidate tokens have raw logits 3, 2, 1 and 0. Temperature scales scores before top-p truncation.",
      inputs: [
        ["Temperature", 1, 0.01, 10, 0.01],
        ["Top-p", 0.9, 0.01, 1, 0.01],
      ],
      run([temperature, p]) {
        const weights = [0, 1, 2, 3].map((i) => Math.exp(-i / temperature));
        const total = weights.reduce((a, b) => a + b, 0);
        const probs = weights.map((w) => w / total);
        let mass = 0;
        const retained = probs.map((x) => {
          if (p < 1 && mass >= p) return 0;
          mass += x;
          return x;
        });
        const labels = ["river", "road", "path", "bridge"];
        return {
          rows: labels.map((l, i) => [
            l + " · before → after",
            percent(probs[i]) + " → " + percent(retained[i] / mass),
          ]),
          bars: labels.map((l, i) => [l, retained[i] / mass]),
          base: 1,
          note:
            pretty(retained.filter((x) => x > 0).length) +
            " candidates retained, covering " +
            percent(mass) +
            " of the initial distribution. The bar represents the final sampling probabilities.",
        };
      },
    },
    training: {
      title: "Budget an optimization run",
      description:
        "Equal-length padded blocks with a constant fraction of scored targets. Throughput covers all devices combined.",
      inputs: [
        ["Workers", 2, 1, 65536],
        ["Rows per worker", 4, 1, 100000],
        ["Tokens per row", 512, 1, 10000000],
        ["Accumulation steps", 8, 1, 100000],
        ["Scored targets (%)", 25, 0.01, 100, 0.01],
        ["Updates", 1000, 1, 10000000],
        ["Input positions per second", 4096, 0.01, 1e12, 0.01],
      ],
      run([workers, rows, length, steps, coverage, updates, speed]) {
        const batch = workers * rows * steps,
          positions = batch * length,
          targets = (coverage * positions) / 100;
        return {
          rows: [
            ["Rows per update", pretty(batch)],
            ["Input positions per update", pretty(positions)],
            ["Expected targets per update", pretty(targets)],
            ["Targets across run", pretty(targets * updates)],
            [
              "Compute time",
              pretty((positions * updates) / speed / 3600, 3) + " hours",
            ],
          ],
          bars: [
            ["Scored", targets],
            ["Unscored", positions - targets],
          ],
          base: positions,
          note: "Time excludes checkpoints, evaluation and setup. Ignored prompt positions still consume computation.",
        };
      },
    },
    rank: {
      title: "LoRA parameter budget",
      description:
        "Equal-sized independent projections. For grouped query and value projections with different output widths, calculate each group separately.",
      inputs: [
        ["Input width", 4096, 1, 1000000],
        ["Output width", 4096, 1, 1000000],
        ["Rank", 8, 1, 100000],
        ["Target layers", 32, 1, 2048],
        ["Projections per layer", 2, 1, 128],
        ["Bytes per parameter", 2, 1, 8],
      ],
      run([input, output, r, l, n, bytes]) {
        const base = input * output * l * n,
          adapter = (input + output) * r * l * n;
        return {
          rows: [
            ["Targeted base values", pretty(base)],
            ["Trainable adapter values", pretty(adapter)],
            ["Relative to targeted weights", percent(adapter / base)],
            [
              "Adapter payload",
              pretty((adapter * bytes) / 2 ** 20, 3) + " MiB",
            ],
          ],
          note:
            r > Math.min(input, output)
              ? "The requested rank exceeds the smaller matrix dimension. Extra directions cannot raise the matrix rank."
              : "This excludes optimizer state, activations, gradients and any trainable bias or embedding tensors.",
        };
      },
    },
    preference: {
      title: "DPO pair loss",
      description:
        "Enter summed completion log probabilities in natural-log units. More negative values indicate lower likelihood.",
      inputs: [
        ["Policy · chosen", -8, -100000, 0, 0.01],
        ["Policy · rejected", -7, -100000, 0, 0.01],
        ["Reference · chosen", -10, -100000, 0, 0.01],
        ["Reference · rejected", -8, -100000, 0, 0.01],
        ["Beta", 0.1, 0.001, 100, 0.001],
      ],
      run([a, b, c, d, beta]) {
        const margin = a - b - (c - d),
          z = beta * margin;
        const loss = Math.max(-z, 0) + Math.log1p(Math.exp(-Math.abs(z)));
        return {
          rows: [
            ["Policy margin", pretty(a - b)],
            ["Reference margin", pretty(c - d)],
            ["Change", pretty(margin)],
            ["Pair loss", pretty(loss, 5)],
            [
              "Loss slope versus policy margin",
              pretty(-beta / (1 + Math.exp(z)), 5),
            ],
          ],
          note:
            margin === 0
              ? "The relative odds match the reference. The loss is ln(2)."
              : margin > 0
                ? "The chosen answer has gained relative odds compared with the reference."
                : "The rejected answer has gained relative odds compared with the reference.",
        };
      },
    },
    confusion: {
      title: "Classification error costs",
      description:
        "Count decisions on a fixed evaluation set. Enter costs in the same units for both error types.",
      inputs: [
        ["True positives", 24, 0, 1e10],
        ["False positives", 6, 0, 1e10],
        ["False negatives", 8, 0, 1e10],
        ["True negatives", 62, 0, 1e10],
        ["Cost per false alarm", 1, 0, 1e9, 0.01],
        ["Cost per miss", 5, 0, 1e9, 0.01],
      ],
      run([tp, fp, fn, tn, a, b]) {
        const rate = (n, d) => (d ? percent(n / d) : "Undefined");
        return {
          rows: [
            ["Precision", rate(tp, tp + fp)],
            ["Recall", rate(tp, tp + fn)],
            ["F1", rate(2 * tp, 2 * tp + fp + fn)],
            ["Accuracy", rate(tp + tn, tp + tn + fp + fn)],
            ["Total error cost", pretty(fp * a + fn * b)],
          ],
          note: "Changing the decision threshold changes these counts. Compare two thresholds using the same cases.",
        };
      },
    },
    recovery: {
      title: "Estimate recovery time and cost",
      description:
        "Illustrative prices only. Replace them with a regional quote in USD per GiB. Network speed is sustained megabits per second.",
      inputs: [
        ["Archive size (decimal GB)", 100, 0.001, 1e8, 0.001],
        ["Download speed (Mbps)", 100, 0.01, 1e8, 0.01],
        ["Retrieval delay (hours)", 4, 0, 10000, 0.1],
        ["Setup and checks (hours)", 1, 0, 10000, 0.1],
        ["Storage per GiB-month", 0.004, 0, 1e5, 0.0001],
        ["Retrieval per GiB", 0.02, 0, 1e5, 0.0001],
        ["Transfer per GiB", 0.09, 0, 1e5, 0.0001],
        ["Full restores per year", 1, 0, 1e4],
      ],
      run([gb, mbps, delay, setup, stored, retrieval, egress, runs]) {
        const gib = (gb * 1e9) / GiB,
          transfer = (gb * 8000) / mbps / 3600;
        const annual = gib * stored * 12,
          one = gib * (retrieval + egress);
        return {
          rows: [
            ["Billable volume under these assumptions", memory(gib)],
            ["Transfer alone", pretty(transfer, 3) + " h"],
            ["Sequential recovery", pretty(delay + setup + transfer, 3) + " h"],
            ["One restore", "$" + pretty(one)],
            ["Storage plus annual restores", "$" + pretty(annual + runs * one)],
          ],
          bars: [
            ["Queue", delay],
            ["Transfer", transfer],
            ["Setup", setup],
          ],
          base: delay + transfer + setup,
          note: "Allow additional time for retries. Fees omit operations, replicas, temporary copies, minimums and taxes.",
        };
      },
    },
  };
  function add(parent, tag, label) {
    const node = document.createElement(tag);
    node.textContent = label;
    parent.append(node);
    return node;
  }
  for (const host of document.querySelectorAll("[data-experiment]")) {
    const spec = experiments[host.dataset.experiment];
    if (!spec) continue;
    add(host, "h3", spec.title);
    add(host, "p", spec.description);
    const grid = add(host, "div", "");
    grid.className = "controls";
    const controls = spec.inputs.map(([label, value, min, max, step = 1]) => {
      const input = add(add(grid, "label", label), "input", "");
      Object.assign(input, {
        type: "number",
        value,
        min,
        max,
        step,
        required: true,
      });
      input.addEventListener("input", draw);
      return input;
    });
    const button = add(host, "button", "Reset example");
    button.onclick = () => {
      controls.forEach((input, i) => (input.value = spec.inputs[i][1]));
      draw();
    };
    const results = add(host, "div", "");
    results.setAttribute("aria-live", "polite");
    function draw() {
      results.replaceChildren();
      const invalid = controls.findIndex((i) => !i.validity.valid);
      if (invalid !== -1) {
        const [label, , min, max, step = 1] = spec.inputs[invalid];
        add(
          results,
          "p",
          label +
            " needs a value from " +
            min +
            " to " +
            max +
            " in steps of " +
            step +
            ".",
        );
        return;
      }
      const { rows, bars, base, note } = spec.run(
        controls.map((i) => i.valueAsNumber),
      );
      const dl = add(results, "dl", "");
      for (const [term, amount] of rows) {
        add(dl, "dt", term);
        add(dl, "dd", amount);
      }
      if (bars) {
        const bar = add(results, "div", "");
        bar.className = "segments";
        bar.setAttribute("aria-hidden", "true");
        const legend = add(results, "div", "");
        legend.className = "legend";
        bars.forEach(([name, value]) => {
          const width = (100 * value) / base;
          add(bar, "span", "").style.width = width + "%";
          add(legend, "span", name + " " + pretty(width, 1) + "%");
        });
      }
      add(results, "p", note);
    }
    draw();
  }
})();
