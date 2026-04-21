from src import create_app

app: Flask = create_app()

if __name__ == "__main__":
    app.run("127.0.0.1", 8080, False)
