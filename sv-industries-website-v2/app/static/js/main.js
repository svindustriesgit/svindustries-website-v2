document.getElementById('year').textContent = new Date().getFullYear();
const menuBtn = document.getElementById('menuBtn');
const sidenav = document.getElementById('sidenav');
if (menuBtn && sidenav) {
  menuBtn.addEventListener('click', () => {
    sidenav.classList.toggle('open');
  });
}
