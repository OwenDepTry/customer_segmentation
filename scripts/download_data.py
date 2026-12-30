from pathlib import Path
from urllib.request import urlopen

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SOURCES = {
    "Mall_Customers.csv": "https://raw.githubusercontent.com/tirthajyoti/Machine-Learning-with-Python/master/Datasets/Mall_Customers.csv",
    "OnlineRetail.csv": "https://raw.githubusercontent.com/databricks/Spark-The-Definitive-Guide/master/data/retail-data/all/online-retail-dataset.csv",
}


def main():
    DATA_DIR.mkdir(exist_ok=True)
    for name, url in SOURCES.items():
        target = DATA_DIR / name
        if target.exists():
            print(f"Đã có {name}, bỏ qua.")
            continue
        print(f"Đang tải {name}...")
        with urlopen(url, timeout=120) as response:
            content = response.read()
        target.write_bytes(content)
        print(f"Đã lưu {name} ({len(content) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
