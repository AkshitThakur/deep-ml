def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    dot_product = []
    for i in a:
        val = 0
        if len(i) != len(b):
            return -1
        for j in range(len(i)):
            val += i[j] * b[j]
        dot_product.append(val)
    return dot_product