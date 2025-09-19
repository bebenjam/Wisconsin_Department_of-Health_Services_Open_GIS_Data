from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json

# Source data from: https://data.dhsgis.wi.gov/

# WI School District Immunization URL query and URL
url = 'https://dhsgis.wi.gov/server/rest/services/DHS_IMMZ/School_Immunization_Rates/MapServer/1/query?where=1%3D1&outFields=District,SDID,CESA,Type,District_Name,Percent_Immunized,Percent_Immunized_TXT&returnGeometry=false&outSR=4326&f=json'

session = Session()

try:
  response= session.get(url)
  data = json.loads(response.text)
  print(data)
except (ConnectionError, Timeout, TooManyRedirects) as e:
  print(e)