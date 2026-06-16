// SPA Router para Django CRM sin recargas de página
document.addEventListener('DOMContentLoaded', () => {
    // Interceptar clicks en enlaces con data-spa
    document.body.addEventListener('click', (e) => {
        const link = e.target.closest('a[data-spa]');
        if (link) {
            e.preventDefault();
            const url = link.getAttribute('href');
            navigateTo(url);
        }
    });

    // Interceptar envíos de formularios dentro del SPA
    document.body.addEventListener('submit', (e) => {
        const form = e.target.closest('form[data-spa]');
        if (form) {
            e.preventDefault();
            submitFormSpa(form);
        }
    });

    // Manejar el historial del navegador (botón atrás/adelante)
    window.addEventListener('popstate', () => {
        loadSpaContent(window.location.pathname);
    });
});

function navigateTo(url) {
    loadSpaContent(url).then(success => {
        if (success) {
            window.history.pushState({}, '', url);
        }
    });
}

function loadSpaContent(url) {
    const contentDiv = document.getElementById('spa-content');
    if (!contentDiv) return Promise.resolve(false);

    return fetch(url, {
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
    .then(response => {
        if (response.redirected) {
            const redirectUrl = new URL(response.url).pathname;
            window.history.pushState({}, '', redirectUrl);
            return loadSpaContent(redirectUrl);
        }
        return response.text().then(html => {
            contentDiv.innerHTML = html;
            // Re-ejecutar scripts si existen
            const scripts = contentDiv.querySelectorAll('script');
            scripts.forEach(oldScript => {
                const newScript = document.createElement('script');
                Array.from(oldScript.attributes).forEach(attr => newScript.setAttribute(attr.name, attr.value));
                newScript.appendChild(document.createTextNode(oldScript.innerHTML));
                oldScript.parentNode.replaceChild(newScript, oldScript);
            });
            return true;
        });
    })
    .catch(error => {
        console.error('Error cargando SPA content:', error);
        return false;
    });
}

function submitFormSpa(form) {
    const url = form.getAttribute('action') || window.location.pathname;
    const method = form.getAttribute('method') || 'POST';
    const formData = new FormData(form);
    const contentDiv = document.getElementById('spa-content');

    let body = formData;
    if (method.toUpperCase() === 'GET') {
        const params = new URLSearchParams(formData).toString();
        navigateTo(`${url}?${params}`);
        return;
    }

    fetch(url, {
        method: method,
        body: body,
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
    .then(response => {
        if (response.redirected) {
            const redirectUrl = new URL(response.url).pathname;
            navigateTo(redirectUrl);
        } else {
            response.text().then(html => {
                contentDiv.innerHTML = html;
            });
        }
    })
    .catch(error => {
        console.error('Error al enviar formulario SPA:', error);
    });
}
