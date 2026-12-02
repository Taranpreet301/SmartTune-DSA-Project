import unittest
from backend.app import create_app

class APITests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.app=create_app({"TESTING":True})
  cls.client=cls.app.test_client()
 def test_home_and_song_list(self):
  self.assertEqual(self.client.get("/").status_code,200)
  r=self.client.get("/api/songs"); self.assertEqual(r.status_code,200); self.assertTrue(isinstance(r.json,list))
 def test_dsa_endpoint(self):
  self.assertEqual(self.client.get("/api/dsa/demo?kind=linked-list").status_code,200)
 def test_playlist_crud(self):
  r=self.client.post("/api/playlists",json={"name":"Unit test playlist"}); self.assertEqual(r.status_code,201)
  pid=r.json["id"]; self.assertEqual(self.client.get(f"/api/playlists/{pid}").status_code,200)
  self.assertEqual(self.client.delete(f"/api/playlists/{pid}").status_code,200)
 def test_validation(self):
  self.assertEqual(self.client.post("/api/songs",data={}).status_code,400)
  self.assertEqual(self.client.post("/api/playlists",json={"name":""}).status_code,400)
if __name__=="__main__": unittest.main()
