from calculator import add, subtract


def build_summary(values):
    total = 0
    for value in values:
        total = add(total, value)
    return {"total": total, "count": len(values)}
