from typing import List

from mev_inspect.classifiers.specs.weth import WETH_ADDRESS
from mev_inspect.coinbase import fetch_coinbase_prices
from mev_inspect.schemas.prices import Price
from mev_inspect.schemas.transfers import ETH_TOKEN_ADDRESS


# SUPPORTED_TOKENS = [
#     WETH_ADDRESS,
#     ETH_TOKEN_ADDRESS,
# ]

COINBASE_TOKEN_NAME_BY_ADDRESS = {
#     WETH_ADDRESS: "weth",
#     ETH_TOKEN_ADDRESS: "ethereum",
# }
#
# coins = {
    ETH_TOKEN_ADDRESS: "ethereum",
    '0x4200000000000000000000000000000000000006': 'weth',
    '0xda10009cbd5d07dd0cecc66161fc93d7c9000da1': 'dai_stablecoin',
    '0x7f5c764cbc14f9669b88837ca1490cca17c31607': 'usdc',
    '0x350a791bfc2c21f9ed5d10980dad2e2638ffa7f6': 'chainlink',
    '0x94b008aa00579c1307b0ef2c499ad98a8ce58e58': 'tether_usd',
    '0x8700daec35af8ff88c16bdf0418774cb3d7599b4': 'synthetix',
    '0x68f180fcce6836688e9084f035309e29bf0a2095': 'wbtc',
}
SUPPORTED_TOKENS = COINBASE_TOKEN_NAME_BY_ADDRESS.keys()

async def fetch_all_supported_prices() -> List[Price]:
    prices = []
    for token_address in SUPPORTED_TOKENS:
        coinbase_prices = await fetch_coinbase_prices(token_address)
        for usd_price, timestamp_seconds in coinbase_prices.all.prices:
            price = Price(
                token_address=token_address,
                usd_price=usd_price,
                timestamp=timestamp_seconds)
            prices.append(price)
    return prices
