import json
import os
from binance.client import Client

def load_config(config_path='config.json'):
    """
    Load configuration from JSON file
    """
    if not os.path.exists(config_path):
        # Create default config if it doesn't exist
        default_config = {
            "api_key": "",
            "api_secret": "",
            "symbol": "BNBUSDT",
            "interval": "1h",
            "limit": 100,
            "historical_days": 30
        }
        with open(config_path, 'w') as f:
            json.dump(default_config, f, indent=4)
        return default_config
    
    with open(config_path, 'r') as f:
        return json.load(f)

def get_interval_enum(interval_str):
    """
    Convert string interval to Binance Client enum
    """
    interval_map = {
        "1m": Client.KLINE_INTERVAL_1MINUTE,
        "5m": Client.KLINE_INTERVAL_5MINUTE,
        "15m": Client.KLINE_INTERVAL_15MINUTE,
        "30m": Client.KLINE_INTERVAL_30MINUTE,
        "1h": Client.KLINE_INTERVAL_1HOUR,
        "2h": Client.KLINE_INTERVAL_2HOUR,
        "4h": Client.KLINE_INTERVAL_4HOUR,
        "6h": Client.KLINE_INTERVAL_6HOUR,
        "8h": Client.KLINE_INTERVAL_8HOUR,
        "12h": Client.KLINE_INTERVAL_12HOUR,
        "1d": Client.KLINE_INTERVAL_1DAY,
        "3d": Client.KLINE_INTERVAL_3DAY,
        "1w": Client.KLINE_INTERVAL_1WEEK,
        "1M": Client.KLINE_INTERVAL_1MONTH
    }
    return interval_map.get(interval_str, Client.KLINE_INTERVAL_1HOUR)

def get_kline_data():
    """
    Fetch kline data using python-binance library with config file
    """
    # Load configuration
    config = load_config()
    symbol = config['symbol']
    interval = get_interval_enum(config['interval'])
    limit = config['limit']
    
    # Initialize the client with or without API keys
    api_key = config['api_key']
    api_secret = config['api_secret']
    
    # Create client with timeout settings
    if api_key and api_secret:
        client = Client(api_key, api_secret, requests_params={'timeout': 10})
    else:
        client = Client(requests_params={'timeout': 10})
    
    try:
        # Get kline/candlestick data
        klines = client.get_klines(
            symbol=symbol,
            interval=interval,
            limit=limit
        )
    except Exception as e:
        raise Exception(f"Error fetching kline data: {e}")
    
    
    
    # Convert to more readable format
    formatted_klines = []
    for kline in klines:
        formatted_kline = {
            "open_time": kline[0],
            "open_time_readable": format_timestamp(kline[0]),
            "open": kline[1],
            "high": kline[2],
            "low": kline[3],
            "close": kline[4],
            "volume": kline[5],
            "close_time": kline[6],
            "close_time_readable": format_timestamp(kline[6]),
            "quote_asset_volume": kline[7],
            "number_of_trades": kline[8],
            "taker_buy_base_asset_volume": kline[9],
            "taker_buy_quote_asset_volume": kline[10],
        }
        formatted_klines.append(formatted_kline)
    
    return formatted_klines

# 修改函数名，去除BNBUSDT特定名称
def get_historical_klines_data():
    """
    Fetch historical klines using config file
    """
    # Load configuration
    config = load_config()
    symbol = config['symbol']
    interval = get_interval_enum(config['interval'])
    historical_days = config['historical_days']
    
    # Initialize the client with or without API keys
    api_key = config['api_key']
    api_secret = config['api_secret']
    
    # Create client with timeout settings
    if api_key and api_secret:
        client = Client(api_key, api_secret, requests_params={'timeout': 10})
    else:
        client = Client(requests_params={'timeout': 10})
    
    try:
        # Get daily klines for the last N days
        klines = client.get_historical_klines(
            symbol=symbol,
            interval=interval,
            start_str=f"{historical_days} days ago UTC"
        )
    except Exception as e:
        raise Exception(f"Error fetching historical kline data: {e}")
    
    
    
    return klines

def format_timestamp(timestamp):
    """
    Convert Unix timestamp to human readable format
    """
    import datetime
    return datetime.datetime.fromtimestamp(timestamp/1000).strftime('%Y-%m-%d %H:%M:%S')