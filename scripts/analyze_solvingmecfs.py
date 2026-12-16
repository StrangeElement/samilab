#!/usr/bin/env python3
"""
Read-only corpus analyzer for the Solving ME/CFS open data snapshot.

Reads the 19 JSON files under `data/solvingmecfs.org/` (never modifies any
files) and computes exact, reproducible statistics for SAMI's Scientific
Library Information Architecture (`docs/ia-library.md`).

Copyright guardrail: NEVER prints, logs, or serializes any copyrighted
publisher `abstract` text from `github/lit/library.json`. Only non-empty
boolean presence counts are reported.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from typing import Any


EXPECTED_FILES: tuple[str, ...] = (
    "atlas-data.json",
    "catalogue.json",
    "cohorts-severity.json",
    "library-data.json",
    "orgs-data.json",
    "research-data.json",
    "trials-data.json",
    "github/kb/cohorts.json",
    "github/lit/library.json",
    "github/site-src/data/funding.json",
    "github/site-src/data/graph.json",
    "github/site-src/data/project-counts.json",
    "github/site-src/data/projects.json",
    "github/site-src/data/treatments.json",
    "github/site-src/data/trials-live.json",
    "github/site-src/data/trials-watch.json",
    "github/site-src/data/trials.json",
    "github/treatme/map.json",
    "github/treatme/treatme.json",
)

NCT_RE = re.compile(r"^NCT\d{8}$")
ISRCTN_RE = re.compile(r"^ISRCTN\d{8}$", re.IGNORECASE)
EUCTR_RE = re.compile(r"^(?:20\d{2}-\d{6}-\d{2}(?:-[A-Z]{2})?|EUCTR\S+)$", re.IGNORECASE)
CTIS_RE = re.compile(r"^(?:20\d{2}-5\d{5}-\d{2}-\d{2}|EUCT\S+)$", re.IGNORECASE)
ACTRN_RE = re.compile(r"^ACTRN\d{14}$", re.IGNORECASE)
CHICTR_RE = re.compile(r"^ChiCTR[-A-Z0-9]+$", re.IGNORECASE)
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>]+", re.IGNORECASE)
PMCID_RE = re.compile(r"^PMC\d+$", re.IGNORECASE)
PMID_RE = re.compile(r"^\d{5,9}$")


def pct(part: int, total: int) -> float:
    return round((part / total) * 100.0, 2) if total else 0.0


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def summarize_record_count(rel_path: str, data: Any) -> str:
    if isinstance(data, list):
        return f"{len(data):,} records"
    if not isinstance(data, dict):
        return "scalar"
    if rel_path == "atlas-data.json":
        domains = data.get("domains", [])
        findings = sum(len(d.get("findings", [])) for d in domains)
        hyps = len(data.get("hypotheses", []))
        return f"{len(domains)} domains, {findings} findings, {hyps} hypotheses"
    if rel_path == "cohorts-severity.json":
        return f"{len(data.get('cohorts', []))} cohorts, {len(data.get('naive_totals_by_basis', {}))} naive_totals"
    if rel_path == "github/site-src/data/funding.json":
        return f"{len(data.get('calls', []))} calls"
    if rel_path == "github/site-src/data/graph.json":
        return (
            f"{len(data.get('steps', []))} steps, "
            f"{len(data.get('edges', []))} edges, "
            f"{len(data.get('constraints', []))} constraints, "
            f"{len(data.get('questions', []))} questions, "
            f"{len(data.get('experiments', []))} experiments"
        )
    if rel_path == "github/site-src/data/project-counts.json":
        return f"{len(data)} topics"
    if rel_path == "github/site-src/data/projects.json":
        return f"{len(data.get('projects', [])):,} projects"
    if rel_path == "github/site-src/data/treatments.json":
        return f"{len(data.get('groups', []))} groups, {len(data.get('treatments', []))} treatments"
    if rel_path == "github/site-src/data/trials-live.json":
        return f"{len(data.get('trials', {}))} active trials"
    if rel_path == "github/site-src/data/trials-watch.json":
        return f"{len(data.get('watch', {}))} watched trials, {len(data.get('promising', []))} tiers"
    if rel_path == "github/site-src/data/trials.json":
        return f"{len(data.get('trials', [])):,} trials"
    if rel_path == "github/treatme/map.json":
        mappings = sum(1 for k in data if k != "_about")
        return f"{mappings} mappings (+ _about metadata)"
    if rel_path == "github/treatme/treatme.json":
        return f"{len(data.get('rows', {}))} rows"
    return f"{len(data)} top-level keys"


def classify_trial_id(raw_id: str) -> str:
    val = (raw_id or "").strip()
    if not val:
        return "empty"
    if NCT_RE.match(val):
        return "NCT"
    if ISRCTN_RE.match(val):
        return "ISRCTN"
    if CTIS_RE.match(val):
        return "EU_CTIS"
    if EUCTR_RE.match(val):
        return "EUCTR"
    if ACTRN_RE.match(val):
        return "ACTRN"
    if CHICTR_RE.match(val):
        return "ChiCTR"
    if val.upper().startswith("PMID:"):
        return "PMID_fallback"
    if val.upper().startswith("DOI:") or val.startswith("10."):
        return "DOI_fallback"
    if val.upper().startswith("DRKS"):
        return "DRKS"
    if val.upper().startswith("JPRN") or val.upper().startswith("UMIN"):
        return "UMIN_JPRN"
    if val.upper().startswith("IRCT"):
        return "IRCT"
    if val.upper().startswith("NL") or val.upper().startswith("NTR"):
        return "NTR_NL"
    if val.upper().startswith("KCT"):
        return "KCT"
    if val.upper().startswith("TCTR"):
        return "TCTR"
    if val.upper().startswith("SLCTR"):
        return "SLCTR"
    if val.upper().startswith("PACTR"):
        return "PACTR"
    if val.upper().startswith("REBEC") or val.upper().startswith("RBR-"):
        return "ReBEC"
    return "other_or_internal"


def extract_doi(val: str | None) -> str | None:
    if not val:
        return None
    m = DOI_RE.search(str(val).strip())
    if not m:
        return None
    return m.group(0).rstrip(".,;)").lower()


def analyze_inventory(data_dir: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    discovered = sorted(
        str(p.relative_to(data_dir)).replace("\\", "/")
        for p in data_dir.rglob("*.json")
    )
    missing = [f for f in EXPECTED_FILES if f not in discovered]
    unexpected = [f for f in discovered if f not in EXPECTED_FILES]

    loaded: dict[str, Any] = {}
    files_info: list[dict[str, Any]] = []
    total_bytes = 0

    for rel in EXPECTED_FILES:
        path = data_dir / rel
        if not path.exists():
            continue
        size = path.stat().st_size
        total_bytes += size
        parsed = load_json(path)
        loaded[rel] = parsed
        top_type = (
            "array"
            if isinstance(parsed, list)
            else "object"
            if isinstance(parsed, dict)
            else type(parsed).__name__
        )
        files_info.append(
            {
                "file": rel,
                "bytes": size,
                "top_level_type": top_type,
                "summary": summarize_record_count(rel, parsed),
            }
        )

    inventory = {
        "expected_count": len(EXPECTED_FILES),
        "discovered_count": len(discovered),
        "missing_files": missing,
        "unexpected_files": unexpected,
        "total_bytes": total_bytes,
        "total_mib": round(total_bytes / (1024 * 1024), 2),
        "files": files_info,
    }
    return inventory, loaded


def analyze_cohorts(loaded: dict[str, Any]) -> dict[str, Any]:
    cohorts = loaded["github/kb/cohorts.json"]
    sev = loaded["cohorts-severity.json"]

    total = len(cohorts)
    curation_counts = Counter(c.get("curation_level") or "missing" for c in cohorts)
    pop_counts = Counter(c.get("population") or "missing" for c in cohorts)
    basis_counts = Counter(c.get("severity_basis_type") or "missing" for c in cohorts)

    overlap_populated = [c for c in cohorts if str(c.get("overlap_group") or "").strip()]
    overlap_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for c in overlap_populated:
        overlap_groups[str(c["overlap_group"]).strip()].append(c)

    multi_member_groups = {g: members for g, members in overlap_groups.items() if len(members) > 1}

    n_cases_present = sum(1 for c in cohorts if isinstance(c.get("n_cases"), int) and c["n_cases"] > 0)
    n_controls_present = sum(1 for c in cohorts if isinstance(c.get("n_controls"), int) and c["n_controls"] > 0)
    naive_cases_sum = sum(c["n_cases"] for c in cohorts if isinstance(c.get("n_cases"), int) and c["n_cases"] > 0)

    # Conservative group-max cases across overlap groups (non-grouped cohorts counted once)
    dedup_max_cases = sum(
        c["n_cases"]
        for c in cohorts
        if not str(c.get("overlap_group") or "").strip()
        and isinstance(c.get("n_cases"), int)
        and c["n_cases"] > 0
    )
    for members in overlap_groups.values():
        group_cases = [m["n_cases"] for m in members if isinstance(m.get("n_cases"), int) and m["n_cases"] > 0]
        if group_cases:
            dedup_max_cases += max(group_cases)

    severity_cols = ("n_mild", "n_moderate", "n_severe", "n_very_severe", "n_housebound", "n_bedbound")
    any_severity_bucket = sum(
        1 for c in cohorts if any(isinstance(c.get(col), int) for col in severity_cols)
    )
    all_severity_4_core = sum(
        1 for c in cohorts if all(isinstance(c.get(col), int) for col in ("n_mild", "n_moderate", "n_severe", "n_very_severe"))
    )
    includes_severe_counts = Counter(str(c.get("includes_severe")) for c in cohorts)

    pmids_present = sum(1 for c in cohorts if c.get("pmids"))
    dois_present = sum(1 for c in cohorts if c.get("dois"))
    dataset_ids_present = sum(1 for c in cohorts if c.get("dataset_ids"))

    url_check_entries = 0
    url_check_status = Counter()
    cohorts_with_url_checks = 0
    for c in cohorts:
        checks = c.get("source_url_checks") or []
        if checks:
            cohorts_with_url_checks += 1
        for entry in checks:
            url_check_entries += 1
            s = str(entry)
            if "=> ok" in s:
                url_check_status["ok"] += 1
            elif "=> blocked" in s:
                url_check_status["blocked"] += 1
            elif "=> PubMed" in s:
                url_check_status["pubmed_resolved"] += 1
            else:
                url_check_status["other"] += 1

    kb_ids = {c.get("cohort_id") for c in cohorts if c.get("cohort_id")}
    sev_cohorts = sev.get("cohorts", [])
    sev_ids = {c.get("id") for c in sev_cohorts if c.get("id")}

    return {
        "total_cohorts": total,
        "curation_level": dict(curation_counts),
        "population": dict(pop_counts),
        "overlap_group": {
            "populated_cohorts": len(overlap_populated),
            "populated_pct": pct(len(overlap_populated), total),
            "unique_groups": len(overlap_groups),
            "multi_member_groups": len(multi_member_groups),
            "cohorts_in_multi_member_groups": sum(len(v) for v in multi_member_groups.values()),
            "top_overlap_groups": sorted(
                ((g, len(m)) for g, m in multi_member_groups.items()),
                key=lambda x: (-x[1], x[0]),
            )[:10],
            "naive_n_cases_sum": naive_cases_sum,
            "dedup_group_max_n_cases": dedup_max_cases,
            "naive_inflation_cases": naive_cases_sum - dedup_max_cases,
            "naive_inflation_pct": pct(naive_cases_sum - dedup_max_cases, dedup_max_cases),
        },
        "sample_size_presence": {
            "n_cases_gt_0": n_cases_present,
            "n_controls_gt_0": n_controls_present,
        },
        "severity": {
            "any_severity_bucket_count": any_severity_bucket,
            "any_severity_bucket_pct": pct(any_severity_bucket, total),
            "all_4_core_buckets_count": all_severity_4_core,
            "includes_severe": dict(includes_severe_counts),
            "severity_basis_type": dict(basis_counts),
        },
        "linkage": {
            "pmids_populated": pmids_present,
            "dois_populated": dois_present,
            "dataset_ids_populated": dataset_ids_present,
        },
        "source_url_checks": {
            "cohorts_with_checks": cohorts_with_url_checks,
            "total_check_entries": url_check_entries,
            "status_breakdown": dict(url_check_status),
        },
        "cohorts_severity_crosscheck": {
            "cohorts_severity_count": len(sev_cohorts),
            "matched_in_kb_cohorts": len(sev_ids & kb_ids),
            "missing_from_kb_cohorts": sorted(sev_ids - kb_ids),
            "naive_totals_by_basis": sev.get("naive_totals_by_basis", {}),
        },
    }


def analyze_trials(loaded: dict[str, Any]) -> dict[str, Any]:
    trials_min = loaded["trials-data.json"]
    trials_full_obj = loaded["github/site-src/data/trials.json"]
    trials_full = trials_full_obj["trials"]
    trials_live = loaded["github/site-src/data/trials-live.json"].get("trials", {})
    trials_watch = loaded["github/site-src/data/trials-watch.json"].get("watch", {})

    total_min = len(trials_min)
    total_full = len(trials_full)

    result_counts = Counter(t.get("r") or "missing" for t in trials_min)
    unreported = [t for t in trials_min if t.get("r") == "unreported-after-completion"]
    unreported_by_pop = Counter(t.get("p") or "missing" for t in unreported)
    unreported_by_blinded = Counter("blinded" if t.get("b") == 1 else "unblinded" for t in unreported)
    unreported_by_verified = Counter("verified" if t.get("v") == 1 else "unverified" for t in unreported)

    verified_counts = Counter("verified_1" if t.get("v") == 1 else "unverified_0" for t in trials_min)
    blinded_counts = Counter("blinded_1" if t.get("b") == 1 else "unblinded_0" for t in trials_min)
    pop_counts = Counter(t.get("p") or "missing" for t in trials_min)
    design_counts = Counter(t.get("d") or "missing" for t in trials_min)

    # Year mixed-type anomalies
    year_int = sum(1 for t in trials_min if isinstance(t.get("y"), int))
    year_empty_str = sum(1 for t in trials_min if t.get("y") == "")
    year_other = total_min - year_int - year_empty_str
    years_valid = [t["y"] for t in trials_min if isinstance(t.get("y"), int)]

    model_steps_populated = sum(1 for t in trials_min if t.get("st"))

    # Full trials.json fields
    severity_included_counts = Counter(t.get("severity_included") or "missing" for t in trials_full)
    has_results_posted_counts = Counter(str(t.get("has_results_posted")) for t in trials_full)
    registry_counts = Counter(t.get("registry") or "missing" for t in trials_full)

    # Registry ID quality & duplicates
    min_primary_ids = [str(t.get("i") or "").strip() for t in trials_min]
    full_primary_ids = [str(t.get("id") or "").strip() for t in trials_full]

    id_class_counts = Counter(classify_trial_id(pid) for pid in full_primary_ids)
    nct_valid_count = id_class_counts["NCT"]

    min_dups = {k: v for k, v in Counter(min_primary_ids).items() if v > 1}
    full_dups = {k: v for k, v in Counter(full_primary_ids).items() if v > 1}

    all_ids_populated = sum(1 for t in trials_full if isinstance(t.get("all_ids"), list) and len(t["all_ids"]) > 0)
    all_ids_multi = sum(1 for t in trials_full if isinstance(t.get("all_ids"), list) and len(t["all_ids"]) > 1)
    all_ids_with_nct = sum(
        1
        for t in trials_full
        if any(NCT_RE.match(str(x).strip()) for x in (t.get("all_ids") or []))
    )

    doi_in_trials = sum(1 for t in trials_full if extract_doi(t.get("doi")))
    pmid_in_trials = sum(1 for t in trials_full if str(t.get("pmid") or "").strip())

    full_id_set = set(full_primary_ids)
    all_alias_set = {
        str(x).strip()
        for t in trials_full
        for x in (t.get("all_ids") or [])
        if str(x).strip()
    }
    live_keys = set(trials_live.keys())
    watch_keys = set(trials_watch.keys())

    return {
        "trials_data_count": total_min,
        "trials_full_count": total_full,
        "min_vs_full_id_exact_match": set(min_primary_ids) == full_id_set,
        "result_distribution": dict(result_counts.most_common()),
        "unreported_after_completion": {
            "count": len(unreported),
            "pct": pct(len(unreported), total_min),
            "by_population": dict(unreported_by_pop),
            "by_blinded": dict(unreported_by_blinded),
            "by_verified": dict(unreported_by_verified),
        },
        "population": dict(pop_counts),
        "design": dict(design_counts.most_common()),
        "verified": dict(verified_counts),
        "blinded": dict(blinded_counts),
        "severity_included": dict(severity_included_counts),
        "has_results_posted": dict(has_results_posted_counts),
        "model_steps_populated": model_steps_populated,
        "model_steps_populated_pct": pct(model_steps_populated, total_min),
        "year_anomalies": {
            "int_count": year_int,
            "empty_string_count": year_empty_str,
            "other_count": year_other,
            "min_year": min(years_valid) if years_valid else None,
            "max_year": max(years_valid) if years_valid else None,
        },
        "registry_id_quality": {
            "declared_registry_field": dict(registry_counts.most_common()),
            "primary_id_classification": dict(id_class_counts.most_common()),
            "valid_nct_primary_count": nct_valid_count,
            "valid_nct_primary_pct": pct(nct_valid_count, total_full),
            "non_nct_primary_count": total_full - nct_valid_count,
            "all_ids_populated_count": all_ids_populated,
            "all_ids_multi_id_count": all_ids_multi,
            "all_ids_multi_id_pct": pct(all_ids_multi, total_full),
            "all_ids_any_nct_count": all_ids_with_nct,
            "duplicate_primary_ids_min": min_dups,
            "duplicate_primary_ids_full": full_dups,
            "doi_populated": doi_in_trials,
            "pmid_populated": pmid_in_trials,
        },
        "live_and_watch_overlap": {
            "trials_live_count": len(live_keys),
            "trials_live_matched_primary": len(live_keys & full_id_set),
            "trials_live_matched_all_ids": len(live_keys & all_alias_set),
            "trials_watch_count": len(watch_keys),
            "trials_watch_matched_primary": len(watch_keys & full_id_set),
            "trials_watch_matched_all_ids": len(watch_keys & all_alias_set),
        },
    }


def analyze_literature(loaded: dict[str, Any]) -> dict[str, Any]:
    lib_min = loaded["library-data.json"]
    lit_full = loaded["github/lit/library.json"]

    total_min = len(lib_min)
    total_lit = len(lit_full)

    # Screening & metadata in library-data.json
    screened_1 = sum(1 for r in lib_min if r.get("sc") == 1)
    checked_1 = sum(1 for r in lib_min if r.get("c") == 1)
    preprint_1 = sum(1 for r in lib_min if r.get("pp") == 1)
    rv_counts = Counter(r.get("rv") or "(unscreened)" for r in lib_min)
    r_counts = Counter(r.get("r") or "(unscreened)" for r in lib_min)
    im_counts = Counter(str(r.get("im")) for r in lib_min)
    pop_counts = Counter(r.get("p") or "missing" for r in lib_min)
    kind_counts = Counter(r.get("k") or "missing" for r in lib_min)

    n_populated = sum(1 for r in lib_min if str(r.get("n") or "").strip())
    ds_populated = sum(1 for r in lib_min if str(r.get("ds") or "").strip())
    nt_populated = sum(1 for r in lib_min if str(r.get("nt") or "").strip())
    f_populated = sum(1 for r in lib_min if str(r.get("f") or "").strip())

    # Identifier quality in library-data.json
    min_ids = [str(r.get("i") or "").strip() for r in lib_min]
    min_pmid_valid = sum(1 for val in min_ids if PMID_RE.match(val))
    min_ppr_id = sum(1 for val in min_ids if val.startswith("PPR"))
    min_doi_in_url = sum(1 for r in lib_min if extract_doi(r.get("u")))
    min_id_dups = {k: v for k, v in Counter(min_ids).items() if k and v > 1}

    # Unminified github/lit/library.json (STRICTLY NO abstract text emitted!)
    oa_true = sum(1 for r in lit_full if r.get("oa") is True)
    abstract_non_empty = sum(1 for r in lit_full if bool(str(r.get("abstract") or "").strip()))
    src_counts = Counter(r.get("src") or "missing" for r in lit_full)

    lit_pmid_present = 0
    lit_pmid_valid = 0
    lit_pmids: list[str] = []
    lit_doi_valid = 0
    lit_preprint_doi_valid = 0
    lit_dois: list[str] = []
    lit_pmcid_valid = 0

    for r in lit_full:
        pmid_val = str(r.get("pmid") or "").strip()
        if pmid_val:
            lit_pmid_present += 1
            if PMID_RE.match(pmid_val):
                lit_pmid_valid += 1
                lit_pmids.append(pmid_val)
        doi_val = extract_doi(r.get("doi"))
        if doi_val:
            lit_doi_valid += 1
            lit_dois.append(doi_val)
        if extract_doi(r.get("preprint_doi")):
            lit_preprint_doi_valid += 1
        pmcid_val = str(r.get("pmcid") or "").strip()
        if pmcid_val and PMCID_RE.match(pmcid_val):
            lit_pmcid_valid += 1

    lit_pmid_dups = {k: v for k, v in Counter(lit_pmids).items() if v > 1}
    lit_doi_dups = {k: v for k, v in Counter(lit_dois).items() if v > 1}

    min_id_set = set(min_ids)
    lit_id_set = {str(r.get("id") or "").strip() for r in lit_full if str(r.get("id") or "").strip()}
    shared_ids = len(min_id_set & lit_id_set)

    return {
        "library_data_count": total_min,
        "lit_library_count": total_lit,
        "count_delta_live_minus_github": total_min - total_lit,
        "shared_primary_ids": shared_ids,
        "live_only_ids": len(min_id_set - lit_id_set),
        "github_only_ids": len(lit_id_set - min_id_set),
        "open_access_lit": {
            "oa_true_count": oa_true,
            "oa_true_pct": pct(oa_true, total_lit),
        },
        "copyrighted_abstracts_lit": {
            "non_empty_abstract_count": abstract_non_empty,
            "non_empty_abstract_pct": pct(abstract_non_empty, total_lit),
            "note": "Counted via boolean presence only; zero abstract text ever emitted.",
        },
        "src_breakdown_lit": dict(src_counts.most_common()),
        "identifier_quality": {
            "library_data": {
                "valid_numeric_pmid_id": min_pmid_valid,
                "valid_numeric_pmid_pct": pct(min_pmid_valid, total_min),
                "ppr_prefix_id": min_ppr_id,
                "valid_doi_in_url": min_doi_in_url,
                "valid_doi_in_url_pct": pct(min_doi_in_url, total_min),
                "duplicate_primary_ids": len(min_id_dups),
            },
            "lit_library": {
                "pmid_present": lit_pmid_present,
                "pmid_valid_numeric": lit_pmid_valid,
                "pmid_valid_pct": pct(lit_pmid_valid, total_lit),
                "doi_valid": lit_doi_valid,
                "doi_valid_pct": pct(lit_doi_valid, total_lit),
                "preprint_doi_valid": lit_preprint_doi_valid,
                "pmcid_valid": lit_pmcid_valid,
                "pmcid_valid_pct": pct(lit_pmcid_valid, total_lit),
                "duplicate_pmid_count": len(lit_pmid_dups),
                "duplicate_doi_count": len(lit_doi_dups),
            },
        },
        "screening_coverage_live": {
            "screened_sc_1": screened_1,
            "screened_pct": pct(screened_1, total_min),
            "checked_core_c_1": checked_1,
            "preprint_pp_1": preprint_1,
            "population": dict(pop_counts),
            "kind": dict(kind_counts.most_common()),
            "relevance_rv": dict(rv_counts),
            "atlas_relation_r": dict(r_counts),
            "importance_im": dict(sorted(im_counts.items())),
            "sample_size_n_populated": n_populated,
            "design_ds_populated": ds_populated,
            "method_notes_nt_populated": nt_populated,
            "finding_summary_f_populated": f_populated,
        },
    }


def analyze_cross_file_links(loaded: dict[str, Any]) -> dict[str, Any]:
    atlas = loaded["atlas-data.json"]
    lib_min = loaded["library-data.json"]
    catalogue = loaded["catalogue.json"]
    cohorts_kb = loaded["github/kb/cohorts.json"]
    cohorts_sev = loaded["cohorts-severity.json"]["cohorts"]
    treatments_obj = loaded["github/site-src/data/treatments.json"]
    treatme_map = loaded["github/treatme/map.json"]
    treatme_rows = loaded["github/treatme/treatme.json"]["rows"]
    graph = loaded["github/site-src/data/graph.json"]
    trials_full = loaded["github/site-src/data/trials.json"]["trials"]
    trials_min = loaded["trials-data.json"]
    research = loaded["research-data.json"]

    # 1. library-data[].at -> atlas findings
    atlas_finding_ids = {
        f["id"]
        for d in atlas.get("domains", [])
        for f in d.get("findings", [])
        if f.get("id")
    }
    lib_with_at = sum(1 for r in lib_min if r.get("at"))
    lib_at_refs = [fid for r in lib_min for fid in (r.get("at") or [])]
    lib_at_valid = sum(1 for fid in lib_at_refs if fid in atlas_finding_ids)
    lib_at_orphan = sorted({fid for fid in lib_at_refs if fid not in atlas_finding_ids})

    # 2. atlas findings[].hypotheses -> hypotheses[].id
    hyp_ids = {h["id"] for h in atlas.get("hypotheses", []) if h.get("id")}
    atlas_hyp_refs = [
        hid
        for d in atlas.get("domains", [])
        for f in d.get("findings", [])
        for hid in (f.get("hypotheses") or [])
    ]
    atlas_hyp_valid = sum(1 for hid in atlas_hyp_refs if hid in hyp_ids)
    atlas_hyp_orphan = sorted({hid for hid in atlas_hyp_refs if hid not in hyp_ids})

    # 3. catalogue[].cohort_ids -> cohorts-severity / kb/cohorts
    kb_cohort_ids = {c.get("cohort_id") for c in cohorts_kb if c.get("cohort_id")}
    sev_cohort_ids = {c.get("id") for c in cohorts_sev if c.get("id")}
    cat_with_cohorts = sum(1 for c in catalogue if c.get("cohort_ids"))
    cat_cohort_refs = [cid for c in catalogue for cid in (c.get("cohort_ids") or [])]
    cat_in_kb = sum(1 for cid in cat_cohort_refs if cid in kb_cohort_ids)
    cat_in_sev = sum(1 for cid in cat_cohort_refs if cid in sev_cohort_ids)
    cat_missing_kb = sorted({cid for cid in cat_cohort_refs if cid not in kb_cohort_ids})
    cat_missing_sev = sorted({cid for cid in cat_cohort_refs if cid not in sev_cohort_ids})

    # 4. treatme/map.json (skipping _about) -> treatments.json & treatme.json
    treatment_ids = {t["id"] for t in treatments_obj.get("treatments", []) if t.get("id")}
    treatme_row_keys = set(treatme_rows.keys())
    map_entries = {k: v for k, v in treatme_map.items() if k != "_about"}
    map_keys_valid = sum(1 for k in map_entries if k in treatment_ids)
    map_keys_orphan = sorted(k for k in map_entries if k not in treatment_ids)
    map_row_refs = [row for rows in map_entries.values() for row in (rows or [])]
    map_rows_valid = sum(1 for row in map_row_refs if row in treatme_row_keys)
    map_rows_orphan = sorted({row for row in map_row_refs if row not in treatme_row_keys})

    # 5. graph.json steps 1..8 <-> trials.json model_steps & treatments.json links
    graph_steps = {s["n"] for s in graph.get("steps", []) if isinstance(s.get("n"), int)}
    trial_step_refs = [st for t in trials_full for st in (t.get("model_steps") or [])]
    trial_steps_valid = sum(1 for st in trial_step_refs if st in graph_steps)
    trial_steps_orphan = sorted({st for st in trial_step_refs if st not in graph_steps})

    tx_step_refs = [st for t in treatments_obj.get("treatments", []) for st in (t.get("links") or [])]
    tx_steps_valid = sum(1 for st in tx_step_refs if st in graph_steps)
    tx_steps_orphan = sorted({st for st in tx_step_refs if st not in graph_steps})

    graph_finding_refs = (
        [fid for s in graph.get("steps", []) for fid in (s.get("evidence") or [])]
        + [fid for s in graph.get("steps", []) for fid in (s.get("tension") or [])]
        + [fid for c in graph.get("constraints", []) for fid in (c.get("findings") or [])]
    )
    graph_findings_valid = sum(1 for fid in graph_finding_refs if fid in atlas_finding_ids)
    graph_findings_orphan = sorted({fid for fid in graph_finding_refs if fid not in atlas_finding_ids})

    # 6. research-data (src == Trials) <-> trials-data.json
    research_trials = [r for r in research if r.get("src") == "Trials"]
    trial_urls = {str(t.get("u") or "").strip().rstrip("/") for t in trials_min if t.get("u")}
    trial_ids = {str(t.get("i") or "").strip().upper() for t in trials_min if t.get("i")}
    trial_all_aliases = {
        str(x).strip().upper()
        for t in trials_full
        for x in (t.get("all_ids") or [])
        if str(x).strip()
    }

    res_url_matched = 0
    res_id_matched = 0
    res_either_matched = 0
    for r in research_trials:
        u = str(r.get("u") or "").strip().rstrip("/")
        u_match = u in trial_urls
        # Try extracting NCT/ISRCTN/CTIS tail from URL
        tail = u.split("/")[-1].upper() if u else ""
        id_match = (tail in trial_ids) or (tail in trial_all_aliases)
        if u_match:
            res_url_matched += 1
        if id_match:
            res_id_matched += 1
        if u_match or id_match:
            res_either_matched += 1

    return {
        "library_at_to_atlas_findings": {
            "papers_with_at": lib_with_at,
            "total_refs": len(lib_at_refs),
            "valid_refs": lib_at_valid,
            "orphan_refs_count": len(lib_at_orphan),
            "orphan_refs_sample": lib_at_orphan[:10],
        },
        "atlas_findings_to_hypotheses": {
            "total_hypotheses": len(hyp_ids),
            "total_refs": len(atlas_hyp_refs),
            "valid_refs": atlas_hyp_valid,
            "orphan_refs_count": len(atlas_hyp_orphan),
            "orphan_refs_sample": atlas_hyp_orphan[:10],
        },
        "catalogue_cohort_ids_to_cohorts": {
            "datasets_with_cohort_ids": cat_with_cohorts,
            "total_refs": len(cat_cohort_refs),
            "matched_in_kb_cohorts": cat_in_kb,
            "missing_in_kb_cohorts": cat_missing_kb,
            "matched_in_cohorts_severity": cat_in_sev,
            "missing_in_cohorts_severity_count": len(cat_missing_sev),
            "missing_in_cohorts_severity_sample": cat_missing_sev[:10],
        },
        "treatme_map": {
            "mapping_keys_excluding_about": len(map_entries),
            "valid_treatment_keys": map_keys_valid,
            "orphan_treatment_keys": map_keys_orphan,
            "total_treatme_row_refs": len(map_row_refs),
            "valid_treatme_row_refs": map_rows_valid,
            "orphan_treatme_row_refs": map_rows_orphan,
        },
        "graph_steps_and_findings": {
            "graph_steps_count": len(graph_steps),
            "trial_model_step_refs": len(trial_step_refs),
            "trial_model_step_valid": trial_steps_valid,
            "trial_model_step_orphan": trial_steps_orphan,
            "treatment_link_refs": len(tx_step_refs),
            "treatment_link_valid": tx_steps_valid,
            "treatment_link_orphan": tx_steps_orphan,
            "graph_finding_refs": len(graph_finding_refs),
            "graph_finding_valid": graph_findings_valid,
            "graph_finding_orphan": graph_findings_orphan,
        },
        "research_trials_to_trials_data": {
            "research_src_trials_count": len(research_trials),
            "trials_data_count": len(trials_min),
            "matched_by_url": res_url_matched,
            "matched_by_tail_id": res_id_matched,
            "matched_by_either": res_either_matched,
            "matched_pct_of_research_trials": pct(res_either_matched, len(research_trials)),
        },
    }


def render_markdown(report: dict[str, Any]) -> str:
    inv = report["inventory"]
    coh = report["cohorts"]
    tri = report["trials"]
    lit = report["literature"]
    lnk = report["cross_file_links"]

    lines: list[str] = []
    lines.append("# Solving ME/CFS Corpus Analysis (Verified Snapshot)")
    lines.append("")
    lines.append(f"- **Analyzed directory:** `{report['data_dir']}`")
    lines.append(f"- **Files verified:** {inv['discovered_count']}/{inv['expected_count']} JSON files ({inv['total_bytes']:,} bytes / {inv['total_mib']} MiB)")
    lines.append(f"- **Missing / unexpected files:** {len(inv['missing_files'])} missing, {len(inv['unexpected_files'])} unexpected")
    lines.append("")

    lines.append("## 1. 19-File Inventory")
    lines.append("")
    lines.append("| File | Top-Level Type | Size (bytes) | Record Summary |")
    lines.append("|---|---|---:|---|")
    for f in inv["files"]:
        lines.append(f"| `{f['file']}` | `{f['top_level_type']}` | {f['bytes']:,} | {f['summary']} |")
    lines.append("")

    lines.append("## 2. Cohorts Usability (`github/kb/cohorts.json` & `cohorts-severity.json`)")
    lines.append("")
    ov = coh["overlap_group"]
    sev = coh["severity"]
    lines.append(f"- **Total cohorts:** {coh['total_cohorts']} (`curated`: {coh['curation_level'].get('curated', 0)}, `atlas_stub`: {coh['curation_level'].get('atlas_stub', 0)})")
    lines.append(f"- **`overlap_group` populated:** {ov['populated_cohorts']}/{coh['total_cohorts']} ({ov['populated_pct']}%) across **{ov['unique_groups']} unique groups** ({ov['multi_member_groups']} multi-member groups spanning {ov['cohorts_in_multi_member_groups']} cohorts)")
    lines.append(f"- **Naive sample-size inflation risk:** naive sum of `n_cases` = **{ov['naive_n_cases_sum']:,}** vs. group-max deduplicated sum = **{ov['dedup_group_max_n_cases']:,}** (+{ov['naive_inflation_cases']:,} cases / +{ov['naive_inflation_pct']}% inflation if `overlap_group` is ignored)")
    lines.append(f"- **Severity completeness:** {sev['any_severity_bucket_count']}/{coh['total_cohorts']} ({sev['any_severity_bucket_pct']}%) have >=1 severity bucket; {sev['all_4_core_buckets_count']} have all 4 core buckets; `cohorts-severity.json` matches {coh['cohorts_severity_crosscheck']['matched_in_kb_cohorts']}/{coh['cohorts_severity_crosscheck']['cohorts_severity_count']} cohorts in `kb/cohorts.json`")
    lines.append(f"- **Linkage:** `pmids`: {coh['linkage']['pmids_populated']}, `dois`: {coh['linkage']['dois_populated']}, `dataset_ids`: {coh['linkage']['dataset_ids_populated']}")
    lines.append("")

    lines.append("## 3. Clinical Trials (`trials-data.json` & `github/site-src/data/trials.json`)")
    lines.append("")
    unrep = tri["unreported_after_completion"]
    reg = tri["registry_id_quality"]
    lines.append(f"- **Total trials:** {tri['trials_data_count']:,} (1:1 match with `trials.json`: `{tri['min_vs_full_id_exact_match']}`)")
    lines.append(f"- **`unreported-after-completion`:** **{unrep['count']}/{tri['trials_data_count']:,} ({unrep['pct']}%)** — by population: {unrep['by_population']}; by blinded: {unrep['by_blinded']}; by verified: {unrep['by_verified']}")
    lines.append(f"- **Blinding & verification:** blinded (`b==1`) = {tri['blinded'].get('blinded_1', 0)}, verified (`v==1`) = {tri['verified'].get('verified_1', 0)}, `model_steps` populated = {tri['model_steps_populated']}/{tri['trials_data_count']:,} ({tri['model_steps_populated_pct']}%)")
    lines.append(f"- **Year anomalies:** {tri['year_anomalies']['int_count']} integers ({tri['year_anomalies']['min_year']}–{tri['year_anomalies']['max_year']}), {tri['year_anomalies']['empty_string_count']} empty strings `\"\"`")
    lines.append(f"- **Registry ID quality:** valid `NCT\\d{{8}}` primary IDs = **{reg['valid_nct_primary_count']}/{tri['trials_full_count']:,} ({reg['valid_nct_primary_pct']}%)**; non-NCT primary IDs = {reg['non_nct_primary_count']} (`{reg['primary_id_classification']}`); multi-ID `all_ids[]` populated = {reg['all_ids_multi_id_count']}/{tri['trials_full_count']:,} ({reg['all_ids_multi_id_pct']}%); duplicate primary IDs = {len(reg['duplicate_primary_ids_full'])}")
    lines.append("")

    lines.append("## 4. Literature & Identifier Quality (`library-data.json` vs `github/lit/library.json`)")
    lines.append("")
    oa = lit["open_access_lit"]
    abs_stat = lit["copyrighted_abstracts_lit"]
    idq_min = lit["identifier_quality"]["library_data"]
    idq_lit = lit["identifier_quality"]["lit_library"]
    scr = lit["screening_coverage_live"]
    lines.append(f"- **Record delta:** `library-data.json` = {lit['library_data_count']:,} vs `github/lit/library.json` = {lit['lit_library_count']:,} (delta: +{lit['count_delta_live_minus_github']} live-only records; {lit['shared_primary_ids']:,} shared primary IDs)")
    lines.append(f"- **Open Access (`oa == True` in `lit/library.json`):** **{oa['oa_true_count']:,}/{lit['lit_library_count']:,} ({oa['oa_true_pct']}%)**")
    lines.append(f"- **Copyrighted abstracts (`lit/library.json`):** **{abs_stat['non_empty_abstract_count']:,}/{lit['lit_library_count']:,} ({abs_stat['non_empty_abstract_pct']}%)** non-empty (counted by presence only; zero text emitted)")
    lines.append(f"- **Identifiers (`lit/library.json`):** valid numeric PMID = {idq_lit['pmid_valid_numeric']:,} ({idq_lit['pmid_valid_pct']}%), valid DOI = {idq_lit['doi_valid']:,} ({idq_lit['doi_valid_pct']}%), valid PMCID = {idq_lit['pmcid_valid']:,} ({idq_lit['pmcid_valid_pct']}%), duplicate PMIDs = {idq_lit['duplicate_pmid_count']}, duplicate DOIs = {idq_lit['duplicate_doi_count']}")
    lines.append(f"- **Screening (`library-data.json`):** `sc == 1` = {scr['screened_sc_1']:,}/{lit['library_data_count']:,} ({scr['screened_pct']}%), `c == 1` = {scr['checked_core_c_1']:,}, `pp == 1` (preprints) = {scr['preprint_pp_1']:,}")
    lines.append("")

    lines.append("## 5. Cross-File Link Integrity")
    lines.append("")
    lines.append(f"- **`library-data[].at -> atlas findings`:** {lnk['library_at_to_atlas_findings']['valid_refs']:,}/{lnk['library_at_to_atlas_findings']['total_refs']:,} valid ({lnk['library_at_to_atlas_findings']['orphan_refs_count']} orphans)")
    lines.append(f"- **`atlas findings -> hypotheses`:** {lnk['atlas_findings_to_hypotheses']['valid_refs']}/{lnk['atlas_findings_to_hypotheses']['total_refs']} valid ({lnk['atlas_findings_to_hypotheses']['orphan_refs_count']} orphans)")
    lines.append(f"- **`catalogue[].cohort_ids -> cohorts`:** {lnk['catalogue_cohort_ids_to_cohorts']['matched_in_kb_cohorts']}/{lnk['catalogue_cohort_ids_to_cohorts']['total_refs']} in `kb/cohorts.json` ({len(lnk['catalogue_cohort_ids_to_cohorts']['missing_in_kb_cohorts'])} missing); {lnk['catalogue_cohort_ids_to_cohorts']['matched_in_cohorts_severity']}/{lnk['catalogue_cohort_ids_to_cohorts']['total_refs']} in `cohorts-severity.json`")
    lines.append(f"- **`treatme/map.json` (excluding `_about`):** {lnk['treatme_map']['valid_treatment_keys']}/{lnk['treatme_map']['mapping_keys_excluding_about']} valid treatment keys; {lnk['treatme_map']['valid_treatme_row_refs']}/{lnk['treatme_map']['total_treatme_row_refs']} valid `treatme.json` row keys")
    lines.append(f"- **`graph.json` steps & findings:** {lnk['graph_steps_and_findings']['trial_model_step_valid']}/{lnk['graph_steps_and_findings']['trial_model_step_refs']} trial step refs valid; {lnk['graph_steps_and_findings']['treatment_link_valid']}/{lnk['graph_steps_and_findings']['treatment_link_refs']} treatment link refs valid; {lnk['graph_steps_and_findings']['graph_finding_valid']}/{lnk['graph_steps_and_findings']['graph_finding_refs']} graph finding refs valid")
    lines.append(f"- **`research-data` (`src == Trials`) <-> `trials-data.json`:** {lnk['research_trials_to_trials_data']['matched_by_either']}/{lnk['research_trials_to_trials_data']['research_src_trials_count']} matched ({lnk['research_trials_to_trials_data']['matched_pct_of_research_trials']}%)")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only analyzer for the 19 JSON files in data/solvingmecfs.org/."
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path("data/solvingmecfs.org"),
        help="Path to the solvingmecfs.org snapshot directory (default: data/solvingmecfs.org)",
    )
    parser.add_argument(
        "--format",
        choices=("json", "markdown", "both"),
        default="json",
        help="Output format written to stdout (default: json)",
    )
    args = parser.parse_args()

    data_dir: Path = args.data_dir
    if not data_dir.is_dir():
        print(f"Error: data directory not found: {data_dir}", file=sys.stderr)
        return 1

    inventory, loaded = analyze_inventory(data_dir)
    if inventory["missing_files"]:
        print(
            f"Error: missing expected files in {data_dir}: {inventory['missing_files']}",
            file=sys.stderr,
        )
        return 1

    report: dict[str, Any] = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "data_dir": str(data_dir),
        "inventory": inventory,
        "cohorts": analyze_cohorts(loaded),
        "trials": analyze_trials(loaded),
        "literature": analyze_literature(loaded),
        "cross_file_links": analyze_cross_file_links(loaded),
    }

    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    elif args.format == "markdown":
        print(render_markdown(report))
    else:
        print(render_markdown(report))
        print("\n---\n\n```json")
        print(json.dumps(report, indent=2, ensure_ascii=False))
        print("```")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
