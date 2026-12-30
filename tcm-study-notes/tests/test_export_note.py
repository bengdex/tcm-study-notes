import copy
import importlib.util
import pathlib
import unittest

p = pathlib.Path(__file__).resolve().parents[1] / 'scripts/export_note.py'
spec = importlib.util.spec_from_file_location('export_note', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

# Synthetic non-clinical data: test logic only, never present as verified learning content.
def fixture():
    return dict(schema="tcm-study-note-v1", disease="咳嗽", section="概述",
                language="zh-Hant", review_status="confirmed", content_status="verified",
                question="測試？", answer="測試 <tag> & 文字\n第二行",
                sources=[dict(title="測試來源", locator="測試章節", status="verified")])

class ExportTest(unittest.TestCase):
    def test_legacy_id(self):
        self.assertEqual(m.row(fixture())[0],"tcm-internal-cough-overview")
    def test_other_disease_language_stable(self):
        a=fixture();a.update(disease="胃痛",section="病機")
        r=m.row(a);a.update(language="zh-Hans",answer="测试")
        self.assertEqual(r[0],m.row(a)[0]);self.assertNotEqual(r[2],m.row(a)[2])
    def test_escaping(self):
        r=m.row(fixture());self.assertIn("&lt;tag&gt; &amp;",r[2]);self.assertIn("<br>",r[2])
    def test_bad_data(self):
        for k,v in [("review_status","pending"),("content_status","needs_review"),("language","en"),("disease","其他"),("section","其他"),("answer"," "),("question",None),("sources",[]),("sources",[{"title":"X","locator":"Y","status":"needs_review"}]),("sources",[{"title":"X","locator":"","status":"verified"}]),("schema","bad")]:
            with self.subTest(k=k,v=v), self.assertRaises(ValueError):
                a=fixture();a[k]=v;m.row(a)
    def test_source_retained(self):
        self.assertIn("測試來源｜測試章節",m.row(fixture())[2])
    def test_scope(self):
        a=fixture();a["scope_note"]="指定紙本未提供，僅測試。";self.assertIn(a["scope_note"],m.row(a)[2])
if __name__=="__main__":unittest.main()
