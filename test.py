string = "asdfl;aeji2350917359fkbmxf8-69082-4968()_(*%(Q&^(jk;lasdfj6595"
letters = list(string)
new_string = []
for i in letters:
    if i.isalpha() is True:
        new_string.append(i)
    else:
        continue
print(new_string)
