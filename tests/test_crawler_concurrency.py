# coding=utf-8
import json
import unittest
from unittest.mock import patch, MagicMock

from trendradar.crawler.fetcher import DataFetcher
from trendradar.crawler.rss.fetcher import RSSFetcher, RSSFeedConfig


class CrawlerConcurrencyTests(unittest.TestCase):
    def test_crawl_websites_concurrency_success(self):
        fetcher = DataFetcher()

        mock_responses = {
            "weibo": json.dumps({"status": "success", "items": [{"title": "微博热点1", "url": "https://weibo.com/1"}]}),
            "zhihu": json.dumps({"status": "success", "items": [{"title": "知乎热点1", "url": "https://zhihu.com/1"}]}),
        }

        def mock_fetch(id_info, **kwargs):
            id_val = id_info[0] if isinstance(id_info, tuple) else id_info
            return mock_responses.get(id_val), id_val, id_val

        with patch.object(fetcher, "fetch_data", side_effect=mock_fetch):
            results, id_to_name, failed = fetcher.crawl_websites(
                [("weibo", "微博"), ("zhihu", "知乎")],
                max_workers=2,
                domain_rules={"weibo": "weibo.com", "zhihu": "zhihu.com"}
            )

        self.assertEqual(len(failed), 0)
        self.assertIn("weibo", results)
        self.assertIn("zhihu", results)
        self.assertIn("微博热点1", results["weibo"])
        self.assertIn("知乎热点1", results["zhihu"])

    def test_rss_fetcher_concurrency(self):
        feeds = [
            RSSFeedConfig(id="f1", name="Feed 1", url="https://example.com/f1.xml"),
            RSSFeedConfig(id="f2", name="Feed 2", url="https://example.com/f2.xml"),
        ]
        fetcher = RSSFetcher(feeds=feeds, max_workers=2)

        def mock_fetch_feed(feed):
            from trendradar.storage.base import RSSItem
            item = RSSItem(
                title=f"Article from {feed.name}",
                feed_id=feed.id,
                feed_name=feed.name,
                url=feed.url,
                guid="123",
                published_at="2026-11-05 12:00",
                summary="summary",
                author="author",
                crawl_time="12:00",
                first_time="12:00",
                last_time="12:00",
                count=1,
            )
            return [item], None

        with patch.object(fetcher, "fetch_feed", side_effect=mock_fetch_feed):
            data = fetcher.fetch_all()

        self.assertEqual(len(data.failed_ids), 0)
        self.assertIn("f1", data.items)
        self.assertIn("f2", data.items)
        self.assertEqual(len(data.items["f1"]), 1)
        self.assertEqual(len(data.items["f2"]), 1)


if __name__ == "__main__":
    unittest.main()
