"""hulon: compact csv utility for null census (python)"""
import sys

def run(args: list[str]) -> int:
    print("hulon: null-census ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
