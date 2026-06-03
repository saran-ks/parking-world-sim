# requests lets Python talk to the Internet
import matplotlib
import requests 

# used to create folders, check file paths
import os

from dotenv import load_dotenv

#GPS coordinate of our location
LATITUDE = 49.5638858
LONGITUDE = 10.9123629

#How zoomed in we want
ZOOM = 20

#Image size in pixels
WIDTH = 1024
HEIGHT = 1024



# Load token from .env file
load_dotenv()
MAPBOX_TOKEN = os.getenv("MAPBOX_TOKEN")

#function definition for downloading satellite image
# f"......" is a way to format strings in Python, it allows us to insert variables directly into the string

def download_satellite_image(lat,lon,zoom,width,height,token):

    url = (
        f"https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/"
        f"{lon},{lat},{zoom},0/"
        f"{width}x{height}"
        f"?access_token={token}"
    )

    #Print out what's going on so we can see the progress
    print("Fetching satellite image.....")
    print(f"Location: latitude={lat}, longitude={lon}")
    print(f"URL: [token hidden]")

    #requests.get() is how we ask the Internet for something, in this case the satellite image
    #response is an object here(containing multiple things, including the status code and the content of the response)
    response=requests.get(url)

    #Check if the request was successful (status code 200 means OK, 401 means bad token, 404 means not found, etc.)
    print(f"Response Code: {response.status_code}")

    if response.status_code==200:
        print("Success!Image received")
        return response.content #response.content contains the actual image data (raw bytes of the image)that we can save to a file
    else:
        print(f"Something went wrong. Status code is {response.status_code}")
        print(response.text) #contains error messages from the Mapbox server
        return None #if the request was not successful, we return None to indicate that we didn't get an image
    
def save_image(image_bytes, filepath):
    os.makedirs(os.path.dirname(filepath), exist_ok=True) #create the folder if it doesn't exist

    with open(filepath, "wb") as f: #open the file in write-binary mode
        f.write(image_bytes) #write the image data to the file

    print(f"Saved to:{filepath}")

def display_image(filepath):
    import matplotlib.pyplot as plt
    import matplotlib.image as mpimg
    matplotlib.use('TkAgg')  # use Tkinter backend for interactive display

    absolute_path = os.path.abspath(filepath)
    print(f"Reading from: {absolute_path}")
    image = mpimg.imread(absolute_path)

    print(f"Image shape: {image.shape}") #print the dimensions of the image (height, width, channels)
    print(f"Height: {image.shape[0]} pixels")
    print(f"Width: {image.shape[1]} pixels")

    plt.figure(figsize=(10,10)) #set the size of the figure

    plt.imshow(image) #display the image on the figure, imshow() is a function that takes the image data and renders it as an image on the screen   

    plt.title(f"Satellite Image at lat={LATITUDE}, lon={LONGITUDE}, zoom={ZOOM}")

    plt.show() #display the image on the screen

if __name__ == "__main__":

    print("===Satellite Image Fetcher===")
    print(f"Location: {LATITUDE}, {LONGITUDE}")

    image_data = download_satellite_image(
        lat=LATITUDE,
        lon=LONGITUDE,
        zoom=ZOOM,
        width=WIDTH,
        height=HEIGHT,
        token=MAPBOX_TOKEN
    )

    if image_data is not None:

        filepath = "data/satellite/location_001.jpg" #where we want to save the image
        save_image(image_data, filepath) #save the image to disk

        display_image(filepath) #display the image on the screen

        print("Done!")

    else:
        print("Failed to fetch the satellite image. Check your token")

