from sklearn.datasets import load_digits

CUTOFF_POS = 0.5
CUTOFF_NEG = 0.05
THRESHOLD_BLACK = 6


def get_num_filled(digit_imgs):
    filled = [[0 for col in range(8)] for row in range(8)]
    for img in digit_imgs:
        for i, row in enumerate(img):
            for j, pixel in enumerate(row):
                if pixel > THRESHOLD_BLACK:
                    filled[i][j] += 1
    return filled


def get_digit_weight(filled_count, len_imgs):
    weights = [[0 for col in range(8)] for row in range(8)]
    for i, row in enumerate(filled_count):
        for j, num_filled in enumerate(row):
            if num_filled / len_imgs > CUTOFF_POS:
                weights[i][j] = 1
            elif num_filled / len_imgs < CUTOFF_NEG:
                weights[i][j] = -1
            else:
                weights[i][j] = 0
    return weights


def print_weights(weights):
    for i, digit in enumerate(weights):
        print("Digit:", i)
        for row in digit:
            print(row)
        print("\n")


def get_weights():
    dataset = load_digits()
    weights = []
    for i in range(10):
        imgs = dataset.images[dataset.target == i]
        filled_count = get_num_filled(imgs)
        weights.append(get_digit_weight(filled_count, len(imgs)))
    return weights
