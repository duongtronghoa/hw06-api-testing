const { Server } = require('node:net');
const listen = Server.prototype.listen;
Server.prototype.listen = function (port, ...args) {
  if (port === 3000) return listen.call(this, port, '127.0.0.1', ...args);
  return listen.call(this, port, ...args);
};
