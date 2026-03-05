from std import list_out, readl_file


def tail(file_path, n=10):
    lines = readl_file(file_path)
    return lines[-n:]


if __name__ == "__main__":
    file_path = "data.txt"  # 読み込むファイルのパスを指定
    print(list_out(tail(file_path)))
