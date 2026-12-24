from http.server import HTTPServer,SimpleHTTPRequestHandler

def start_server(host:str="0.0.0.0",port:int=8000):
    server_address=(host,port)
    httpd=HTTPServer(server_address,SimpleHTTPRequestHandler)
    print(f"HTTP服务器已启动，访问地址：http://{host}:{port}")
    print("按ctrl+c关闭服务器")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器关闭")
        httpd.server_close()