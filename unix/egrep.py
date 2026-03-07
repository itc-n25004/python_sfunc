import re

from std import list_out, readl_file


# grepでパターンにマッチする文字列をreturnリストで返す関数
def egrep(pattern: str, filename: str) -> list:
    # ファイルを読み込む
    lines = readl_file(filename)

    # is_match関数を定義
    def is_match(line: str) -> bool:
        return re.search(pattern, line) is not None

    # パターンにマッチする行をリストに格納
    matched_lines = [line for line in lines if is_match(line)]
    return matched_lines


# テストコード
if __name__ == "__main__":
    pattern = "1892$"
    filename = "data.txt"
    result = egrep(pattern, filename)
    list_out(result)
