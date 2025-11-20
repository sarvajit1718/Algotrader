import pandas as pd
import sys

def run_strategy(asset_data):
    """
    Runs a simple 10-day vs 50-day moving average crossover strategy
    on a single asset's price data.
    """

    # Initial capital
    capital = 100000.0
    position = "FLAT"   # Either "FLAT" or "BUY"
    buy_price = 0.0

    # Ensure Close column exists
    if 'Close' not in asset_data.columns:
        raise ValueError("This sheet does not contain a 'Close' column.")

    # Copy dataset
    data = asset_data.copy()

    # Short-term & long-term moving averages
    data['sma_short'] = data['Close'].rolling(window=10).mean()
    data['sma_long'] = data['Close'].rolling(window=50).mean()

    # Strategy logic
    for i, row in data.iloc[50:].iterrows():
        current_price = row['Close']

        # BUY signal
        if row['sma_short'] > row['sma_long'] and position == "FLAT":
            position = "BUY"
            buy_price = current_price

        # SELL signal
        elif row['sma_short'] < row['sma_long'] and position == "BUY":
            position = "FLAT"
            trade_return = (current_price - buy_price) / buy_price
            capital = capital * (1 + trade_return)
            buy_price = 0.0

    # Final exit if still holding
    if position == "BUY":
        last_price = data['Close'].iloc[-1]
        trade_return = (last_price - buy_price) / buy_price
        capital = capital * (1 + trade_return)

    # Final PNL relative to initial capital
    final_pnl = capital - 100000.0
    return final_pnl


def main():
    # Ensure filename is given
    if len(sys.argv) < 2:
        print("Error: Please provide the input Excel file.")
        print("Usage: python main.py <filename.xlsx>")
        return

    input_filename = sys.argv[1]
    print(f"Loading data from {input_filename}...")

    # Load Excel file
    try:
        xls = pd.ExcelFile(input_filename)
    except FileNotFoundError:
        print(f"Error: File not found: {input_filename}")
        return
    except Exception as e:
        print(f"Error loading Excel file: {e}")
        return

    all_results = []
    total_net_pnl = 0.0

    # Run strategy for every sheet
    for sheet_name in xls.sheet_names:
        try:
            asset_data = pd.read_excel(xls, sheet_name=sheet_name)
            pnl = run_strategy(asset_data)
            all_results.append({"Asset": sheet_name, "PNL": pnl})
            total_net_pnl += pnl
        except Exception as e:
            print(f"Error in sheet '{sheet_name}': {e}")
            all_results.append({"Asset": sheet_name, "PNL": "Error"})

    print(f"\nSimulation complete. Total Net PNL = {total_net_pnl}\n")

    # Save results
    all_results.append({"Asset": "Total Net PNL", "PNL": total_net_pnl})
    output_df = pd.DataFrame(all_results)
    output_df.to_csv("results.csv", index=False)

    print("Saved results to results.csv")


if __name__ == "__main__":
    main()
