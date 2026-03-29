/* Cache estático — app funciona offline após o 1.º carregamento (HTTPS ou localhost). */
const CACHE_NAME = "uk-theory-practice-v1";

function base() {
  return new URL("./", self.location).href;
}

function u(path) {
  return new URL(path, base()).href;
}

const PRECACHE = [
  u("index.html"),
  u("public/styles.css"),
  u("public/app.js"),
  u("public/questions.js"),
  u("manifest.webmanifest"),
  u("icon.svg"),
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  event.respondWith(
    caches.match(req).then((hit) => {
      if (hit) return hit;
      if (req.mode === "navigate") {
        return caches.match(u("index.html"));
      }
      return fetch(req).catch(() => caches.match(u("index.html")));
    })
  );
});
