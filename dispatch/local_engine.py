import time

def process_locally(files):
    print(f"\\n--- Starting Compute Engine ---")

    for file in files:
        print(f"\\n Processing {file}...")

        time.sleep(2)
        print(f"finishing processing {file}")


    print(f" done ")
