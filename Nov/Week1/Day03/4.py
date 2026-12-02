def reaching_points(sx, sy, tx, ty):
    if tx < sx or ty < sy:
        return False

    if tx == sx and ty == sy:
        return True

    if tx > ty:
        if ty == sy:
            return (tx - sx) % ty == 0
        return reaching_points(sx, sy, tx % ty, ty)

    else:
        if tx == sx:
            return (ty - sy) % tx == 0
        return reaching_points(sx, sy, tx, ty % tx)


sx = int(input("Enter sx: "))
sy = int(input("Enter sy: "))
tx = int(input("Enter tx: "))
ty = int(input("Enter ty: "))

print(reaching_points(sx, sy, tx, ty))