from binance.client import Client
import logging
import logging_config  


API_KEY = "C0lhZn81SzBtuQPoY5KogJrsPr0TgBk6LOoTB3SNxSQYajEuhzImVPMvLzoFUitR"
API_SECRET = "elgxAixlsPHNVkx4eaY6CLJZ3JVVgUFFLeaDAtd6eT7hHKlh0lEW2kJHBj44iavl"

client = Client(
    API_KEY,
    API_SECRET,
    testnet=True
)


client.FUTURES_URL = "https://testnet.binancefuture.com"

logging.info("Binance Futures Testnet client initialized")
