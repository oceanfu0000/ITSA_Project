from flask import Flask
app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    return 'I am the Transaction Service. You want path: %s' % path

@app.route('/transact-api/v1/health', methods=['GET'])
def health_check():
    return "'status': 'healthy'", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
