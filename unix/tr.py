from std import list_out, read_file

# trコマンドの結果をリストで返す


def tr(file_path, from_str, to_str):
    content = read_file(file_path)
    replaced_content = content.replace(from_str, to_str)
    return replaced_content.splitlines()


# 実行部分
if __name__ == "__main__":
    file_path = "data.txt"  # 読み込むファイルのパスを指定
    from_str = "\t"  # 置換前の文字列を指定
    to_str = " "  # 置換後の文字列を指定
    result = tr(file_path, from_str, to_str)
    print(list_out(result))
