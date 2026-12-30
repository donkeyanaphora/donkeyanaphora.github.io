/* Dark mode toggle, shared by every page. */
(() => {
  const btn = document.getElementById('toggleDark');
  if (!btn) return;

  const root = document.documentElement;
  const KEY = 'theme';
  const isDark = () => root.classList.contains('theme-dark');
  const syncIcon = () => { btn.textContent = isDark() ? '☀️' : '🌙'; };

  // localStorage can throw when storage is blocked
  try { if (localStorage.getItem(KEY) === 'dark') root.classList.add('theme-dark'); } catch {}
  syncIcon();

  btn.addEventListener('click', () => {
    root.classList.toggle('theme-dark');
    syncIcon();
    try { localStorage.setItem(KEY, isDark() ? 'dark' : 'light'); } catch {}
  });
})();
