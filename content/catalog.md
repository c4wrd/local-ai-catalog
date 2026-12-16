---
title: Model explorer
layout: explorer
---

## How to use the planner

1. Choose a task and search for a publisher. Use **Reset filters** to recover from an empty set. A numeric cap omits records whose matching measurement is unknown.
2. Select a few rows. A local record opens when a file inventory is available. Other repository links point to the pinned Hub revision and need a connection.
3. Expand **Compare selection**. A repository can include alternative formats or multiple precisions. Keep every shard of the chosen variant and all required configuration. Unchecking a file adjusts the known subtotal. The full-tree column stays unchanged.
4. Export the selection before leaving this page. Suggestions replace the current selection with a collection across the whole catalog. Budgets are ceilings and can yield the same choices at higher limits.

Expand a selected record to apply its example file set or restore all paths. In exported JSON, `bytes` describes the full repository and `selectedBytes` the selected paths. The exported JSON is a planning document. A null file list means the inventory was unavailable. An empty list means no paths were selected. Neither is a deployable copy. The planner never contacts S3. See [how to verify an export](../preservation/integrity-checks/) and [how to estimate storage costs](../preservation/s3-storage-classes/).
