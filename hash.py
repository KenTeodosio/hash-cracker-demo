import hashlib

sports = ["soccer", "basketball", "football", "tennis",
    "baseball", "golf", "hockey", "swimming",
    "password123"]

target_hash = "308738b8195da46d65c96f4ee3909032e27c818d8a079bccb5a1ef62e8daaa45"


for word in sports:
    hashed_word = hashlib.sha256(word.encode()).hexdigest()

    if hashed_word == target_hash:
        print ("Password Has Been Cracked!")
        print ("Password is:", word)
        break
    else:
        print(word, "is not the password :( ")

else:
    print ("Password not found.")