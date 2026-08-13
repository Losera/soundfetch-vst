#include <soundfetch/HelperEndpoint.h>

#include <iostream>

int main() {
  const soundfetch::HelperEndpoint endpoint;
  if (!endpoint.isLoopback()) {
    std::cerr << "default endpoint must be loopback\n";
    return 1;
  }
  if (endpoint.urlFor("v1/health").toString(false) !=
      "http://127.0.0.1:37373/v1/health") {
    std::cerr << "unexpected health URL\n";
    return 1;
  }
  return 0;
}
