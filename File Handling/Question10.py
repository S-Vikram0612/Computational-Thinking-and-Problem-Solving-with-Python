'''
A text file named reviews.txt contains customer reviews, one review per line. For example:
The product is excellent and easy to use.
The quality is poor and disappointing.
The delivery was fast and the service was good.
The product is bad and expensive.
The product is average.
Use the following positive keywords: excellent, good, great, fast, easy, happy. Use the following
negative keywords: bad, poor, slow, expensive, disappointing, worst.
Write a Python program to read the file line by line and classify each review as Positive,
Negative, or Neutral. Count positive and negative keywords without considering case. Classify a
review as Positive when the positive count is greater, Negative when the negative count is
greater, and Neutral when the counts are equal. Display each review with its classification, count
the number of reviews in each category, and write the results to sentiment_report.txt.
'''

positive_words = ["excellent", "good", "great", "fast", "easy", "happy"]
negative_words = ["bad", "poor", "slow", "expensive", "disappointing", "worst"]
positive_reviews = 0
negative_reviews = 0
neutral_reviews = 0
fh = open("reviews.txt", "r")
reviews = fh.readlines()
fh.close()
report = open("sentiment_report.txt", "w")
for review in reviews:
    words = review.split()
    positive_count = 0
    negative_count = 0
    for word in words:
            word = word.strip().lower()
            if word.endswith("."):
                    word = word[:-1]
            if word in positive_words:
                    positive_count = positive_count + 1
            if word in negative_words:
                    negative_count = negative_count + 1
    if positive_count > negative_count:
            category = "Positive"
            positive_reviews = positive_reviews + 1
    elif negative_count > positive_count:
            category = "Negative"
            negative_reviews = negative_reviews + 1
    else:
            category = "Neutral"
            neutral_reviews = neutral_reviews + 1
    result = review.strip() + " - " + category
    print(result)
    report.write(result + "\n")
summary = "Positive: " + str(positive_reviews)
summary = summary + ", Negative: " + str(negative_reviews)
summary = summary + ", Neutral: " + str(neutral_reviews)
print(summary)
report.write(summary + "\n")
report.close()
