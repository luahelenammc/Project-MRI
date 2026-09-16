# Public demo outputs

These files are a checked-in, public-safe sample of the deterministic synthetic demo:

- `scan.json` — machine-readable scan result, with filesystem modification times normalized to `null` so the sample remains portable;
- `report.md` — the corresponding human-readable evidence report.

Regenerate both from the repository root with:

```bash
python -m mri demo --output examples/demo
```

The generated output may include the local fixture path and current filesystem metadata. The checked-in JSON intentionally preserves the scan structure while omitting environment-specific modification times.
