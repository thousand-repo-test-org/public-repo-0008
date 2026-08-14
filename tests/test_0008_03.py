from src.svc_0008_03 import Rec_0008_03, Proc_0008_03, report_0008_03
def test_total_0008_03():
    assert Rec_0008_03(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0008_03():
    r = Rec_0008_03(2, "b", qty=2, price_cents=500)
    assert Proc_0008_03().discount(r, 10) >= 0
def test_report_0008_03():
    recs = [Rec_0008_03(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0008" in report_0008_03(recs)
