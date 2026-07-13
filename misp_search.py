import os
from pymisp import PyMISP
import urllib3
from dotenv import load_dotenv

urllib3.disable_warnings()

# Load environment variables from the .env file
load_dotenv()

# Read the variables securely out of memory
MISP_URL = os.getenv("MISP_URL")
MISP_KEY = os.getenv("MISP_KEY")
MISP_VERIFYCERT = False

def main():
    print("🔃 Connecting to MISP sandbox...")
    
    # Start connection
    try:
        misp = PyMISP(MISP_URL, MISP_KEY, MISP_VERIFYCERT)
        print ("✅ Connection Successful!\n")
    except Exception as e:
        print(f"❌ Connection Failed: {e}")
        return
    
    # Search Query
    print("🔃 Searching for High Threat intelligence... \n")
    # threat_level: 1 = High, 2 = Medium, 3 = Low, 4 = Undefined
    results = misp.search(controller='events', threat_level=1, limit=5)
    
    # Results
    if not results:
        print("No events found.")
        return
    
    print ("-" * 60)
    for event in results:
        e = event.get("Event",{})
        event_id = e.get('id')
        date = e.get('date')
        info = e.get('info')
        attribute_count = e.get('attribute_count')
        
        print(f"Event ID    : {event_id}")
        print(f"Date        : {date}")
        print(f"Info        : {info}")
        print(f"Indicators  : {attribute_count} attributes attached")
        print("-" * 60)
        
if __name__ == "__main__":
    main()