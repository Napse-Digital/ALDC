import json, tempfile, unittest
from pathlib import Path
import scripts.aldc as aldc

class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name)/"library"; (self.base/"skills/example").mkdir(parents=True)
        (self.base/"skills/example/SKILL.md").write_text("---\nname: example\n---\n")
        self.old=(aldc.ROOT,aldc.SKILLS); aldc.ROOT=self.base; aldc.SKILLS=self.base/"skills"
        self.addCleanup(self.restore)
    def restore(self): aldc.ROOT,aldc.SKILLS=self.old
    def test_empty_workspace(self):
        w=Path(self.tmp.name)/"new"; out=aldc.bootstrap(w,"empty","copy",False)
        self.assertEqual(out["AGENTS.md"],"created")
        self.assertTrue((w/".agents/skills/example/SKILL.md").exists())
        self.assertIn("unconfigured",(w/"aldc.config.toml").read_text())
        self.assertEqual(json.loads((w/".aldc/bootstrap.json").read_text())["workspace_mode"],"empty")
    def test_existing_workspace_preserves_files(self):
        w=Path(self.tmp.name)/"existing"; w.mkdir(); (w/"AGENTS.md").write_text("human rules")
        (w/"src").mkdir(); (w/"src/main.py").write_text("keep")
        out=aldc.bootstrap(w,"existing","copy",False)
        self.assertEqual(out["AGENTS.md"],"preserved")
        self.assertEqual((w/"AGENTS.md").read_text(),"human rules")
        self.assertEqual((w/"src/main.py").read_text(),"keep")
        self.assertTrue((w/"docs/project-profile.md").exists())
        self.assertTrue((w/".aldc/AGENTS.addendum.md").exists())
    def test_empty_mode_rejects_nonempty(self):
        w=Path(self.tmp.name)/"occupied"; w.mkdir(); (w/"keep").touch()
        with self.assertRaises(RuntimeError): aldc.bootstrap(w,"empty","copy",False)
    def test_symlink_mode_records_selected_install_mode(self):
        w=Path(self.tmp.name)/"linked"
        aldc.bootstrap(w,"empty","symlink",False)
        self.assertTrue((w/".agents/skills").is_symlink())
        self.assertIn('skill_install_mode = "symlink"',(w/"aldc.config.toml").read_text())
    def test_symlink_mode_rejects_nonempty_target(self):
        w=Path(self.tmp.name)/"project"; t=w/".agents/skills"; t.mkdir(parents=True); (t/"local").touch()
        with self.assertRaises(RuntimeError): aldc.install_skills(w,"symlink")
if __name__=="__main__": unittest.main()
