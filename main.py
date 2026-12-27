"""Fridge one-line complaint entry."""

import os

LINE = "At 1:14 a.m. you ate shredded cheese by the handful over my sink, so I updated your dating profile from 'foodie' to 'feral.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
    print(len(LINE))


if __name__ == "__main__":
    main()
