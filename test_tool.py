# Created and owned by Shoukhin.
import unittest
from tool import audit
def w(a=0,b=60,n=1000,f=1):return dict(start=a,end=b,total=n,failed=f)
def run(*windows,target=9990):return audit(dict(target_basis_points=target,windows=list(windows)))
class Tests(unittest.TestCase):
    def test_boundary(self):
        r=run(w());self.assertTrue(r["passed"]);self.assertEqual(r["burn_rate"],{"numerator":1,"denominator":1})
    def test_fraction(self):
        r=run(w(n=1,f=1));self.assertFalse(r["passed"]);self.assertEqual(r["allowed_failures"],{"numerator":1,"denominator":1000})
    def test_weighted(self):
        r=run(w(n=10,f=1),w(60,120,9990,0))
        self.assertEqual(r["success_rate"],{"numerator":9999,"denominator":10000});self.assertTrue(r["passed"])
    def test_zero(self):self.assertFalse(run(w(n=0,f=0))["has_requests"]);self.assertIsNone(run()["success_rate"])
    def test_perfect_target(self):
        self.assertTrue(run(w(f=0),target=10000)["passed"]);self.assertIsNone(run(w(f=0),target=10000)["burn_rate"]);self.assertFalse(run(w(),target=10000)["passed"])
    def test_gap(self):self.assertEqual(run(w(),w(100,160))["observed_seconds"],120)
    def test_order(self):self.assertEqual(run(w(),w(60,120)),run(w(60,120),w()))
    def test_invalid(self):
        for windows in ([w(2,1)],[w(0,60,1,2)],[w(n=True)],[w(),w(50,100)]):
            with self.assertRaises(ValueError):run(*windows)
        with self.assertRaises(ValueError):run(w(),target=10001)
