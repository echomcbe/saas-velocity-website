// An app has no reload button. When the picture is lost, the game saves its place and this starts it again, twice at most in five minutes.
const KEY = 'homeisuphill.again';
document.getElementById('view').addEventListener('webglcontextlost', () => {
  let l = []; try { l = (JSON.parse(sessionStorage.getItem(KEY)) || []).filter(t => Date.now() - t < 3e5); } catch (e) { /* none yet */ }
  if (l.length > 1) return; sessionStorage.setItem(KEY, JSON.stringify([...l, Date.now()]));
  const go = () => setTimeout(() => location.reload(), 900); if (document.hidden) document.addEventListener('visibilitychange', go, { once: true }); else go();
});
