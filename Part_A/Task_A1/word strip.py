def clean_text(text):
    text=text.strip().lower()
    ans=''
    for i in range(len(text)):
        if (text[i] not in  ".,!?;:'\""):
            if ((i>0) and (text[i]==' ' and text[i-1]!=' ')) or text[i]!=' ':
                ans+=text[i]
    return ans

text="  Hello,   World!!  Welcome to   AI.  "
print(clean_text(text))
