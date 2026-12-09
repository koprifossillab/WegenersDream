"""기온 지도 시험 — 순간 사건을 그린 지도(EPISODES)마다 뷰어 문구가 한·영 쌍으로 있는지(koprifossillab 064)."""
import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
I18N = ROOT / "web" / "viewer" / "static" / "viewer" / "i18n.js"


def _episodes():
    # climate.py 는 netCDF4·numpy 를 import 한다 — CI 의 규칙 시험에는 없으니 소스에서 값만 읽는다
    tree = ast.parse((ROOT / "pipeline" / "climate.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "EPISODES" for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError("climate.py 에 EPISODES 가 없다")


EPISODES = _episodes()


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
