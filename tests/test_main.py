import tempfile,unittest
from pathlib import Path
from main import audit
class Tests(unittest.TestCase):
 def test_risky_flags(self):
  xml='<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="x"><uses-permission android:name="android.permission.INTERNET"/><application android:debuggable="true"><activity android:name=".Main" android:exported="true"/></application></manifest>'
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"m.xml";p.write_text(xml);r=audit(p)
  codes=[x["code"] for x in r["issues"]]
  self.assertIn("debuggable-enabled",codes);self.assertIn("exported-without-permission",codes)
  self.assertEqual(r["permissions"],["android.permission.INTERNET"])
 def test_clean(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"m.xml";p.write_text('<manifest package="x"><application/></manifest>')
   self.assertEqual(audit(p)["issues"],[])
