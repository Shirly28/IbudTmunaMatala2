def bilinear_interpolation(alpha, beta, I00, I01, I10, I11):
    top = I00 * (1 - alpha) + I01 * alpha
    bottom = I10 * (1 - alpha) + I11 * alpha
    return top * (1 - beta) + bottom * beta

def nearest_neighbor(alpha, beta, I00, I01, I10, I11):
    if alpha < 0.5:
        return I00 if beta < 0.5 else I10
    else:
        return I01 if beta < 0.5 else I11
    