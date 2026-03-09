from pathlib import Path
import argparse
import re

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--script_path", required=True, help="Path to run_cte_fast_detect.sh")
    parser.add_argument("--sar_path", required=True, help="Path to trained SAR checkpoint")
    args = parser.parse_args()

    script_path = Path(args.script_path)
    text = script_path.read_text()

    pattern = r'^SAR_PATH=.*$'
    replacement = f'SAR_PATH="{args.sar_path}"'

    if re.search(pattern, text, flags=re.MULTILINE):
        text = re.sub(pattern, replacement, text, flags=re.MULTILINE)
    else:
        text = replacement + "\n" + text

    script_path.write_text(text)
    print(f"Updated SAR_PATH in {script_path}")
    print(f"New SAR_PATH: {args.sar_path}")

if __name__ == "__main__":
    main()
