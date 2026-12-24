const D = JSON.parse(document.getElementById('du-lieu').textContent);
const lon = document.getElementById('doi-lon'), goc = document.getElementById('goc');
const nut = [...document.querySelectorAll('.tang-duoi button')];
const giam = matchMedia('(prefers-reduced-motion: reduce)');
let dang = 'c5387', luot = 0;

function ghi(ma) {
  const g = D[ma];
  dang = ma;
  nut.forEach(b => b.setAttribute('aria-pressed', b.dataset.chon === ma));
  document.querySelectorAll('[data-ma]').forEach(e => { e.textContent = g.ma; });
  document.querySelector('[data-ten]').textContent = g.ten;
  document.querySelector('[data-mota]').textContent = g.mota;
  Object.assign(lon, { src: g.lon, width: g.w, height: g.h, alt: `${g.ten}, mẫu ${g.ma}, nhìn nghiêng` });
  goc.innerHTML = g.goc.map(([f, alt]) => `<figure><img src="img/${f}-1000.webp" srcset="img/${f}-560.webp 560w, img/${f}-1000.webp 1000w" sizes="(max-width:800px) 82vw, 34vw" width="1000" height="1000" loading="lazy" alt="${alt}"></figure>`).join('');
  goc.scrollLeft = 0;
}

async function chon(ma) {
  if (ma === dang || !D[ma]) return;
  const l = ++luot, anh = new Image();
  anh.src = D[ma].lon;
  await anh.decode().catch(() => {});       // tải xong mới đổi, không chớp trắng
  if (l !== luot) return;                   // khách đã bấm đôi khác
  const nho = nut.find(b => b.dataset.chon === ma).querySelector('img');
  if (!document.startViewTransition || giam.matches) return ghi(ma);
  // đôi giày bay từ kệ dưới lên kệ trên
  lon.style.viewTransitionName = 'none'; nho.style.viewTransitionName = 'doi';
  const xong = () => { nho.style.viewTransitionName = ''; lon.style.viewTransitionName = ''; };
  const t = document.startViewTransition(() => { xong(); ghi(ma); });
  t.ready.catch(() => {}); t.finished.catch(() => {});
}

nut.forEach(b => b.addEventListener('click', () => chon(b.dataset.chon)));
document.querySelectorAll('.chan-hang a').forEach(a => a.addEventListener('click', () => { luot++; if (a.dataset.chon !== dang) ghi(a.dataset.chon); }));

// tên quầy sáng lên theo ảnh đang xem
const ten = new Map([...document.querySelectorAll('.tiem-ds li a')].map(a => [a.hash.slice(1), a]));
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) ten.forEach((a, id) => id === e.target.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
}), { rootMargin: '-50% 0px -50% 0px' });
document.querySelectorAll('.tiem-anh figure').forEach(f => io.observe(f));
