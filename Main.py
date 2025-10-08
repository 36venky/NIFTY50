import Aanlyze_Sleep as AS
import Volume as V
import Excel1 as EX
import logging

logging.info("🚀 Analyzer for NIFTY50 started...")
ticker = "^NSEI"

while True:
    AS.analyze_real_time(ticker)
    AS.wait_until_next_15_min()
