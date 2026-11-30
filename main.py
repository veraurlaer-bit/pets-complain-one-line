# Entry program for a make.fun one-line contest.
LINE = "You call it 'working from home'. I call it you sitting in my chair, on my laptop, in the middle of my 14-hour nap shift."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
