import unittest
from app.services.response_parsers import parse_timeline


class TimelineResponseParserTest(unittest.TestCase):
    def test_markers_are_removed_and_blank_bullets_are_ignored(self):
        self.assertEqual(parse_timeline(' - Prepare\n* Register\n• Vote\n4. Results\n-\n  *  \n'),['Prepare','Register','Vote','Results'])

    def test_marker_only_response_is_empty(self):
        self.assertEqual(parse_timeline('-\n*\n1.\n'),[])
        self.assertEqual(parse_timeline('Polling day'),['Polling day'])
