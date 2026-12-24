def read_file(path):
    # 故意不使用 with，檔案不會自動關閉
    f = open(path, "r", encoding="utf-8")
    content = f.read()
    return content


def write_file(path, content):
    # 故意不使用 with
    f = open(path, "w", encoding="utf-8")
    f.write(content)


if __name__ == "__main__":
    write_file("demo.txt", "hello")
    print(read_file("demo.txt"))
