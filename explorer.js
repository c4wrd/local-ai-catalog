const el = (id) => document.getElementById(id),
  val = (id) => el(id).value;
const [models, inventory, tasks, bundles] = await Promise.all(
  ["models", "inventory", "tasks", "bundles"].map(async (name) => {
    const response = await fetch("../files/" + name + ".json");
    if (!response.ok) throw Error(name);
    return response.json();
  }),
).catch((error) => {
  el("status").textContent =
    "Cannot read snapshot. Serve the site over local HTTP.";
  throw error;
});
const node = (type, text, parent) => {
  const n = document.createElement(type);
  n.textContent = text;
  parent.append(n);
  return n;
};
const link = (parent, label, url) => {
  node("a", label, parent).href = url;
};
const facets = ["priority", "license", "access", "quant", "format"];
for (const k of facets) {
  const values = models.flatMap((m) => m[k].split(", "));
  for (const v of [...new Set(values)].sort()) el(k).add(new Option(v, v));
}
for (const [k, t] of Object.entries(tasks))
  el("task").add(new Option(t.label, k));
for (const g of new Set(Object.values(tasks).map((t) => t.subType)))
  el("group").add(new Option(g, g));
const url = new URLSearchParams(location.search);
el("task").value = url.get("task") || "";
el("query").value = url.get("model") || url.get("bundle") || "";
let page = 0;
const chosen = new Map();
const weight = (m) =>
  m.parameters ? (m.parameters * Number(val("bits"))) / 8 / 2 ** 30 : null;
const gb = (n) =>
  n == null ? "Unknown" : Number((n / 1e9).toPrecision(4)) + " GB";
const fits = (id, n) => !val(id) || (n != null && n <= Number(val(id)));
const priority = (m) =>
  ["P0", "P1", "P2", "P3", "Review", "Sample"].indexOf(m.priority);
const bySize = (a, b) => (a.bytes ?? Infinity) - (b.bytes ?? Infinity);
function render() {
  const sort = val("sort");
  const rows = models
    .filter(
      (m) =>
        m.id.toLowerCase().includes(val("query").toLowerCase().trim()) &&
        m.family.toLowerCase().includes(val("family").toLowerCase()) &&
        (!val("task") || Object.hasOwn(m.tasks, val("task"))) &&
        (!val("group") ||
          Object.keys(m.tasks).some(
            (k) => tasks[k].subType === val("group"),
          )) &&
        facets.every((k) => !val(k) || m[k].split(", ").includes(val(k))) &&
        fits("params", m.parameters ? m.parameters / 1e9 : null) &&
        fits("size", m.bytes == null ? null : m.bytes / 1e9) &&
        fits("memory", weight(m)),
    )
    .sort((a, b) => {
      if (sort === "priority")
        return priority(a) - priority(b) || b.downloads - a.downloads;
      if (sort === "created") return b.created.localeCompare(a.created);
      if (sort === "bytes") return bySize(a, b);
      if (sort === "parameters")
        return (a.parameters ?? Infinity) - (b.parameters ?? Infinity);
      return b[sort] - a[sort];
    });
  el("status").textContent = rows.length.toLocaleString() + " matches";
  el("results").replaceChildren();
  for (const m of rows.slice(page * 30, page * 30 + 30)) {
    const row = node("tr", "", el("results")),
      cell = (text) => node("td", text, row);
    const input = node("input", "", cell(""));
    input.type = "checkbox";
    input.setAttribute("aria-label", m.id);
    input.checked = chosen.has(m);
    input.onchange = () => {
      if (input.checked) select(m);
      else chosen.delete(m);
      plan();
    };
    const title = cell("");
    link(
      title,
      m.id,
      m.slug
        ? "../models/" + m.slug + "/"
        : "https://huggingface.co/" + m.id + "/tree/" + m.revision,
    );
    node("div", Object.keys(m.tasks).join(", "), title);
    node(
      "small",
      [m.library, m.created, m.format, m.access].join(" · "),
      title,
    );
    cell(m.priority);
    cell(m.downloads.toLocaleString());
    cell(m.parameters?.toLocaleString() || "—");
    cell(weight(m) ? weight(m).toPrecision(3) + " GiB" : "—");
    cell(gb(m.bytes));
    cell(m.license);
  }
  el("page").textContent =
    page + 1 + " / " + Math.max(1, Math.ceil(rows.length / 30));
  el("back").disabled = !page;
  el("next").disabled = (page + 1) * 30 >= rows.length;
}
function select(m, candidate = false) {
  const paths =
    candidate && bundles[m.id] ? new Set(bundles[m.id].paths) : null;
  chosen.set(
    m,
    new Set((inventory[m.id] || []).filter((f) => !paths || paths.has(f.path))),
  );
}
function summary() {
  let bytes = 0,
    unknown = 0;
  for (const [m, fs] of chosen) {
    if (!inventory[m.id]) unknown++;
    for (const f of fs)
      if (f.bytes == null) unknown++;
      else bytes += f.bytes;
  }
  el("total").textContent =
    chosen.size +
    " selected · " +
    gb(bytes) +
    " known · " +
    unknown +
    " unresolved sizes" +
    (bytes > Number(val("budget")) * 1e9 ? " · Over budget" : "");
  if (val("price"))
    el("total").textContent +=
      " · $" +
      ((bytes / 2 ** 30) * Number(val("price"))).toFixed(2) +
      " per month for known bytes before fees";
}
function plan() {
  summary();
  el("chosen").replaceChildren();
  for (const [m, fs] of chosen) {
    const d = node("details", "", el("chosen"));
    node(
      "summary",
      m.id + " · " + m.license + " · " + gb(m.bytes) + " full · " + m.format,
      d,
    );
    node(
      "p",
      m.note || "No inventory. Resolve files and size before purchase.",
      d,
    );
    const remove = node("button", "Remove", d);
    remove.onclick = () => {
      chosen.delete(m);
      plan();
      render();
    };
    if (!inventory[m.id]) continue;
    const profile = bundles[m.id];
    node("p", profile.note, d);
    const selected = node("p", "", d);
    function count() {
      const bytes = [...fs].reduce((n, f) => n + f.bytes, 0);
      selected.textContent =
        fs.size +
        " files · " +
        gb(bytes) +
        " selected · " +
        [...fs].filter((f) => !f.sha256).length +
        " missing hashes";
    }
    count();
    const actions = node("div", "", d);
    actions.className = "bar";
    const list = node("div", "", d);
    for (const [label, candidate] of [
      ["Use " + profile.label + " · " + gb(profile.bytes), true],
      ["Restore full tree", false],
    ]) {
      node("button", label, actions).onclick = () => {
        select(m, candidate);
        plan();
        const restored = el("chosen").children[[...chosen.keys()].indexOf(m)];
        restored.open = true;
        restored.querySelector("summary").focus();
      };
    }
    d.ontoggle = () => {
      if (!d.open || list.childElementCount) return;
      node(
        "p",
        "Include every required shard, tokenizer and configuration. Subsets are not dependency checked.",
        list,
      );
      for (const f of inventory[m.id]) {
        const label = node("label", "", list),
          check = node("input", "", label);
        check.type = "checkbox";
        check.checked = fs.has(f);
        check.onchange = () => {
          if (check.checked) fs.add(f);
          else fs.delete(f);
          count();
          summary();
        };
        label.append(" " + f.path + " · " + gb(f.bytes));
        node("br", "", list);
      }
    };
  }
}
el("export").onclick = () => {
  const data = Array.from(chosen, ([m, files]) => ({
    ...m,
    licenseReference: "https://huggingface.co/" + m.id + "/tree/" + m.revision,
    prefix: "models/" + m.id + "/" + m.revision + "/",
    selectedBytes: inventory[m.id]
      ? [...files].reduce((n, f) => n + f.bytes, 0)
      : null,
    files: inventory[m.id] ? [...files] : null,
  }));
  const a = document.createElement("a");
  a.href = URL.createObjectURL(
    new Blob(
      [
        JSON.stringify(
          { edition: "2026-12-16", requiresReview: true, models: data },
          null,
          2,
        ),
      ],
      { type: "application/json" },
    ),
  );
  a.download = "acquisition.json";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
};
function suggest(candidate, coreOnly = false) {
  chosen.clear();
  let available = Number(val("budget")) * 1e9;
  for (const m of models
    .slice()
    .sort(
      (a, b) =>
        priority(a) - priority(b) ||
        (candidate
          ? (bundles[a.id]?.bytes ?? Infinity) -
            (bundles[b.id]?.bytes ?? Infinity)
          : bySize(a, b)),
    )) {
    const size = candidate ? bundles[m.id]?.bytes : m.bytes;
    if (priority(m) < (coreOnly ? 1 : 4) && size && size <= available) {
      select(m, candidate);
      available -= size;
    }
  }
  el("comparison").open = true;
  plan();
  render();
}
el("suggest").onclick = () => suggest(false);
el("variants").onclick = () => suggest(true);
el("core").onclick = () => suggest(true, true);
el("budget").onchange = summary;
el("clear").onclick = () => {
  chosen.clear();
  plan();
  render();
};
el("reset").onclick = () => {
  document
    .querySelectorAll(".filters input,.filters select")
    .forEach((n) =>
      n.tagName === "SELECT" ? (n.selectedIndex = 0) : (n.value = ""),
    );
  page = 0;
  render();
};
document.querySelector(".filters").oninput = () => {
  page = 0;
  render();
};
el("back").onclick = () => {
  page--;
  render();
};
el("next").onclick = () => {
  page++;
  render();
};
const requested = models.find(
  (m) => m.id === url.get("bundle") && bundles[m.id],
);
if (requested) {
  select(requested, true);
  el("comparison").open = true;
}
plan();
if (requested) el("chosen").firstElementChild.open = true;
render();
el("price").oninput = summary;
