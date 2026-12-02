from sklearn.datasets import load_digits
import matplotlib.pyplot as plt
import time

digits = load_digits()

for digit in digits.data:
    for i in range(len(digit)):
        if digit[i] > 2:
            digit[i] = 1
        elif digit[i] <= 2:
            digit[i] = 0

new = []

positive_five = [[], [], [], [], [], [], [], []]

for row in positive_five:
    for i in range(8):
        row.append(0)

neg_five = [[], [], [], [], [], [], [], []]

for row in neg_five:
    for i in range(8):
        row.append(0)

len_dig = len(digits.images[digits.target == 5])

for img in digits.images[digits.target == 5]:
    new_img = []
    for i, row in enumerate(img):
        new_row = []
        for j, pixel in enumerate(row):
            if pixel:
                new_row.append("#")
                positive_five[i][j] += 1
            else:
                new_row.append(".")
                neg_five[i][j] += 1
        new_img.append(new_row)
    new.append(new_img)

for row in positive_five:
    print(row)
for row in neg_five:
    print(row)

weights_five = [[], [], [], [], [], [], [], []]

for row in weights_five:
    for i in range(8):
        row.append(0)

for i, row in enumerate(positive_five):
    print(row)
    for j, val in enumerate(row):
        if val/len_dig > 0.50:
            weights_five[i][j] = 1

for row in weights_five:
    print(row)

for i, row in enumerate(neg_five):
    print(row)
    for j, val in enumerate(row):
        if val/len_dig > 0.95:
            weights_five[i][j] = -1

for row in weights_five:
    print(row)
# for img in new:
    # for row in img:
        # print(row)
    # print("\n\n")

