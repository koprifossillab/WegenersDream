"""기온 지도 시험 — 순간 사건을 그린 지도(EPISODES)마다 뷰어 문구가 한·영 쌍으로 있는지(koprifossillab 064)."""
import re
import unittest
from pathlib import Path

from pipeline.climate import EPISODES

I18N = Path(__file__).resolve().parents[2] / "web" / "viewer" / "static" / "viewer" / "i18n.js"


class EpisodesTest(unittest.TestCase):
    def test_kt_impact_winter(self):
        # 65 Ma 지도는 Scotese 등(2021)의 K/T 충돌 겨울이다 — 평소 기후가 아니다
        self.assertEqual(EPISODES, {65.0: "kt_impact_winter"})

    def test_i18n_pairs(self):
        text = I18N.read_text(encoding="utf-8")
        for key in set(EPISODES.values()):
            m = re.search(r'"climate\.episode\.' + key + r'":\s*\["([^"]+)",\s*"([^"]+)"\]', text)
            self.assertIsNotNone(m, key)
        for key in ("climate.episode.note", "pop.tempsrc.episode", "thermo.episode"):
            self.assertIn(f'"{key}"', text)


if __name__ == "__main__":
    unittest.main()
