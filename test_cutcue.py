import unittest
from cutcue import split_srt, stamp, millis

sample = '1\n00:00:00,010 --> 00:00:02,511\nOne two three four'


class TestCaptions(unittest.TestCase):
    def test_balance(self):
        self.assertEqual(split_srt(sample), '1\n00:00:00,010 --> 00:00:01,260\nOne two\n\n2\n00:00:01,260 --> 00:00:02,511\nthree four\n')

    def test_unicode(self):
        self.assertEqual(split_srt('\ufeff'+sample.replace('\n','\r\n')+' हिंदी!', 1).count('-->'), 5)

    def test_invalid(self):
        for item in ['', sample+' <i>', sample.replace('02,511','00,010')]:
            with self.assertRaises(ValueError):
                split_srt(item)

    def test_roundtrip(self):
        self.assertEqual(millis(stamp(3600123)), 3600123)
