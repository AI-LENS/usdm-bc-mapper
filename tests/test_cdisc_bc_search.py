from usdm_bc_mapper.cdisc_bc_search import CdiscBcIndex


def test_cdisc_bc_index():
    index = CdiscBcIndex()

    hits = index.search("systolic blood pressure", k=12)
    candidates = {(row["vlm_group_id"], row["bc_id"]) for row in hits}
    assert {("SYSBP", "C25298"), ("SYSBP_EXT", "C25298")} <= candidates

    urine_hits = index.search("urinalysis", k=10)
    assert any(row["vlm_group_id"] == "PHURIN" for row in urine_hits)
