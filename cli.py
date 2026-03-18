import argparse
from dispatch.local_engine import process_locally

def main():
    # 1. set up parser
    parser = argparse.ArgumentParser(description="My custom HPC CLI for AWS Batch")

    #2. arguments
    parser.add_argument('input_files', nargs='+', type =str, help='One or more data files to process')

    parser.add_argument('--cloud', action='store_true', help='deploy to AWS instead of locally')

    #3. parsing
    args = parser.parse_args()

    #4. execute
    print(f"🛠️ Preparing to process {len(args.input_files)} files")

    if args.cloud:
        print("☁️ Cloud mode activated!")
    else:
        process_locally(args.input_files)

if __name__ == '__main__':
    main()
