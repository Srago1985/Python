import os
import re

import requests

URL = 'https://api.apilayer.com/fixer/latest'


def get_exchange_rates(base: str = 'EUR', symbols: str = 'USD') -> dict:
    """Get the latest available exchange rates from Fixer.

    Args:
        base: Three-letter base currency code, for example EUR.
        symbols: Comma-separated target currency codes, for example USD,GBP.

    Returns:
        Provider name, rate timestamp, date, base currency and exchange rates.
    """
    api_key = os.environ.get('FIXER_API_KEY')
    if not api_key or not api_key.strip():
        raise RuntimeError('Set the FIXER_API_KEY environment variable first.')
    if not isinstance(base, str) or not isinstance(symbols, str):
        raise ValueError('base and symbols must be strings.')
    base = base.strip().upper()
    symbols = ','.join(symbol.strip().upper() for symbol in symbols.split(','))
    if not re.fullmatch(r'[A-Z]{3}', base):
        raise ValueError('base must be a three-letter currency code.')
    if not re.fullmatch(r'[A-Z]{3}(,[A-Z]{3})*', symbols):
        raise ValueError('symbols must contain comma-separated currency codes.')

    response = requests.get(
        URL,
        headers={'apikey': api_key},
        params={'base': base, 'symbols': symbols},
        timeout=15,
    )
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict) or data.get('success') is not True:
        raise RuntimeError('Fixer reported an unsuccessful request. Check your API plan and currency codes.')
    if not all(key in data for key in ('timestamp', 'date', 'base', 'rates')):
        raise RuntimeError('Fixer returned an incomplete response.')
    if not isinstance(data['rates'], dict) or not data['rates']:
        raise RuntimeError('Fixer returned no exchange rates.')
    return {
        'source': 'Fixer',
        'timestamp': data['timestamp'],
        'date': data['date'],
        'base': data['base'],
        'rates': data['rates'],
    }