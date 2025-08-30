import time
import sys
from data_tunnel import get_kline_data

def main():
    print("Starting spot bot - fetching kline data every 1 second")
    print("Press Ctrl+C to exit")
    
    try:
        while True:
            try:
                # Fetch the latest kline data
                klines = get_kline_data()
                
                # Print the most recent kline data
                if klines:
                    latest_kline = klines[-1]  # Get the latest kline
                    print(f"Latest Kline Data:")
                    print(f"  Open Time: {latest_kline['open_time_readable']}")
                    print(f"  Close Time: {latest_kline['close_time_readable']}")
                    print(f"  Open Price: {latest_kline['open']}")
                    print(f"  High Price: {latest_kline['high']}")
                    print(f"  Low Price: {latest_kline['low']}")
                    print(f"  Close Price: {latest_kline['close']}")
                    print(f"  Volume: {latest_kline['volume']}")
                    print("-" * 40)
                else:
                    print("No kline data received")
                
                # Wait for 1 second before next fetch
                time.sleep(1)
                
            except Exception as e:
                print(f"Error fetching data: {e}")
                time.sleep(1)  # Continue trying even if there's an error
                
    except KeyboardInterrupt:
        print("\nExiting spot bot...")
        sys.exit(0)

if __name__ == "__main__":
    main()