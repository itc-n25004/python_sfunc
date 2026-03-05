from std import dict_out, read_bin, read_file


# fileを読み込んで行数を数える関数
def count_lines(file_path):
    lines = read_file(file_path)
    return len(lines)


# fileを読み込んで単語数を数える純粋な関数
def count_words(file_path):
    lines = read_file(file_path)
    words = []
    for line in lines:
        words.extend(line.split())
    return len(words)


# fileを読み込んで容量(バイト数)を数える純粋な関数
def count_bytes(file_path):
    content = read_bin(file_path)
    return len(content)


# wcコマンドのようにdictを返す関数
def wc(file_path):
    lines = count_lines(file_path)
    words = count_words(file_path)
    bytes_ = count_bytes(file_path)
    return {"ファイル名": file_path, "行数": lines, "単語数": words, "バイト数": bytes_}


# main関数実行 wcコマンドのような結果を表示
if __name__ == "__main__":
    file_path = "data.txt"  # 読み込むファイルのパスを指定
    result = wc(file_path)
    dict_out(result)  # 結果を表示
