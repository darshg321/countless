import random

from sklearn.datasets import load_digits

import weights


def get_dig_score(img, dig_weight):
    score = 0
    for i, row in enumerate(img):
        for j, pixel in enumerate(row):
            black = pixel > weights.THRESHOLD_BLACK

            if black and dig_weight[i][j] == 1 or not black and dig_weight[i][j] == -1:
                score += 1
            elif (
                black and dig_weight[i][j] == -1 or not black and dig_weight[i][j] == 1
            ):
                score -= 1

    return score


def tie_break(dig_scores):
    dupes = 0
    max_score = max(dig_scores)
    for score in dig_scores:
        if max_score == score:
            dupes += 1
    if dupes == 0:
        return dig_scores.index(max(dig_scores))
    which = random.randint(0, dupes - 1)
    count = 0
    for i, score in enumerate(dig_scores):
        if score == max_score:
            if count == which:
                return i
            count += 1


def main():
    dataset = load_digits()
    weights_set = weights.get_weights()
    # loop through imgs of each digit
    # each digit has a score, check every element
    # if weight matches element, +1 score, otherwise -1
    # highest score is digit
    # run through every img, get percent correct
    accuracy_percents = []

    for digit in range(10):
        accurate = 0
        imgs = dataset.images[dataset.target == digit]
        for img in imgs:
            # get array of scores for each digit
            dig_scores = []
            for weight in weights_set:
                dig_scores.append(get_dig_score(img, weight))

            guess = tie_break(dig_scores)

            if guess == digit:
                accurate += 1

        accuracy = round(accurate / len(imgs), 4)
        print("Digit", digit, accuracy)
        accuracy_percents.append(accuracy)

    sum = 0
    for accuracy in accuracy_percents:
        sum += accuracy
    overall = sum / len(accuracy_percents)
    print("Overall:", overall)


main()
