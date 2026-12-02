import unittest, uuid
from backend.services import playlist_service
from backend.database import connect
class PlaylistTests(unittest.TestCase):
 def test_playlist_song_membership(self):
  name="Playlist membership " + uuid.uuid4().hex[:8]
  p=playlist_service.create_playlist(name)
  with connect() as c:
   sid=c.execute("SELECT id FROM songs LIMIT 1").fetchone()[0]
  updated=playlist_service.add_song(p["id"],sid)
  self.assertEqual(len(updated["songs"]),1)
  playlist_service.remove_song(p["id"],sid)
  playlist_service.delete_playlist(p["id"])
 def test_missing_playlist_operations(self):
  self.assertIsNone(playlist_service.playlist_detail(-999))
  self.assertIsNone(playlist_service.rename_playlist(-999, "Missing"))
  self.assertIsNone(playlist_service.add_song(-999, 1))
if __name__=="__main__": unittest.main()
