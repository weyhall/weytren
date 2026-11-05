# coding=utf-8
import unittest
from trendradar.core.frequency import _parse_word, is_globally_filtered


class TieredFilteringTests(unittest.TestCase):
    def test_global_filter_matching(self):
        filters = [
            _parse_word("震惊"),
            _parse_word("/塌房|出轨门|恋情曝光/"),
            _parse_word("/赶紧抄底|下周必涨/"),
        ]

        self.assertTrue(is_globally_filtered("某某明星恋情曝光引发热议", filters))
        self.assertTrue(is_globally_filtered("震惊！突发重磅消息", filters))
        self.assertTrue(is_globally_filtered("分析师称赶紧抄底这只股票", filters))
        self.assertFalse(is_globally_filtered("华为发布新一代鸿蒙操作系统", filters))
        self.assertFalse(is_globally_filtered("DeepSeek 开源最新推理模型", filters))

    def test_empty_or_invalid_inputs(self):
        filters = [_parse_word("震惊")]
        self.assertFalse(is_globally_filtered("", filters))
        self.assertFalse(is_globally_filtered(None, filters))
        self.assertFalse(is_globally_filtered("正常新闻", []))


if __name__ == "__main__":
    unittest.main()
