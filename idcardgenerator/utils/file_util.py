
def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.readlines()


def read_n_lines(filename, n):
    with open(filename, 'r', encoding='utf-8') as file:
        lines = []
        for i, line in enumerate(file):
            lines.append(line.strip())  # 去除行尾的换行符并添加到列表中
            if i >= n - 1:  # 当读取的行数达到n时停止
                break
        return lines


if __name__ == '__main__':
    file_path = 'D:\\BaiduNetdiskDownload\\baike_triple\\563w_baidubaike\\563w_baidubaike.json'
    wiki = 'D:\项目\JK人才\数据\wiki\zhwiki-latest-pages-articles\zhwiki-latest-pages-articles.xml'
    c = read_n_lines(wiki, 3000)
    print(c)

