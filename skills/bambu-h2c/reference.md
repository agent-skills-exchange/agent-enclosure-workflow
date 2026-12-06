# Native project and host boundary

Keep native project generation project-owned and recoverable, with exact source,
dependencies, qualified inputs and tests. The original builders include private
artwork and project data; they are not bundled or advertised as portable tools.

For a generated multicolour native Bambu project, verify the production-extension
root, unique external mesh/object IDs, relationships/content types, per-object
1-based project filament IDs, project colours/process/nozzle/filament map,
plate filament list/bed/bounds/first-extruder data and required cut/sequence data.
Preserve common transforms for aligned parts. Check the actual firmware/profile's
printable zones for each nozzle and their shared zone. Each nozzle's build region
requires verification; nominal whole-bed bounds are insufficient.

The donor H2C path pinned the nozzle through project settings and omitted embedded
machine presets because inherited machine settings could rematch Prepare to a
different nozzle. Embed qualified process and filament presets when required,
not the problematic machine preset. Retain fail-closed package/nozzle checks and
the qualified Studio export for comparison; fields alone do not prove the live
machine uses them. Inspect Prepare, Device and the resulting layer preview.

Optional printer connectors stay separately owned upstream implementations. The
consuming host must pin/review them, declare transitive dependencies and qualify
credentials, protocol/topic/model compatibility and least-privilege admission.
An old model-alias workaround or saved environment is not approval for another
printer or a new firmware. Do not silently use wildcard subscriptions or assume
omitted external-spool data means empty. Do not print secrets in diagnostics.

This skill supplies no secret-provisioning script, global MCP activation, account
binding or mode change. Host-specific installation/performance settings and saved
projects remain private. Report what is unknown rather than attempting an
unrequested connection or claiming a remembered setup is current.
