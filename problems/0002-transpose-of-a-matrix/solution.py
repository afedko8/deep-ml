def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    b = list()
    for i in range(len(a[0])):
        tmp_list=list()
        for j in range(len(a)):
            tmp_list.append(a[j][i])
        b.append(tmp_list)
    return b
    pass