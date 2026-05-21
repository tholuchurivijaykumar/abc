rom flask import FLASK
        app=FLASK(__name__)
@app.route("/")
def home();
        return "Hello from jenkins"
                if __name__=="__main__":
        app.run(host='0.0.0.0',port=5000)
