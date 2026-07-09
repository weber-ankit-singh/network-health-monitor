import urllib.request
import urllib.error

def check_server_health(url_list):
    print("--- Starting Network Health Check ---\n")
    
    # Loop through each server in our list
    for url in url_list:
        try:
            # Attempt to open the URL and get a response
            response = urllib.request.urlopen(url)
            print(f"[HEALTHY] {url} is UP. Status Code: {response.getcode()}")
            
        except urllib.error.HTTPError as e:
            # Catches server-side errors like 404 (Not Found) or 500 (Internal Error)
            print(f"[CRITICAL] {url} is DOWN. Error Code: {e.code}")
            
        except urllib.error.URLError as e:
            # Catches complete connection failures (e.g., DNS issues, server turned off)
            print(f"[CRITICAL] {url} is UNREACHABLE. Reason: {e.reason}")

# A list of mock servers to test (One healthy, one that returns 500, one fake)
servers_to_monitor = [
    "https://www.google.com", 
    "https://httpstat.us/500", 
    "https://this-site-does-not-exist.ibm.com"
]

# Run the function
if __name__ == "__main__":
    check_server_health(servers_to_monitor)

