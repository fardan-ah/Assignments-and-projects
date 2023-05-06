import sys
import requests
try:
   bitcoin = float(sys.argv[1])
   response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
   dict = response.json()
   amount = dict["bpi"]["USD"]["rate_float"] * bitcoin
   print(f"${amount:,.4f}")
except IndexError:
    print("Missing command-line argument")
    sys.exit(1)
except ValueError:
    print("Command-line argument is not a number")
    sys.exit(1)