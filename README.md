# Local AI Atlas

A frozen reference for running, training and preserving local models. Edition 01 covers December 16, 2026 UTC. The site includes 52 development articles, 52 task guides with runnable exercises, eight practical chapters, seven interactive calculators and 62 model records with candidate file sets.

## Read offline

Extract the site archive and run `python3 -m http.server 8000 --bind 127.0.0.1` in the directory containing index.html. Visit http://127.0.0.1:8000/ and press / for full-text search. Use Catalog to search repositories. Local HTTP is necessary for the search index and catalog data. External references require internet. The site ships without model weights.

## Build from source

Use Linux x86-64 with Python 3.11+, Node 22+, npm, curl, tar, zip, GNU Make and sha256sum.

- `make setup` installs locked Pagefind packages and verifies the Hugo 0.145.0 binary. Requires internet once.
- `make validate` regenerates pages, builds the search index and checks snapshot digests, metadata, file totals and links offline.
- `make serve` rebuilds and serves locally on port 8000.
- `make archive` creates dist/atlas.zip, dist/source.zip and SHA256SUMS. Keep both archives and verify with `sha256sum -c SHA256SUMS`. The site zip includes the data exports. The source zip contains original compressed API responses.
- To repeat browser checks, serve a directory containing a local-ai-catalog symlink to public/ on 127.0.0.1 port 8011 and run `python3 scripts/browser.py` with Playwright and system Chromium installed.

The Atlas workflow validates source pushes and pull requests. See the branch-based publishing notes below. No AWS credentials or Hub token are used.

## Edition policy

The build reads only snapshots/2026-12-16. To capture another UTC day run `make collect`. It refuses to overwrite an existing date. Check collection errors and inspect the manifest before adopting a new edition. Update the dated build path, category notes, editorial picks, display date and coverage assertions together in a new commit. Preserve the previous Git tag. Collection and publication are independent.

Hub model filters listed 52 categories while /api/tasks documented 47. Each filter supplied 100 ranked repositories. Ten additional selections overlap seven of those results. This is a sample of public metadata, not a complete mirror. All 5,203 records have pinned revisions. Only the 52 download leaders and ten additional choices have file trees. The remaining records export with null files. A Hub label can be inaccurate. Neither access flags nor license tags are legal advice.

To edit content, use content/ for original Markdown, scripts/tasks.txt for task explanations and exercises, and scripts/picks.tsv for selected models. Generated pages and exports are ignored. See content/examples.md for dependencies and exercises. Do not stage credentials, weights or private inventories.

## Storage planning

The five budgets are ceilings. Small curated collections may be identical at higher budgets. The planner starts from whole repositories including alternative formats. Expand a selection to omit files, preserving required shards and support assets. A subset is not checked for completeness. Size totals count each selected path separately. Review terms, external dependencies, access and SHA-256 coverage before acting on an export. No download or S3 operation is performed. All selection state lasts until navigation or reload.

## Knowledge base revision

Start with the standalone bigram lab at /start/, then use /glossary/ or /troubleshooting/ for quick lookup. The 184 original routes are accounted for in [the editorial review](review/pages.md). The frozen dataset is unchanged. Source materials for the expanded task pages are in scripts/task-labs.tsv and scripts/reference.py. Section introductions and recommended sequences live in data/paths.json. Model file details and example scripts are embedded in the built pages.

Use Python 3.11+ for validation. The browser test checks the rendered routes at mobile width with external network requests blocked. For a clean offline build after setup, keep the Hugo binary and installed Pagefind packages. The published deployment uses the root of the gh-pages branch. The original workflow's manual Pages job assumes a GitHub Actions publishing source, so publishing to the current branch-based configuration requires updating gh-pages with the contents of public/ and a .nojekyll marker.

## Hands-on material

Open /practicals/ for a first checkpoint transfer, decoder training, retrieval, signal processing, diffusion and storage drills. The CPU decoder uses PyTorch. Its five example runs are recorded in examples/runs. The 52 task cases in examples/cases run with standard Python. Use /exercises/ to browse them by modality. scripts/profiles.txt supplies model-specific acceptance tests and scripts/bundles.py defines candidate files. These are planning suggestions pending real installation tests.

Run python3 scripts/browser.py against the built site served at http://127.0.0.1:8011/local-ai-catalog/ with Playwright and Chromium installed for optional browser checks.

## Language model probes

Open /language/model-examples/ or run `python examples/probe.py 16` for an offline request preview. examples/probes.json contains all 100 ranked text-generation cases. Use --cpu only for compatible small local native checkpoints and --port only with an already running loopback server. The examples specify evaluation targets, not measured checkpoint results.
