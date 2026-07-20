import aiohttp

from mev_inspect.classifiers.specs.weth import WETH_ADDRESS
from mev_inspect.schemas.transfers import ETH_TOKEN_ADDRESS
from mev_inspect.schemas.coinbase import CoinbasePrices, CoinbasePricesResponse


COINBASE_API_BASE = "https://www.coinbase.com/api/v2"
COINBASE_TOKEN_NAME_BY_ADDRESS = {
#     WETH_ADDRESS: "weth",
#     ETH_TOKEN_ADDRESS: "ethereum",
# }
#
# coins = {
    ETH_TOKEN_ADDRESS: "ethereum",
    '0x4200000000000000000000000000000000000006': 'weth',
    '0xda10009cbd5d07dd0cecc66161fc93d7c9000da1': 'dai',
    '0x7f5c764cbc14f9669b88837ca1490cca17c31607': 'usdc',
    '0x350a791bfc2c21f9ed5d10980dad2e2638ffa7f6': 'chainlink',
    '0x94b008aa00579c1307b0ef2c499ad98a8ce58e58': 'tether',
    '0x8700daec35af8ff88c16bdf0418774cb3d7599b4': 'synthetix-network-token',
    '0x68f180fcce6836688e9084f035309e29bf0a2095': 'wrapped-bitcoin',
}

async def fetch_coinbase_prices(token_address: str) -> CoinbasePrices:
    if token_address not in COINBASE_TOKEN_NAME_BY_ADDRESS:
        raise ValueError(f"Unsupported token_address {token_address}")

    coinbase_token_name = COINBASE_TOKEN_NAME_BY_ADDRESS[token_address]
    url = f"{COINBASE_API_BASE}/assets/prices/{coinbase_token_name}"

    async with aiohttp.ClientSession() as session:
        async with session.get(url, params={"base": "USD"}) as response:
            json_data = await response.json()
            return CoinbasePricesResponse(**json_data).data.prices
