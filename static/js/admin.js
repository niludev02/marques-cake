const menuToggle = document.getElementById('menuToggle');
const sidebar = document.getElementById('sidebar');
const sidebarOverlay = document.getElementById('sidebarOverlay');

function setMenu(open) {
    sidebar.classList.toggle('open', open);
    sidebarOverlay.classList.toggle('open', open);
    menuToggle.setAttribute('aria-expanded', String(open));
}

if (menuToggle) {
    menuToggle.addEventListener('click', () => {
        setMenu(!sidebar.classList.contains('open'));
    });
}

if (sidebarOverlay) {
    sidebarOverlay.addEventListener('click', () => setMenu(false));
}
