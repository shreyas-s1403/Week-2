def clean_text(text):
    text=text.strip().lower()
    ans=''
    for i in range(len(text)):
        if (text[i] not in  ".,!?;:'\""):
            if ((i>0) and (text[i]==' ' and text[i-1]!=' ')) or text[i]!=' ':
                ans+=text[i]
    return ans

def count_words(s):
    s=clean_text(s)
    count={}
    for i in s.split():
        if i not in count:
            count[i]=1
        else:
            count[i]+=1
    return count

def top_words(text, n):
    count = count_words(text)
    words = sorted(count.items(), key=lambda x: x[1], reverse=True)
    return words[:n]

s="AI is fun and AI is new and AI is here"
print(count_words(s))
print(top_words(s, 2))

