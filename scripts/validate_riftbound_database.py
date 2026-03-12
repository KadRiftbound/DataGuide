#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFINED = ROOT / "Data Site" / "riftbound_refined_database_v4.json"


def main() -> None:
    data = json.loads(REFINED.read_text(encoding="utf-8"))

    assert data["metadata"]["schema_version"] == "4.0"
    legends = data["cleaned_and_enriched_data_model"]["legends"]
    domains = data["cleaned_and_enriched_data_model"]["domains"]
    ldr = data["cleaned_and_enriched_data_model"]["legend_domain_relations"]

    assert len(legends) == 28, len(legends)
    legend_ids = {x["canonical_id"] for x in legends}
    assert len(legend_ids) == len(legends)

    domain_ids = {x["canonical_id"] for x in domains}
    expected_domains = {
        "domain:body",
        "domain:calm",
        "domain:chaos",
        "domain:fury",
        "domain:mind",
        "domain:order",
    }
    assert domain_ids == expected_domains, domain_ids

    for rel in ldr:
        assert rel["legend_id"] in legend_ids
        assert rel["domain_id"] in domain_ids

    for legend in legends:
        assert 0 <= legend["confidence_score"] <= 1
        assert 0 <= legend["data_quality"]["completeness_score"] <= 1
        assert legend["review_status"]

    print("validation-ok")


if __name__ == "__main__":
    main()
