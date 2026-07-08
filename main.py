import socket

# تعریف پورت و هاست اجرا
HOST = "127.0.0.1" # localhost
PORT = int(input("ENTER PORT NUMBER: "))

# پیکربندی و اجرای سرور
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
running = True

# چاپ پیام اجرا
print(f"Server running on port {PORT}...")

# حلقه دریافت درخواست ها
while running:
    # دریافت و بررسی درخواست
    clinet, address = server.accept()
    request = clinet.recv(4096).decode()
    first_line_of_request = request.splitlines()[0]

    # چاپ لاگ درخواست
    print(f"\033[36mRequest {first_line_of_request}", end='')
    
    # تجزیه درخواست
    method, path, version = first_line_of_request.split()

    if method == "GET" and path == "/hello":
        # چاپ پیام موفقیت
        print("\033[32m -> 200 OK\033[0m")
        # تعریف وضعیت و متن جواب
        html = "<h1>Hello, World!</h1>"
        status = "200 OK"
    elif method == "GET" and path == "/shutdown":
        print("\033[31m **Shutting down...**\033[0m")
        html = "<p>Shutting down...</p>"
        status = "202 OK"
        running = False
    else:
        # چاپ پیام خطای 404
        print("\033[33m -> 404 Not Found\033[0m")
        # تعریف وضعیت و متن جواب
        html = "<h1>404 Not Found</h1>"
        status = "404 Not Found"
    
    # ساخت پاسخ
    response = (
        f"HTTP/1.1 {status}\r\n"
        "Content-Type: text/html; charset=UTF-8\r\n"
        f"Content-Length: {len(html.encode())}\r\n"
        "Connection: close\r\n"
        "\r\n"
        f"{html}"
    )

    # ارسال پاسخ
    clinet.sendall(response.encode("utf-8"))

    # بستن اتصال
    clinet.close()

server.close()
