"""M1 · Which patch tells two circuits apart?"""


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def M1():
    # M1 · Which patch tells two circuits apart?

    from itertools import product

    def paths(x, m):
        return (max(x, m), 0), (x, (1 - x) * m)

    def change(pair, donor):
        a, b = pair
        # TODO change · See README.md for the exercise.
        return todo("change")

    for x, m in product((0, 1), repeat=2):
        A, B = paths(x, m)
        assert sum(A) == sum(B) == int(x or m)
        dA, dB = paths(0, 0)
        ia, ib = change(A, dA), change(B, dB)
        print(x, m, ia, ib)
        assert (ia != ib) == ((x, m) == (0, 1))


if __name__ == "__main__":
    M1()
