'''
Write a Python program that reads a social media post and displays all hashtags present in it.
Input: Learning #Python and #AI at #SNUChennai
Output: #Python #AI #SNUChennai
'''

post = input("Enter post: ")
hashtags = [word for word in post.split() if word.startswith("#") and len(word) > 1]
print(" ".join(hashtags))
