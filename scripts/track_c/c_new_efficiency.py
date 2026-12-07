import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import time
import pandas as pd
from src.hsclf.pipeline import HSPipeline 

print("Loading HSPipeline (this loads the 1.1GB models)...")
pipeline = HSPipeline() 

print("Loading test data from CSV...")
df = pd.read_csv("data/reference/sample_batch.csv")

test_batch = df['description'].tolist()
total_items = len(test_batch)

print(f"Starting efficiency test on {total_items} descriptions...")

print("Warming up the model (first prediction)...")
pipeline.predict("warm up test description")

start_time = time.time()

for text in test_batch:
    pipeline.predict(text)

end_time = time.time()

total_seconds = end_time - start_time
latency_ms = (total_seconds / total_items) * 1000
throughput = total_items / total_seconds

print("==========================================")
print(f"Total Execution Time: {total_seconds:.2f} seconds")
print(f"Inference Latency: {latency_ms:.2f} ms per description")
print(f"Operational Throughput: {throughput:.2f} descriptions per second")
print("==========================================")