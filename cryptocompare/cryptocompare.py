"""
CryptoCompare API wrapper
"""
import requests
import time
import datetime
import typing
import os
from typing import Union, Optional, List, Dict

Timestamp = Union[datetime.datetime, datetime.date, int, float]

# API
_API_KEY_PARAMETER = ""
_URL_COIN_LIST = "https://www.cryptocompare.com/api/data/coinlist?"
_URL_PRICE = "https://min-api.cryptocompare.com/data/pricemulti?fsyms={}&tsyms={}"
_URL_PRICE_MULTI = "https://min-api.cryptocompare.com/data/pricemulti?fsyms={}&tsyms={}"
_URL_PRICE_MULTI_FULL = (
    "https://min-api.cryptocompare.com/data/pricemultifull?fsyms={}&tsyms={}"
)
_URL_HIST_PRICE = (
    "https://min-api.cryptocompare.com/data/pricehistorical?fsym={}&tsyms={}&ts={}&e={}"
)
_URL_HIST_PRICE_DAY = "https://min-api.cryptocompare.com/data/v2/histoday?fsym={}&tsym={}&limit={}&e={}&toTs={}"
_URL_HIST_PRICE_HOUR = "https://min-api.cryptocompare.com/data/v2/histohour?fsym={}&tsym={}&limit={}&e={}&toTs={}"
_URL_HIST_PRICE_MINUTE = "https://min-api.cryptocompare.com/data/v2/histominute?fsym={}&tsym={}&limit={}&e={}&toTs={}"
_URL_AVG = "https://min-api.cryptocompare.com/data/generateAvg?fsym={}&tsym={}&e={}"
_URL_EXCHANGES = "https://www.cryptocompare.com/api/data/exchanges?"
_URL_PAIRS = "https://min-api.cryptocompare.com/data/pair/mapping/exchange?e={}"

_MAX_LIMIT_HISTO_API = 2000

# DEFAULTS
CURRENCY = "EUR"
LIMIT = 1440
###############################################################################


def _query_cryptocompare(
    url: str, errorCheck: bool = True, api_key: str = None
) -> Optional[Dict]:
    """
    Query the url and return the result or None on failure.

    :param url: the url
    :param errorCheck: run extra error checks (default: True)
    :api_key: optional, if you want to add an API Key
    :returns: respones, or nothing if errorCheck=True
    """
    pass


def _format_parameter(parameter: object) -> str:
    """
    Format the parameter depending on its type and return
    the string representation accepted by the API.

    :param parameter: parameter to format
    """
    pass


def _format_timestamp(timestamp: Timestamp) -> int:
    """
    Format the timestamp depending on its type and return
    the integer representation accepted by the API.

    :param timestamp: timestamp to format
    """
    pass


def _set_api_key_parameter(api_key: str = None) -> str:
    pass


###############################################################################


def get_coin_list(format: bool = False) -> Union[Dict, List, None]:
    """
    Get the coin list (all available coins).

    :param format: format as python list (default: False)
    :returns: dict or list of available coins
    """
    pass


# TODO: add option to filter json response according to a list of fields


def get_price(
    coin: str, currency: str = CURRENCY, full: bool = False
) -> Optional[Dict]:
    """
    Get the currencyent price of a coin in a given currency.

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param full: full response or just the price (default: False)
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price(
    coin: str,
    currency: str = CURRENCY,
    timestamp: Timestamp = time.time(),
    exchange: str = "CCCAGG",
) -> Optional[Dict]:
    """
    Get the price of a coin in a given currency during a specific time.

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param timestamp: point in time
    :param exchange: the exchange to use
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price_day(
    coin: str,
    currency: str = CURRENCY,
    limit: int = LIMIT,
    exchange: str = "CCCAGG",
    toTs: Timestamp = time.time(),
) -> Optional[List[Dict]]:
    """
    Get historical price (day).

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param limit: number of data points (max. 2000)
    :param exchange: exchange to use (default: 'CCCAGG')
    :param toTs: return data before this timestamp. (Unix epoch time or datetime object)
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price_day_from(
    coin: str,
    currency: str = CURRENCY,
    exchange: str = "CCCAGG",
    toTs: Timestamp = time.time(),
    fromTs: Timestamp = 0,
    delay: float = 0.2,
) -> Optional[List[Dict]]:
    """
    Get historical price (day).

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param exchange: exchange to use (default: 'CCCAGG')
    :param toTs: return data before this timestamp. (Unix epoch time or datetime object)
    :param fromTs: return data after this timestamp. (Unix epoch time or datetime object)
    :param delay: time delay for API rate limit (default: 300 calls / 1 minute)
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price_day_all(
    coin: str, currency: str = CURRENCY, exchange: str = "CCCAGG"
) -> Optional[List[Dict]]:
    """
    Get historical price (day, all).

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param exchange: exchange to use (default: 'CCCAGG')
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price_hour(
    coin: str,
    currency: str = CURRENCY,
    limit: int = LIMIT,
    exchange: str = "CCCAGG",
    toTs: Timestamp = time.time(),
) -> Optional[List[Dict]]:
    """
    Get historical price (hourly).


    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param limit: number of data points (max. 2000)
    :param exchange: exchange to use (default: 'CCCAGG')
    :param toTs: return data before this timestamp. (Unix epoch time or datetime object)
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price_hour_from(
    coin: str,
    currency: str = CURRENCY,
    exchange: str = "CCCAGG",
    toTs: Timestamp = time.time(),
    fromTs: Timestamp = 0,
    delay: float = 0.2,
) -> Optional[List[Dict]]:
    """
    Get historical price (day).

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param exchange: exchange to use (default: 'CCCAGG')
    :param toTs: return data before this timestamp. (Unix epoch time or datetime object)
    :param fromTs: return data after this timestamp. (Unix epoch time or datetime object)
    :param delay: time delay for API rate limit (default: 300 calls / 1 minute)
    :returns: dict of coin and currency price pairs
    """
    pass


def get_historical_price_minute(
    coin: str,
    currency: str = CURRENCY,
    limit: int = LIMIT,
    exchange: str = "CCCAGG",
    toTs: Timestamp = time.time(),
) -> Optional[List[Dict]]:
    """
    Get historical price (minute).

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param limit: number of data points (max. 2000)
    :param exchange: exchange to use (default: 'CCCAGG')
    :param toTs: return data before this timestamp. (Unix epoch time or datetime object)
    :returns: dict of coin and currency price pairs
    """
    pass


def get_avg(
    coin: str, currency: str = CURRENCY, exchange: str = "CCCAGG"
) -> Optional[Dict]:
    """
    Get the average price

    :param coin: symbolic name of the coin (e.g. BTC)
    :param currency: short hand description of the currency (e.g. EUR)
    :param exchange: exchange to use (default: 'CCCAGG')
    :returns: dict of coin and currency price pairs
    """
    pass


def get_exchanges() -> Optional[Dict]:
    """
    Get the list of available exchanges.

    :returns: list of available exchanges
    """
    pass


def get_pairs(exchange: str = None) -> Optional[Dict]:
    """
    Get the list of available pairs for a particular exchange or for
    all exchanges (if exchange is None)

    :param exchange: exchange to use (default: None)
    :returns: list of available exchanges
    """
    pass
