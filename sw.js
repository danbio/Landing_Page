// Service Worker simples para evitar erro 404
// Este arquivo é criado apenas para resolver o erro "Not Found: /sw.js"

console.log('Service Worker carregado - Landing Page Alvo Concursos');

// Event listener para instalação
self.addEventListener('install', function(event) {
    console.log('Service Worker instalado');
    self.skipWaiting();
});

// Event listener para ativação
self.addEventListener('activate', function(event) {
    console.log('Service Worker ativado');
    event.waitUntil(self.clients.claim());
});

// Event listener para fetch (opcional)
self.addEventListener('fetch', function(event) {
    // Não interceptar requisições - apenas registrar
    console.log('Fetch interceptado:', event.request.url);
});
