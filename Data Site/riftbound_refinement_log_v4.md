# Riftbound Refinement Log v4

Generated at: 2026-03-12T18:51:18Z

## Multi-pass enrichment summary
### Pass 1 - schema_audit
- Improvements:
  - profiled field coverage across all guide files
  - measured non-null density for top-level fields
  - identified legacy sidecar .json.txt files outside canonical dataset
- Unresolved gaps:
  - no official card-level records present in local dataset
  - set/expansion metadata absent
  - FAQ/errata entities missing as structured records
- Next focus: build additive canonical entity model without deleting legacy data

### Pass 2 - fill_obvious_missing_structure
- Improvements:
  - created normalized entities: legends, champions, domains, keywords, mechanics, cards, sets
  - added governance fields (confidence_score, review_status, last_verified_at, canonical_id)
- Unresolved gaps:
  - cards/sets remain placeholders pending official card gallery access
- Next focus: normalization and canonical IDs

### Pass 3 - normalize_terminology
- Improvements:
  - standardized legend names and affinity capitalization
  - created normalized slug identifiers for joins and query indexing
- Unresolved gaps:
  - legacy folder casing/punctuation inconsistencies kept for compatibility
- Next focus: duplicate and alias resolution

### Pass 4 - deduplicate_aliases
- Improvements:
  - detected near-duplicate aliases via canonical slug
  - recorded alias merge mapping without deleting source records
- Unresolved gaps:
  - some legacy .txt sidecars may include stale snapshots
- Next focus: entity relationships

### Pass 5 - relationship_enrichment
- Improvements:
  - linked legends to champions and affinity domain pairs
  - added champion-to-legend and legend-to-domain relation tables
- Unresolved gaps:
  - card-to-legend links blocked by missing official card list
- Next focus: derived analytics tags

### Pass 6 - derived_metadata
- Improvements:
  - generated inferred playstyle tags from affinity pairs
  - computed data quality score per legend record
- Unresolved gaps:
  - strategy tags are inferred and require later competitive validation
- Next focus: re-audit remaining gaps

### Pass 7 - gap_reaudit
- Improvements:
  - produced explicit unresolved-items backlog
  - flagged uncertain entities with pending_official_verification
- Unresolved gaps:
  - external verification still blocked by network proxy 403
- Next focus: final governance and validation rulepack

### Pass 8 - governance_and_rulepack
- Improvements:
  - added canonical field list and normalized schema recommendation
  - added data drift validation rule shortlist
- Unresolved gaps:
  - none automatable without new reliable sources
- Next focus: manual review + ingestion automation

## Duplicate / near-duplicate merge log
- `draven` <= Draven, draven
- `ezreal` <= Ezreal, ezreal
- `irelia` <= Irelia, irelia
- `jax` <= Jax, jax
- `kai-sa` <= Kai'Sa, kai'sa
- `lucian` <= Lucian, lucian
- `lux` <= Lux, lux
- `master-yi` <= Master Yi, master yi
- `ornn` <= Ornn, ornn
- `rek-sai` <= Rek'Sai, Rek'sai
- `renata-glasc` <= Renata Glasc, renata glasc
- `sett` <= Sett, sett
- `sivir` <= Sivir, sivir
