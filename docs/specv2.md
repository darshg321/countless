1. get probabilities through dataset (on laptop)

A python script that uses a handwritten digits 8x8 dataset. Each pixel is either
filled in, or not filled in. Across all the variations of writing the number, if
one pixel is filled in more than 50% of the time, it has a +1 weight. If a pixel
is only filled 5% of the time, it has a -1 weight. If it between these, it has a
0 weight.

2. on the chip, compare each digit

The chip gets an 8x8 image in binary. It then compares against each digit's
weights. If the pixel in the weight is +1, and the pixel in hardwritten is also
filled in, +1 is added to the digit score. If the the pixel in the weight is -1,
and is empty in the handwritten, +1 is added to the digit's score. If the pixel
is 0 in the weights, nothing is done.

3. comparison between digits and output

Now, you have 10 scores for the 10 different digits, each representing a
likelihood for the handwritten to be that digit. The highest score is the most
likely digit. This is outputted, along with the second highest, and a confidence
score. Additionally, some debug data is ouputted.


