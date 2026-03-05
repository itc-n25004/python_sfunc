# 標準入力関数


# fileの読み込み関数
def read_file(filename):
    with open(filename, "r") as f:
        return f.read()


def readl_file(filename):
    with open(filename, "r") as f:
        return f.readlines()


# fileの書き込み関数


def write_file(filename, content):
    with open(filename, "w") as f:
        f.write(content)


# バイナリファイルの読み込み関数
def read_bin(filename):
    with open(filename, "rb") as f:
        return f.read()


# 標準出力関数


# listを改行区切りで出力する関数
def list_out(lst):
    print("\n".join(map(str, lst)))


def list_head(lst, n=10):
    print("\n".join(map(str, lst[:n])))


# dictをキーと値をスペース区切りで出力する関数


def dict_out(dct):
    for key, value in dct.items():
        print(f"{key}:{value}")
