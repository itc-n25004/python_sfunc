from std import list_out, readl_file


# unix command: uniq
def uniq(filename):
    lines = readl_file(filename)
    result = []
    for line in lines:
        if line not in result:
            result.append(line)
    return result


if __name__ == "__main__":
    print(list_out(uniq("data.txt")))
