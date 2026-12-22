
import json
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(
    base_dir, "..", "database", "vegetables.json"
)

with open(json_path, "r", encoding="utf-8") as file:
    data = json.load(file)

print("===== 蔬菜資料庫 =====")

for vegetable in data["vegetables"]:
    print(
        f'Label: {vegetable["label"]} | '
        f'{vegetable["chinese_name"]} | '
        f'{vegetable["english_name"]}'
    )

print("\n===== 新鮮度資料 =====")

for item in data["freshness_levels"]:
    print(
        f'{item["level"]} | '
        f'{item["chinese_name"]} | '
        f'{item["description"]}'
    )

print("\n蔬菜種類：", len(data["vegetables"]))
print("新鮮度種類：", len(data["freshness_levels"]))
