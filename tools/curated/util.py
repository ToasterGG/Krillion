def L(block):
    """Split a newline separated block into clean answers."""
    out = []
    for line in block.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        out.append(line)
    return out


def Q(pid, text, p="", t="", s="", r="", d="", k="", merge=False):
    """A prompt with explicit rarity tiers.

    merge=True keeps the answers that are already in the bank and adds these.
    """
    return (pid, text, {"P": L(p), "T": L(t), "S": L(s), "R": L(r), "D": L(d), "K": L(k),
                        "_merge": merge})


# Where each tier starts/ends when splitting a single ordered list.
DEFAULT_CUTS = (12, 20, 40, 70, 160)


def R(pid, text, items, cuts=DEFAULT_CUTS, merge=False):
    """A prompt from one long list ordered obvious -> obscure.

    cuts = (end_of_plankton, end_of_tooclever, end_of_schooler, end_of_rare,
            end_of_deepcut); anything left over is a krillion answer.
    """
    if isinstance(items, str):
        items = L(items)
    c = list(cuts) + [len(items)]
    tiers = {}
    for name, lo, hi in zip("PTSRDK", [0] + c[:-1], c):
        tiers[name] = items[lo:hi]
    tiers["_merge"] = merge
    return (pid, text, tiers)
