import unittest
from scopeguard.store import Store

class ScopeTests(unittest.TestCase):
    def test_approval(self):
        s=Store(':memory:');self.addCleanup(s.db.close)
        p=s.project('Site','500')
        c=s.change(p,'New page','1.5','50')
        self.assertEqual(s.report(p)['approved_total_cents'],50000)
        s.decide(c,'approved')
        self.assertEqual(s.report(p)['approved_total_cents'],57500)
        with self.assertRaises(ValueError): s.decide(c,'declined')
