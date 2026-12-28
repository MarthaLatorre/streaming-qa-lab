import http from "k6/http";
import { check, sleep } from "k6";

const BASE_URL = __ENV.BASE_URL || "http://localhost:8000";

export const options = {
  stages: [
    { duration: "10s", target: 10 }, // ramp up
    { duration: "20s", target: 10 }, // steady load
    { duration: "5s", target: 0 }, // ramp down
  ],
  // Quality gate: k6 exits with an error if any threshold is not met.
  thresholds: {
    http_req_duration: ["p(95)<300"],
    http_req_failed: ["rate<0.01"],
    checks: ["rate>0.99"],
  },
};

export default function () {
  const response = http.get(`${BASE_URL}/catalog?search=mar`);
  check(response, { "status is 200": (r) => r.status === 200 });
  sleep(1);
}
