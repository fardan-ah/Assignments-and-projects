f_name = input("File name: ").lower()

if ".gif" in f_name:
    f_name.removeprefix(".gif")
    print(f"{f_name}/gif")
elif ".jpg" in f_name:
    print("image/jpg")
elif ".jpeg" in f_name:
    print("image/jpg")
elif ".png" in f_name:
    print("image/png")
elif ".pdf" in f_name:
    print("image/pdf")
elif ".txt" in f_name:
    print("image/txt")
elif ".zip" in f_name:
    print("image/zip")
else:
    print("application/octet-stream")