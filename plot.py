from matplotlib import scale
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from matplotlib.colors import ListedColormap
from pathlib import Path
from datetime import datetime


def fill_under_lines(ax=None, alpha=.2, **kwargs):
    if ax is None:
        ax = plt.gca()
    for line in ax.lines:
        x, y = line.get_xydata().T
        ax.fill_between(x, 0, y, color=line.get_color(), alpha=alpha, **kwargs)


sns.set_style('darkgrid')
# polygon_data = pd.concat([pd.read_csv(p) for p in Path('polygon-raw-data/').rglob('*.csv')])
# arbitrages = polygon_data
# arbitrages['block_number'] = arbitrages['block_number'].astype(int)
# arbitrages = arbitrages.sort_values('block_number')
# arbitrages['profit_amt'] = arbitrages['profit_amt'].astype(
#     float)/1000000000000000000
# arbitrages = arbitrages[arbitrages.block_number % 1000 == 0]
# print(len(arbitrages))
# ax = sns.lineplot(
#     data=arbitrages,
#     x='block_number',
#     y='cum_profit_amount',
#     linewidth=0.0,
#     palette="crest"
# )
# fill_under_lines(ax)
# plt.show()


arbitrages = pd.read_csv('arbitrages.csv')
blocks = pd.read_csv('blocks.csv')
# block_numbers = blocks.block_number.values
# block_numbers = block_numbers.tolist()
# non_present = set(range(1,max(block_numbers))) - set(block_numbers)
# open('todo.txt','w').write('\n'.join(str(i) for i in non_present))
# exit()
arbitrages['block_number'] = arbitrages['block_number'].astype(int)
arbitrages = arbitrages.sort_values('block_number')
arbitrages['profit_amount'] = arbitrages['profit_amount'].astype(
    float)
arbitrages['cum_profit_amount'] = np.cumsum(
    np.array(arbitrages['profit_amount']))
arbitrages = arbitrages.merge(right=blocks)
arbitrages['block_date'] = [date_time.split(' ')[0] for date_time in arbitrages['block_timestamp']]
arbitrages['block_timestamp'] = [datetime.timestamp(datetime.strptime(date_time,'%Y-%m-%d %H:%M:%S')) for date_time in arbitrages['block_timestamp']]
coins = {
    '0x4200000000000000000000000000000000000006': {
        'name': 'weth',
        'conversion':  pd.read_csv('ETH-USD.csv', index_col='Date'),
        'units': 1000000000000000000.0
    },
    '0xda10009cbd5d07dd0cecc66161fc93d7c9000da1': {
        'name': 'dai_stablecoin',
        'conversion': pd.read_csv('USDC-USD.csv', index_col='Date'),  # TODO
        'units': int(10e17)
    },
    '0x7f5c764cbc14f9669b88837ca1490cca17c31607': {
        'name': 'usdc',
        'conversion': pd.read_csv('USDC-USD.csv', index_col='Date'),
        'units': 1000000.0
    },
    '0x350a791bfc2c21f9ed5d10980dad2e2638ffa7f6': {
        'name': 'chainlink',
        'conversion': pd.read_csv('LINK-USD.csv', index_col='Date'),
        'units': None
    },
    '0x94b008aa00579c1307b0ef2c499ad98a8ce58e58': {
        'name': 'tether_usd',
        'conversion': pd.read_csv('USDC-USD.csv', index_col='Date'),  # TODO
        'units': 1000000.0
    },
    '0x8700daec35af8ff88c16bdf0418774cb3d7599b4': {
        'name': 'synthetix',
        'conversion': pd.read_csv('SNX-USD.csv', index_col='Date'),  # TODO
        'units': None
    },
    '0x68f180fcce6836688e9084f035309e29bf0a2095': {
        'name':'wbtc',
        'conversion': pd.read_csv('BTC-USD.csv', index_col='Date'),
        'units': None
        }
}
profit_token_addresses = set(arbitrages['profit_token_address'].unique())
print(profit_token_addresses)
print(profit_token_addresses - set(coins.keys()))
arbitrages['profit_amount_usd'] = 0.0
# for coin_address, info in coins.items():
#     mask = arbitrages.profit_token_address == coin_address
#     if info['units'] is not None:
#         arbitrages.loc[mask, 'profit_amount'] = arbitrages.loc[mask,
#                                                                'profit_amount']/info['units']
#     conversion = info['conversion']
#     date_prices = conversion.loc[arbitrages.loc[mask, 'block_date']]
#     arbitrages.loc[mask, 'profit_amount_usd'] = arbitrages.loc[mask, 'profit_amount']\
#         * np.array(date_prices['Close']).astype(float)
# with pd.option_context('display.max_rows', None, 'display.max_columns', None):
#     # print(arbitrages[arbitrages.transaction_hash == '0x69bcc2ab22c30eab3a1242e755d1b2208ffc02660b64ff06c8687ebceb51d021'])
#     worse_arb = arbitrages[arbitrages.profit_amount_usd == arbitrages.profit_amount_usd.min()]
#     print(worse_arb)
#     print(worse_arb.transaction_hash.values)
# arbitrages['cum_profit_amount_usd'] = np.cumsum(
#     np.array(arbitrages['profit_amount_usd']))
ax = sns.lineplot(
    data=arbitrages,
    x='block_timestamp',
    # y='cum_profit_amount_usd',
    y='cum_profit_amount',
    linewidth=0.0,
    palette="crest")
labels = [datetime.fromtimestamp(ts).strftime("%m %d") for ts in plt.xticks()[0]]
fill_under_lines(ax)
plt.show()


sns.histplot(
    data=arbitrages,
    # x='block_number',
    x='block_timestamp',
    weights='profit_amount_usd',
    hue='account_address',
    linewidth=0.1,
    bins=100,
    multiple="stack")
plt.show()
# axes[1, 1].set_title('Arbitrages')
# print('Unique miners:', np.unique(arbitrages['account_address']))
# payments = pd.read_csv('payments.csv')
# print('Unique miners:', np.unique(payments['miner_address']))
# transfers = pd.read_csv('transfers.csv')
# transfers['block_number'] = (
#     transfers['block_number'] / 20000).astype(int) * 20000
# transfers['amount'] = transfers['amount'].astype(float)
# sns.lineplot(
#     data=transfers,
#     x='block_number',
#     y='amount',
#     ax=axes[0, 0]
# )
# axes[0, 0].set_title('Transfer')
# swaps = pd.read_csv('swaps.csv')
# swaps['token_in_amount'] = swaps['token_in_amount'].astype(float)
# swaps['token_out_amount'] = swaps['token_out_amount'].astype(float)
# swaps['token_diff'] = (swaps['token_out_amount'] - swaps['token_in_amount'])
# axes[0, 1].set(xscale="log", yscale="log")
# sns.scatterplot(
#     data=swaps,
#     x='token_out_amount',
#     y='token_in_amount',
#     ax=axes[0, 1]
# )
# axes[0, 1].set_title('Swaps')

# payments['block_number'] = (
#     payments['block_number'] / 1000).astype(int) * 1000
# sns.lineplot(
#     data=payments,
#     x='block_number',
#     y='gas_price',
#     ax=axes[1, 0]
# )
# axes[1, 0].set_title('Miner Payments')
# plt.show()
