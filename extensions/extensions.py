f_name = input("File name: ").lower()
match f_name:
    case ".gif" in:
        print("image/gif")
    case ".jpg" | ".jpeg":
        print("image/jpg")
    case ".png":
        print("image/png")
    case ".pdf":
        print("image/pdf")
    case ".txt":
        print("image/txt")
    case ".zip":
        print("image/zip")
    case _:
        print("application/octet-stream")