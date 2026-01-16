import base64
import requests
import unittest

catalogue = "http://localhost:3001"

class Testing(unittest.TestCase):
    
    def setUp(self):
        """Fills the database with tracks - ran at the start of every test"""

        hdrs = {"Content-Type":"application/json"}

        #Song 1
        f = open("good 4 u.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")
        
        js   = {"name":"good 4 u", "file":track}
        requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        #Song 2
        f = open("Blinding Lights.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        js   = {"name":"Blinding Lights", "file":track}
        requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        #Song 3
        f = open("Everybody (Backstreet's Back) (Radio Edit).wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        js   = {"name":"Everybody (Backstreet's Back) (Radio Edit)", "file":track}
        requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

    def tearDown(self):
        """Empties the database (deletes all tracks) - ran at the end of every test"""

        hdrs = {"Content-Type":"application/json"}

        js   = {"name":"Blinding Lights"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        js   = {"name":"Don't Look Back In Anger"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        js   = {"name":"Everybody (Backstreet's Back) (Radio Edit)"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        js   = {"name":"good 4 u"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

    ############################################
    #S1 - Add a music track to catalogue
    ############################################
    def test_addTrackSuccess_BlindingLights(self):
        """Tests that tracks are successfully added to the database"""
        self.tearDown()

        f = open("Blinding Lights.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Blinding Lights", "file": track}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 201)
    
    def test_addTrackSuccess_Everybody(self):
        """Tests that tracks are successfully added to the database"""
        self.tearDown()

        f = open("Everybody (Backstreet's Back) (Radio Edit).wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Everybody (Backstreet's Back) (Radio Edit)", "file": track}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 201)

    def test_addTrackSuccess_good4u(self):
        """Tests that tracks are successfully added to the database"""
        self.tearDown()

        f = open("good 4 u.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"good 4 u", "file": track}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 201)

    def test_addTrackSuccess_BackInAnger(self):
        """Tests that tracks are successfully added to the database"""
        f = open("Don't Look Back In Anger.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Don't Look Back In Anger", "file": track}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 201)

    #Unhappy tests
    def test_addInvalidFiletype(self):
        """Tests adding a track that is not of the correct filetype"""

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Fake Song", "file":"Not real"}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 415)

    def test_addNoTrack(self):
        """Tests the case where no track is provided when attempting to add a track"""

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Real Song"}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 400)

    def test_addExistingTrack(self):
        """Tests the case where a track already exists in the database when attemtping to add it"""

        #Load the track
        f = open("good 4 u.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        #Add the track
        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"good 4 u", "file": track}
        rsp  = requests.post(f"{catalogue}/addtrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 409)

    ############################################
    #S2 - Delete a track from catalogue
    ############################################
    def test_deleteTrackSuccess(self):
        hdrs = {"Content-Type":"application/json"}

        #Deleting All Tracks
        js   = {"name":"Blinding Lights"}
        rsp = requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 204) #Check that track is successfully deleted

        js   = {"name":"Everybody (Backstreet's Back) (Radio Edit)"}
        rsp = requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 204)

        js   = {"name":"good 4 u"}
        rsp = requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 204)

        #Checking there are no tracks in database
        rsp  = requests.get(f"{catalogue}/gettracks")
        self.assertEqual(rsp.json(), [])

    #Unhappy paths
    def test_deleteFakeTrack(self):
        """Tests the case of deleting a track that is not in the database"""

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"No Track"}
        rsp = requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 404)

    def test_deleteNoName(self):
        """Tests the case of attempting to delete a track where no name is given"""

        hdrs = {"Content-Type":"application/json"}
        js   = {}
        rsp = requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 400)

    def test_deleteEmptyString(self):
        hdrs = {"Content-Type":"application/json"}
        js   = {"name": ""}
        rsp = requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 400)

    ############################################
    #S3 - List the names of tracks in the catalogue
    ############################################
    def test_getTracksSuccess(self):
        """Tests that tracks are successfully returned when /gettracks is called"""
        #Testing full database
        rsp  = requests.get(f"{catalogue}/gettracks")

        self.assertEqual(rsp.status_code, 200)
        self.assertCountEqual(rsp.json(), [{'name': 'good 4 u'}, {'name': 'Blinding Lights'}, {'name': "Everybody (Backstreet's Back) (Radio Edit)"}])

    def test_getEmptyTracks(self):
        """Tests that an empty list is returned when the database is empty"""
        self.tearDown() #Empty database

        rsp  = requests.get(f"{catalogue}/gettracks")

        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(rsp.json(), [])

    ############################################
    #Part of S4 - Finding a track's file
    ############################################
    def test_findTrack_good4u(self):
        """Tests that the endpoint for finding a track's file runs successfully"""
        f = open("good 4 u.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"good 4 u"}
        rsp = requests.post(f"{catalogue}/findtrack", headers=hdrs, json=js)

        file = rsp.json().get('file')

        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(file, track)

    def test_findTrack_BlindingLights(self):
        """Tests that the endpoint for finding a track's file runs successfully"""
        f = open("Blinding Lights.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Blinding Lights"}
        rsp = requests.post(f"{catalogue}/findtrack", headers=hdrs, json=js)

        file = rsp.json().get('file')

        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(file, track)

    def test_findTrack_Everybody(self):
        """Tests that the endpoint for finding a track's file runs successfully"""
        f = open("Everybody (Backstreet's Back) (Radio Edit).wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode("ascii")

        hdrs = {"Content-Type":"application/json"}
        js   = {"name":"Everybody (Backstreet's Back) (Radio Edit)"}
        rsp = requests.post(f"{catalogue}/findtrack", headers=hdrs, json=js)

        file = rsp.json().get('file')

        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(file, track)







