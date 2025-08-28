from flask import Flask, redirect, url_for, session
from flask_cors import CORS
from authlib.integrations.flask_client import OAuth
import os

app = Flask(__name__)
CORS(app)
app.secret_key = os.urandom(24)  # Use a secure random key in production
oauth = OAuth(app)

oauth.register(
  name='oidc',
  authority='https://cognito-idp.ap-southeast-1.amazonaws.com/ap-southeast-1_V31m5METd',
  client_id='6mqrf3b4gbfrvpa8vshsdkgvod',
  client_secret='14a9ojhru0te8up0pqsnmtb0fonlv6m2v09rncr4vtu17k5o3ufs',
  server_metadata_url='https://cognito-idp.ap-southeast-1.amazonaws.com/ap-southeast-1_V31m5METd/.well-known/openid-configuration',
  client_kwargs={'scope': 'phone openid email'}
)
@app.route('')
def index():
    user = session.get('user')
    if user:
        return  f'Hello, {user["email"]}. <a href="localhost/logout">Logout</a>'
    else:
        return f'Welcome! Please <a href="localhost/login">Login</a>.'
@app.route('/login')
def login():
    # Alternate option to redirect to /authorize
    # redirect_uri = url_for('authorize', _external=True)
    # return oauth.oidc.(redirauthorize_redirectect_uri)
    return oauth.oidc.authorize_redirect('https://d84l1y8p4kdic.cloudfront.net')
@app.route('/authorize')
def authorize():
    token = oauth.oidc.authorize_access_token()
    user = token['userinfo']
    session['user'] = user
    return redirect(url_for('index'))
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)