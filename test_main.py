import copy
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class PromptManagerTest(unittest.TestCase):
    """프롬프트 관리 프로그램의 주요 기능을 테스트한다."""

    def setUp(self):
        """각 테스트 전에 원본 프롬프트 데이터를 복사한다."""
        self.original_prompts = copy.deepcopy(main.prompts)

    def tearDown(self):
        """각 테스트가 끝나면 원본 프롬프트 데이터로 복구한다."""
        main.prompts[:] = self.original_prompts

    def capture_output(self, function):
        """함수의 터미널 출력 결과를 문자열로 반환한다."""
        output = io.StringIO()

        with redirect_stdout(output):
            function()

        return output.getvalue()

    def test_default_prompts_count(self):
        """기본 프롬프트가 최소 3개인지 확인한다."""
        self.assertGreaterEqual(len(main.prompts), 3)

    def test_prompt_data_structure(self):
        """각 프롬프트에 필수 항목이 존재하는지 확인한다."""
        required_keys = {
            "title",
            "content",
            "category",
            "favorite",
        }

        for prompt in main.prompts:
            self.assertTrue(required_keys.issubset(prompt.keys()))
            self.assertIsInstance(prompt["title"], str)
            self.assertIsInstance(prompt["content"], str)
            self.assertIsInstance(prompt["category"], str)
            self.assertIsInstance(prompt["favorite"], bool)

    def test_default_categories(self):
        """기본 카테고리가 조회 목록에 포함되는지 확인한다."""
        available_categories = main.get_available_categories()

        for category in main.CATEGORIES:
            self.assertIn(category, available_categories)

    def test_show_list(self):
        """전체 프롬프트 목록이 출력되는지 확인한다."""
        output = self.capture_output(main.show_list)

        self.assertIn("=== 프롬프트 목록 ===", output)
        self.assertIn("충남대 근처 카페 홍보 문구", output)
        self.assertIn("대학생 대상 카페 홍보 포스터", output)
        self.assertIn("활기찬 유성구 골목 영상", output)
        self.assertIn("총 3개의 프롬프트", output)

    def test_add_prompt(self):
        """새로운 프롬프트가 목록에 추가되는지 확인한다."""
        inputs = [
            "테스트 프롬프트",
            "자동 테스트를 위한 프롬프트 내용입니다.",
            "6",
        ]

        with patch("builtins.input", side_effect=inputs):
            output = self.capture_output(main.add_prompt)

        added_prompt = main.prompts[-1]

        self.assertEqual(len(main.prompts), 4)
        self.assertEqual(added_prompt["title"], "테스트 프롬프트")
        self.assertEqual(
            added_prompt["content"],
            "자동 테스트를 위한 프롬프트 내용입니다.",
        )
        self.assertEqual(added_prompt["category"], "기타")
        self.assertFalse(added_prompt["favorite"])
        self.assertIn("프롬프트가 추가되었습니다", output)

    def test_search_prompt(self):
        """제목 또는 내용의 키워드 검색 결과를 확인한다."""
        with patch("builtins.input", return_value="유성"):
            output = self.capture_output(main.search_prompt)

        self.assertIn("활기찬 유성구 골목 영상", output)
        self.assertIn("1개의 프롬프트를 찾았습니다", output)

    def test_toggle_favorite(self):
        """즐겨찾기 추가 기능이 정상 동작하는지 확인한다."""
        with patch("builtins.input", return_value="1"):
            output = self.capture_output(main.toggle_favorite)

        self.assertTrue(main.prompts[0]["favorite"])
        self.assertIn("즐겨찾기에 추가했습니다", output)

    def test_show_favorites(self):
        """즐겨찾기된 프롬프트만 출력되는지 확인한다."""
        main.prompts[0]["favorite"] = True
        main.prompts[1]["favorite"] = False
        main.prompts[2]["favorite"] = False

        output = self.capture_output(main.show_favorites)

        self.assertIn("충남대 근처 카페 홍보 문구", output)
        self.assertNotIn("대학생 대상 카페 홍보 포스터", output)
        self.assertNotIn("활기찬 유성구 골목 영상", output)
        self.assertIn("총 1개의 즐겨찾기", output)


if __name__ == "__main__":
    unittest.main()