from std import list_out, readl_file


def cat(file):
    return readl_file(file)


if __name__ == "__main__":
    filepath = "data.txt"
    list_out(cat(filepath))
