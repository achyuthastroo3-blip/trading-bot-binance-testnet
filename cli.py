import argparse
from client import client
from orders import place_order
from validators import validate_inputs

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

validate_inputs(args.type, args.price)

order = place_order(
    client=client,
    symbol=args.symbol,
    side=args.side,
    order_type=args.type,
    quantity=args.quantity,
    price=args.price
)

print("\n✅ ORDER SUCCESS")
print(f"Order ID: {order.get('orderId')}")
print(f"Status: {order.get('status')}")
print(f"Executed Qty: {order.get('executedQty')}")
print(f"Avg Price: {order.get('avgPrice', 'N/A')}")
