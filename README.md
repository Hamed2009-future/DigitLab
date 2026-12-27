# DigitLab

[Open the live demo](https://hamed2009-future.github.io/ScamShield-AI/portfolio/digits.html) · [Download the offline app](https://github.com/Hamed2009-future/DigitLab/raw/refs/heads/main/index.html) · Save the HTML file and open it in your browser.

An offline classroom activity about classification errors. Open **index.html**, inspect a misclassified 1, then erase or add pixels. Compare the nearest classes and restore the original. Use arrow keys and space on the grid or draw with a pointer. No login, camera or uploads.

## Experiment

A nearest-centroid model stores one average 8×8 image per class. Each prediction compares 64 grayscale values with all ten averages by Euclidean distance. Averages compress multiple handwriting styles into one template, so a slanted 1 can look closer to a 2.

Python 3.12 · `pip install -r requirements.txt` then `python train.py` to regenerate index.html from template.html. The script checks split isolation, the confusion matrix total and parity between rounded centroids and scikit-learn predictions. Constant border pixels may trigger a zero-variance warning. Euclidean distance uses no variance division.

The stratified random split (seed 23) uses 1,347 training and 450 test images. **401/450 correct (89.1%)** versus 46/450 for always predicting the most frequent test class. This split does not isolate writers. User sketches are outside the measured distribution. Display examples deliberately include errors.

## Classroom prompt

Why can moving one stroke change a prediction? Try two versions of the same digit. Record which distances change. Explain why a short distance does not guarantee the right answer.

## Credits

E. Alpaydin and C. Kaynak, [Optical Recognition of Handwritten Digits](https://doi.org/10.24432/C50P49), UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), via scikit-learn load_digits. Selected samples, derived class averages and counts are embedded in the page. ChatGPT/Codex generated substantial code, tests, interface and documentation.

![Interactive DigitLab preview](preview.png)
