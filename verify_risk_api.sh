#!/usr/bin/env bash
set -e

echo "1. Checking loaded YAML profiles on Python Control Plane..."
curl -s http://127.0.0 | python3 -m json.tool

echo -e "\n2. Evaluating Bank Collateral / Karst Subsidence via Next.js Edge + Prisma..."
curl -s -X POST http://127.0.0 \
  -H "Content-Type: application/json" \
  -d '{
    "entity_id": "BANK-CRE-902",
    "profile_id": "sowega_regional_overlay",
    "sub_sector": "bank_cre",
    "spatial_telemetry": {
      "flint_river_stage_ft": 21.0,
      "floridan_aquifer_drawdown_pct": 68.0,
      "rainfall_24h_inches": 3.1
    }
  }' | python3 -m json.tool
