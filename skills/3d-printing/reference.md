# Inventory, material and process notes

## Inventory contract

The host owns the canonical inventory and authorised updates after purchases,
depletion, user corrections or live observations. Keep physical slot, remaining
quantity when known, verification date and evidence source. A device report is
not a complete stock inventory. Preserve user-confirmed external-spool state
when a connector omits it; omission is not proof of empty. Record discrepancies
rather than forcing totals to agree. Convert device slot numbering only using
that printer's verified mapping, not a universal zero/one-based assumption.

The optional Python 3.11+ standard-library validator retains generic checks from
the original inventory adapter. It validates supplied data only, not stock,
freshness, printer state, nozzle compatibility or physical slot mapping.
It has no implicit path, network, credentials or record-writing capability.

```text
python3 scripts/validate_registry.py --input fixtures/registry.json --loaded-key examplePrinter
```

The [synthetic example](fixtures/registry.json) is not owned inventory. Input is
a UTF-8 JSON object: version is an integer at least2; updated is a nonempty date
label; owned is a nonempty list of unique named items with status boxed/open/
loaded/empty, boolean available, and positive integer quantity (default1).
inventorySummary has exact integer uniqueSkus/spoolCountKnown totals and the
explicitly selected loaded-state key, with ams entries and optional external
entry each referring by name to available stock marked loaded. Empty available
stock is contradictory. The selected key must exist; a typo cannot skip checks.
Optional projectColourMaps entries have unique nonempty ids and colours whose
ownedBest, if present, references an owned name. Duplicate JSON fields,
nonfinite constants and malformed types fail rather than silently defaulting.
Zero validation errors is not operational acceptance or permission to print.

The original private YAML adapter and its data remain unchanged. A consuming
host must separately qualify any YAML-to-JSON conversion, inventory semantics
and device evidence. This helper is not drop-in CLI compatibility or installation.

## Materials and detail

PLA is often suitable for early prototypes/display work but does not establish
heat/UV performance. PETG, TPU, ABS/ASA, PC/PA and reinforced grades have different
mechanical, thermal, moisture, enclosure and nozzle needs. Use actual supplier
data and qualified printer profiles, including ventilation and abrasive-nozzle
requirements; a generic material name is not a safety specification.
Matte and basic formulations can print differently. Select a faithful colour
when appearance is a requirement rather than silently substituting available stock.

Nozzle/layer suggestions are starting points, not qualified process settings.
Keep actual filament and bed profiles, material drying, cooling, motion and
support conditions with each trial. Coupon evidence is specific to those settings.
Actual sliced paths and physical tests remain required where the project calls
for them. A manifold mesh or attractive render cannot replace that evidence.
