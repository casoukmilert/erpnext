import sys
def main():
    print("erpnext ready — use: python -m erpnext --help")
    if sys.argv[1:]: print("args:", " ".join(sys.argv[1:]))
