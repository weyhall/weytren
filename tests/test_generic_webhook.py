# coding=utf-8
import unittest
from trendradar.notification.senders import _render_payload_from_template


class GenericWebhookTemplateTests(unittest.TestCase):
    def test_default_when_no_template(self):
        payload = _render_payload_from_template(None, "标题", "内容")
        self.assertEqual(payload, {"title": "标题", "content": "内容"})

    def test_nested_json_template_substitution(self):
        template = '{"msgtype": "text", "text": {"content": "【{title}】\n{content}"}}'
        payload = _render_payload_from_template(template, "热点速览", '新闻一："引号"与\n换行符\\斜杠')
        self.assertEqual(payload["msgtype"], "text")
        self.assertEqual(
            payload["text"]["content"],
            '【热点速览】\n新闻一："引号"与\n换行符\\斜杠'
        )

    def test_top_level_placeholder_substitution(self):
        template = '{"title": "{title}", "body": "{content}", "version": 1}'
        payload = _render_payload_from_template(template, "每日汇总", "正文内容")
        self.assertEqual(payload["title"], "每日汇总")
        self.assertEqual(payload["body"], "正文内容")
        self.assertEqual(payload["version"], 1)

    def test_invalid_json_template_fallback(self):
        template = '{not valid json: {content}'
        payload = _render_payload_from_template(template, "标题", "内容")
        self.assertEqual(payload, {"title": "标题", "content": "内容"})


if __name__ == "__main__":
    unittest.main()
