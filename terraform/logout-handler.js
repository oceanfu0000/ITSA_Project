function handler(event) {
  var response = {
    statusCode: 200,
    statusDescription: "OK",
    cookies: {
      "AWSELBAuthSessionCookie-0": {
        value: "",
        attributes: "Path=/; Domain=www.itsag1t3.com; Secure; HttpOnly; Max-Age=0; SameSite=None; Expires=Thu, 01 Jan 1970 00:00:00 GMT"
      },
      "AWSELBAuthSessionCookie-1": {
        value: "",
        attributes: "Path=/; Domain=www.itsag1t3.com; Secure; HttpOnly; Max-Age=0; SameSite=None; Expires=Thu, 01 Jan 1970 00:00:00 GMT"
      }
    }
  };

  return response;
}
