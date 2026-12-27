import re

def clean_text(s):
    s = re.sub(r'\s+', ' ', s)
    return(re.sub(r'[^A-Za-z0-9 \']', '', s))

def stats(text):
    words_list = [word.lower() for word in clean_text(text).split()]
    word_count = len(words_list)
    words_set = set(words_list)
    words_dic = {}
    for word in words_list: 
        words_dic[word] = words_dic.get(word, 0) + 1

    top_words = sorted(words_dic, key=words_dic.get, reverse=True)

    return { 'word_count': word_count, 'unique_count': len(words_set), 'top_words': top_words[:5] }

if __name__ == "__main__":
    print(stats("hello\nworld"))