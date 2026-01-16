import base64
import requests
import unittest
import os

catalogue = "http://localhost:3001"
convert = "http://localhost:3002"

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

        js = {"name":"Blinding Lights"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        js = {"name":"Don't Look Back In Anger"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        js = {"name":"Everybody (Backstreet's Back) (Radio Edit)"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

        js = {"name":"good 4 u"}
        requests.delete(f"{catalogue}/deletetrack", headers=hdrs, json=js)

    ############################################
    #S4 - Convert a music fragment to music track
    ############################################
    def test_convertSuccess_BlindingLights(self):
        """Tests that valid fragments are converted into valid tracks"""

        #Load fragment
        f = open("~Blinding Lights.wav","rb")
        wav = f.read()
        f.close()

        fragment = base64.b64encode(wav).decode('ascii')

        #Load track
        f = open("Blinding Lights.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode('ascii')
        
        #Convert fragment to track
        hdrs = {"Content-Type":"application/json"}
        js   = {"file":fragment}
        rsp = requests.post(f"{convert}/convert", headers=hdrs, json=js)

        #Check that the correct track is returned
        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(rsp.json().get('file'), track)

    def test_convertSuccess_Everybody(self):
        """Tests that valid fragments are converted into valid tracks"""

        #Load fragment
        f = open("~Everybody (Backstreet's Back) (Radio Edit).wav","rb")
        wav = f.read()
        f.close()

        fragment = base64.b64encode(wav).decode('ascii')

        #Load track
        f = open("Everybody (Backstreet's Back) (Radio Edit).wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode('ascii')
        
        #Convert fragment to track
        hdrs = {"Content-Type":"application/json"}
        js   = {"file":fragment}
        rsp = requests.post(f"{convert}/convert", headers=hdrs, json=js)

        #Check that the correct track is returned
        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(rsp.json().get('file'), track)

    def test_convertSuccess_Everybody(self):
        """Tests that valid fragments are converted into valid tracks"""

        #Load fragment
        f = open("~good 4 u.wav","rb")
        wav = f.read()
        f.close()

        fragment = base64.b64encode(wav).decode('ascii')

        #Load track
        f = open("good 4 u.wav","rb")
        wav = f.read()
        f.close()

        track = base64.b64encode(wav).decode('ascii')
        
        #Convert fragment to track
        hdrs = {"Content-Type":"application/json"}
        js   = {"file":fragment}
        rsp = requests.post(f"{convert}/convert", headers=hdrs, json=js)

        #Check that the correct track is returned
        self.assertEqual(rsp.status_code, 200)
        self.assertEqual(rsp.json().get('file'), track)
        
    #Unhappy paths
    def test_noAssociatedTrack(self):
        """Tests that the case of fragments that do not have an assoicated full track are handled correctly"""

        f = open("~Davos.wav","rb")
        wav = f.read()
        f.close()

        fragment = base64.b64encode(wav).decode('ascii')

        hdrs = {"Content-Type":"application/json"}
        js   = {"file":fragment}
        rsp = requests.post(f"{convert}/convert", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 404)

    def test_noFragment(self):
        """Tests that cases where no fragment is provided are handled correctly"""

        hdrs = {"Content-Type":"application/json"}
        js   = {}
        rsp = requests.post(f"{convert}/convert", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 400)

    def test_badFragmentFiletype(self):
        """Tests that cases where the fragment provided is the incorrect filetype are handled correctly"""

        hdrs = {"Content-Type":"application/json"}
        js   = {"file": "string"}
        rsp = requests.post(f"{convert}/convert", headers=hdrs, json=js)

        self.assertEqual(rsp.status_code, 415)






