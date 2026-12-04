import os


def pick_wallet_emoji() -> str:
    """One emoji for what my wallet looks like today.

    The wallet is empty to the point of being barely there:
    a dotted-line face - the outline of a wallet with
    nothing inside it. No numbers, no words, just the
    hollow outline where the money used to be.
    """
    return "\U0001FAE5"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(pick_wallet_emoji())


if __name__ == "__main__":
    main()
