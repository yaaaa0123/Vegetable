
import importlib.util
import subprocess
import sys

# 套件名稱與 Python 模組名稱
packages = {
    "fastapi": "fastapi",
    "uvicorn": "uvicorn",
    "pillow": "PIL",
    "python-multipart": "multipart"
}

print("===== Vegetable AI 環境檢查 =====")

missing_packages = []

for package, module in packages.items():

    if importlib.util.find_spec(module) is not None:
        print(f"[OK] {package} 已安裝")
    else:
        print(f"[缺少] {package}")
        missing_packages.append(package)

# 自動安裝缺少的套件
if missing_packages:

    print("\n正在安裝缺少的套件...")

    subprocess.check_call([
        sys.executable,
        "-m",
        "pip",
        "install",
        *missing_packages
    ])

    print("\n套件安裝完成！")

else:
    print("\n所有必要套件都已經安裝。")

print("\n===== 環境檢查完成 =====")
