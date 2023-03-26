f_name = input("File name: ").lower()

if ".gif" in f_name:
    print("image/gif")
elif ".jpg" in f_name:
    print("image/jpeg")
elif ".jpeg" in f_name:
    print("image/jpeg")
elif ".png" in f_name:
    print("image/png")
elif ".pdf" in f_name:
    print("application/pdf")
elif ".txt" in f_name:
    print("text/plain")
elif ".zip" in f_name:
    print("application/zip")
else:
    print("application/octet-stream")