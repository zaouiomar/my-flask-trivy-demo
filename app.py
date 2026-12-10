from flask import Flask
import requests

app = Flask(__name__)

# VULNERABILITY 3: Hardcoded Secret (Trivy flags this)
AWS_SECRET_KEY = "AKIAIOSFODNN7EXAMPLE"

@app.route('/')
def hello():
    return "Hello, insecure world!"

if __name__ == '__main__':
    # VULNERABILITY 4: Binding to 0.0.0.0 in debug mode (Trivy flags this in Docker)
    app.run(host='0.0.0.0', port=5000, debug=True)




# import os
# from flask import Flask
#
# app = Flask(__name__)
#
# # FIXED: Read from environment variable, not hardcoded
# AWS_SECRET_KEY = os.environ.get("AWS_SECRET_KEY")
#
# @app.route('/')
# def hello():
#     return "Hello, secure world!"
#
# if __name__ == '__main__':
#     # FIXED: debug=False
#     app.run(host='0.0.0.0', port=5000, debug=False)

