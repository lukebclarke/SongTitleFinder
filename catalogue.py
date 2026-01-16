import base64
import os 
import requests
import database
from flask import Flask, request

app = Flask(__name__)
db = database.Database("Tracks")

@app.route("/addtrack", methods=["POST"])
def addTrack():
    js = request.get_json()
    file = js.get("file")
    name = js.get("name")

    if file == None or name == None or name == "":
        return "Entry needs to have both a name and file", 400 #Bad request

    #Check if file is base64 encoded
    try:
        base64.b64decode(file)
    except:
        return "Invalid file type - file should be Base64 encoded", 415

    #Attempts to add to database
    try:
        rowCount = db.addTrack(js)

        if rowCount == -1:
            return "Track already in database", 409
        elif rowCount > 0: 
            return "Track successfully added", 201
        
    except:
        return "Internal Server Error", 500
        
@app.route("/gettracks", methods=["GET"])
def getTracks():
    try:
        rsp = db.getAllTracks()

        return rsp, 200
    except:
        return "", 500
    
@app.route("/deletetrack", methods=["DELETE"])
def deleteTrack():
    js = request.get_json()
    name = js.get("name")

    if name == None or name == "":
        return "Must specify the name of track", 400 #Bad request
    
    try:
        rsp = db.deleteTrack(name)
        if rsp > 0: #If row(s) were deleted
            return "", 204
        else:
            return "Track not found", 404
            
    except: #Internal server error
        return "Internal Server Error", 500
        
    
@app.route("/findtrack", methods=["POST"])
def findTrack():
    js = request.get_json()
    name = js.get("name")

    if name == None or name == "":
        return "Must specify the name of track", 400

    try:
        rsp = db.findTrack(name)

        #If file can't be found
        if rsp == None:
            return "Track not Found", 404

        file = rsp.get('file')

        return {"file": file}, 200 
    
    except:
        return "Internal Server Error", 500
    
if __name__ == "__main__":
     app.run(host="localhost", port=3001, debug=True)