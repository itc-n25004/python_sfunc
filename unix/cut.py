from std import read_file


# cutをpython3で実装する関数
def cut(s, delimiter, field):
    return s.split(delimiter)[field - 1]


# main関数
if __name__ == "__main__":
    filename = "data.txt"
    content = read_file(filename)
    lines = content.splitlines()
    for line in lines[:10]:
        print(cut(line, "\t", 1))
