# EShop generator prototype

The skill runs in Codex using a supplied spec packet. The example for POST /api/products uses the upstream API specification, FR-12 and FR-15 at commit `85af3ba875c88283615e22cb108f13e2fccaf0e9`. The extract and linter are deterministic and use Python standard library. A real Codex subagent performed semantic generation. See the original interaction in `../ai-audit/raw/INT-0006.output.md`.

```powershell
python agent-skill/scripts/contract.py extract .sut/api_specification.md .sut/README.md POST /api/products FR-12 FR-15 --out agent-skill/examples/product-contract.md
python agent-skill/scripts/contract.py validate agent-skill/examples/product-candidates.json --out agent-skill/examples/product-validation.json
```

The demo output is a small design sample. The full operational suite and its independent audit live in `cases/` and `design/`. The optional YouTube demonstration is not included.

[Independent five-candidate review](examples/product-review.md) records the demonstrated techniques and the limits of the JSON linter.
