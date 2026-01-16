import os
import base64
import requests
import catalogue
from flask import Flask, request

app = Flask(__name__)

db = "http://localhost:3001"

KEY = os.environ["AUDD_KEY"]
URL = 'https://api.audd.io/'

@app.route("/convert", methods=["POST"])
def endpoint():
    """Find the full base64 encoded track associated with a base64 encoded fragment. 

    Returns:
        ({"track", base64encoded}, int}): Returns a JSON response with the converted track and a status code
    """
    js = request.get_json()
    file = js.get("file") #Encoded fragment

    #Ensures that file is provided
    if file == None:
        return "Must provide a file", 400 #Bad request (no file provided)
    
    #Ensures that the file type is correct (i.e. can be decoded)
    try:
        base64.b64decode(file, validate=True)
    except:
        return "Invalid file type - file should be Base64 encoded", 415
        
    #Converts fragment to track
    try:
        rsp = getFragmentTitle(file) #Finds the title of the associated track
        
        #If error raised by AudD (usually invalid key)
        if rsp["status"] == 502:
            return "Bad Gateway", 502
        
        #AudD fails to find track
        if rsp["status"] == 404:
            return "Couldn't find song", 404
            
        rsp = getTrackFile(rsp["title"]) #Finds the file in the database of the full track

        return rsp.json(), rsp.status_code

    except:
        return "Internal Server Error", 500
    
def getFragmentTitle(file):
    """Finds the title of the song associated with the fragment using the AudD API

    Args:
        file (base64encoded): The encoded fragment file

    Returns:
        {"title": string, "status": int}: The title of the song and the associated status code
    """

    data = {
        "api_token": KEY,
        "audio": file,
        "return": "title"
    }

    #Requests data from AudD
    rsp = requests.post(URL, json=data)

    #If the API key is incorrect
    if rsp.json().get('status') == 'error':
        return {"title": "", "status": 502}

    #Finds title of track
    info = rsp.json().get('result')
    
    #AudD can't find title
    if info == None:
        return {"title": "", "status": 404}
        
    title = info.get('title')

    return {"title": title, "status": 200}
    
def getTrackFile(title):
    """Gets the full track file associated with a name

    Args:
        title (string): The name of the track to find

    Returns:
        ({"track", base64encoded}, int}): Returns a JSON response with the converted track and a status code
    """

    try:  
        #Request track from catalogue microservice
        hdrs = {"Content-Type":"application/json"}
        js   = {"name":title}
        rsp  = requests.post(f"{db}/findtrack", headers=hdrs, json=js)

        return rsp
    
    except: 
        #If cannot communicate with the catalogue microservice
        return "Bad Gateway", 502
    
if __name__ == "__main__":
     app.run(host="localhost", port=3002, debug=True)