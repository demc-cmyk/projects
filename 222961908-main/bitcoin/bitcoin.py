import requests
import sys
def main():
    try:
        #api_key="7660c52facb4110a64990a8ef6b3a580803ce47ff8502c9c5e44926c8400fda2"
        url:str=f"https://rest.coincap.io/v3/assets?apiKey=7660c52facb4110a64990a8ef6b3a580803ce47ff8502c9c5e44926c8400fda2"
        response=requests.get(url)
        rep_json=response.json()
    except requests.RequestException:
        sys.exit()

        #print(rep_json['data'][0])
    if len(sys.argv)==1:
        sys.exit("Missing command-line argument ")
    try:
        a=float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")
    amount=a*97845.0243#float(rep_json['data'][0]['priceUsd'])
    print(f"${amount:,.4f}")
if __name__=='__main__':
    main()
