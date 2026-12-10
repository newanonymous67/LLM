text = input("Enter a paragraph: ") 
text = text.lower() 
punctuation = ".,!?;:'\"" 
for symbol in punctuation: 
    text = text.replace(symbol, "") 
words = text.split() 
print("\n--- NLP TEXT ANALYZER ---") 
print("Total words:", len(words)) 
unique_words = set(words) 
print("Unique words:", len(unique_words)) 
print("\nWords:") 
for word in words: 
    print(word) 
frequency = {} 
for word in words: 
    if word in frequency: 
        frequency[word] += 1 
    else: 
        frequency[word] = 1 
print("\nWord Frequency:") 
for word in frequency: 
    print(word, ":", frequency[word]) 
most_common = "" 
highest_count = 0 
for word in frequency: 
    if frequency[word] > highest_count: 
        highest_count = frequency[word] 
        most_common = word 
print("\nMost frequent word:", most_common) 
print("Frequency:", highest_count) 
sentences = text.count(".") + text.count("!") + text.count("?") 
print("Number of sentences:", sentences) 
print("\nNLP analysis completed.")
