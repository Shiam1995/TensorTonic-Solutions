def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    
    # Write code here

    my_dict = {}

    for sentence in sentences:
        for word in sentence:
            if word in my_dict:
                my_dict[word]+=1
            else:
                my_dict[word] = 1

    return my_dict
            
    pass