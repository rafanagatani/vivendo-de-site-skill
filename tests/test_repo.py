import os
import re
import unittest

from _load import ROOT

SKILLS = ["00-painel", "01-investigar", "02-planejar", "03-design", "04-construir",
          "05-backend", "06-testar", "07-comparar", "08-oportunidades", "09-marca",
          "10-lancamento", "11-publicar"]
STEPS = SKILLS[1:]


def frontmatter(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (m.group(1) if m else ""), text


class Repo(unittest.TestCase):
    def test_skill_folders(self):
        d = os.path.join(ROOT, "skills")
        found = sorted(s for s in os.listdir(d) if os.path.isfile(os.path.join(d, s, "SKILL.md")))
        self.assertEqual(found, sorted(SKILLS))

    def test_frontmatter(self):
        for s in SKILLS:
            fm, text = frontmatter(os.path.join(ROOT, "skills", s, "SKILL.md"))
            self.assertIn("name: %s\n" % s, fm + "\n", s)
            self.assertRegex(fm, r"description: ", s)
            self.assertGreater(len(fm), 200, s)

    def test_every_step_shows_progress_and_next_step(self):
        for i, s in enumerate(STEPS, 1):
            _, text = frontmatter(os.path.join(ROOT, "skills", s, "SKILL.md"))
            self.assertIn("Etapa %d de 11" % i, text, s)
            self.assertIn("🧭 Vivendo de Site 1.0", text, s)
            self.assertIn("Próximo passo", text, s)
            self.assertNotIn("repl" + "ica", text.lower(), s)
            for ref in re.findall(r"(?<![\w-])/(\d\d-[a-z]+)", text):
                self.assertIn(ref, SKILLS, "%s points at %s" % (s, ref))


if __name__ == "__main__":
    unittest.main()
