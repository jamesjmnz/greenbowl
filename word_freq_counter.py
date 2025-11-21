paragraph = "Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum."

splitted_paragraph = paragraph.split(" ")
repeated = {}

for word in splitted_paragraph:
    if word in repeated:
        repeated[word] += 1
    else:
        repeated[word] = 1





sorted_freq = sorted(repeated.items(), key=lambda x: x[1], reverse=True)

for key, value in sorted_freq:
    print(f"{key} - {value}")
