def main():
    user_inp = input("tell me what makes you happy or sad: ")
    converted = convert(user_inp)
    print(converted)

def convert(face_param):
    face_output = face_param.replace(":)","🙂").replace(":(","🙁")
    return face_output

main()
