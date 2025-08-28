function handler(event) {
  var request = event.request;
  var uri = request.uri;
  
  // Skip processing for API routes
  if (uri.startsWith('/crm-api') || uri.startsWith('/transact-api')) {
    return request;
  }
  
  // Define static file extensions that should be served directly
  var staticFileExtensions = [
    '.js',
    '.css',
    '.png',
    '.jpg',
    '.jpeg',
    '.gif',
    '.ico',
    '.svg',
    '.woff',
    '.woff2',
    '.ttf',
    '.eot'
  ];
  
  // Check if the URI matches any of the static file extensions
  var isStaticFile = staticFileExtensions.some(function(ext) {
    return uri.toLowerCase().endsWith(ext);
  });
  
  // If it's not a static file, redirect to index.html
  if (!isStaticFile) {
    request.uri = '/index.html';
  }
  
  return request;
}