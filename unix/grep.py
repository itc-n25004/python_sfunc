from std import list_out, readl_file

# grepでパターンにマッチする文字列をreturnリストで返す関数


def grep(pattern: str, filename: str) -> list:
    # ファイルを読み込む
    lines = readl_file(filename)

    # is_match関数を定義する
    def is_match(line: str) -> bool:
        return pattern in line

    # filter関数を使って、is_match関数にマッチする行を抽出する
    return list(filter(is_match, lines))


# テストコード
if __name__ == "__main__":
    result = grep("Frank", "data.txt")
    list_out(result)
