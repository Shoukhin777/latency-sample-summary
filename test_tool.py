# Created and owned by Shoukhin.
import unittest
from tool import summarize
class Tests(unittest.TestCase):
    def test_loss(self):
        r=summarize([10,None,20,30])
        self.assertEqual(r["loss_percent"],25)
        self.assertEqual(r["rtt_ms"]["mean"],20)
        self.assertEqual(r["adjacent_mean_absolute_delta_ms"],10)
    def test_total_loss(self):
        self.assertEqual(summarize([None,None]),{"sent":2,"received":0,"lost":2,"loss_percent":100,"rtt_ms":None,"adjacent_mean_absolute_delta_ms":None})
    def test_single(self):
        self.assertEqual(summarize([5])["rtt_ms"]["p95"],5)
    def test_percentile(self):
        self.assertAlmostEqual(summarize([0,100])["rtt_ms"]["p95"],95)
    def test_loss_breaks_adjacency(self):
        self.assertIsNone(summarize([1,None,99])["adjacent_mean_absolute_delta_ms"])
    def test_invalid(self):
        for s in ([],{},[True],[-1],[float("nan")],["1"]):
            with self.assertRaises(ValueError): summarize(s)
