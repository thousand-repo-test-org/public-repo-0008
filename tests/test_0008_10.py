from src.svc_0008_10 import Rec_0008_10, Proc_0008_10, report_0008_10
def test_total_0008_10():
    assert Rec_0008_10(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0008_10():
    r = Rec_0008_10(2, "b", qty=2, price_cents=500)
    assert Proc_0008_10().discount(r, 10) >= 0
def test_report_0008_10():
    recs = [Rec_0008_10(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0008" in report_0008_10(recs)
