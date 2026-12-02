import unittest
from backend.database import init_db, connect
class DatabaseTests(unittest.TestCase):
 def test_schema_and_seed(self):
  init_db()
  with connect() as c:
   names={r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
   self.assertTrue({"songs","playlists","playlist_songs","playback_history","settings"} <= names)
   self.assertGreaterEqual(c.execute("SELECT COUNT(*) FROM songs").fetchone()[0],1)
if __name__=="__main__": unittest.main()
