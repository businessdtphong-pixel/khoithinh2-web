const D = JSON.parse(document.getElementById('du-lieu').textContent);
const lon = document.getElementById('doi-lon'), goc = document.getElementById('goc');
const nut = [...document.querySelectorAll('.tang-duoi button')];
const giam = matchMedia('(prefers-reduced-motion: reduce)');
const EN = document.documentElement.lang === 'en', IMG = EN ? '/img/' : 'img/';   // bản tiếng Anh nằm trong /en/
let dang = 'c5387', luot = 0;

function ghi(ma) {
  const g = D[ma];
  dang = ma;
  nut.forEach(b => b.setAttribute('aria-pressed', b.dataset.chon === ma));
  document.querySelectorAll('[data-ma]').forEach(e => { e.textContent = g.ma; });
  document.querySelector('[data-ten]').textContent = g.ten;
  document.querySelector('[data-mota]').textContent = g.mota;
  Object.assign(lon, { src: g.lon, width: g.w, height: g.h, alt: EN ? `${g.ten}, model ${g.ma}, side view` : `${g.ten}, mẫu ${g.ma}, nhìn nghiêng` });
  goc.innerHTML = g.goc.map(([f, alt]) => `<figure><img src="${IMG}${f}-1000.webp" srcset="${IMG}${f}-560.webp 560w, ${IMG}${f}-1000.webp 1000w" sizes="(max-width:800px) 82vw, 34vw" width="1000" height="1000" loading="lazy" alt="${alt}"></figure>`).join('');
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
document.querySelectorAll('a[data-chon]').forEach(a => a.addEventListener('click', () => { luot++; if (a.dataset.chon !== dang) ghi(a.dataset.chon); }));

// tên quầy sáng lên theo ảnh đang xem
const ten = new Map([...document.querySelectorAll('.tiem-ds li a')].map(a => [a.hash.slice(1), a]));
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) ten.forEach((a, id) => id === e.target.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
}), { rootMargin: '-50% 0px -50% 0px' });
document.querySelectorAll('.tiem-anh figure').forEach(f => io.observe(f));

// giày cưới: nút lật từng bộ, số thứ tự chạy theo chỗ đang kéo tới
const dai = document.getElementById('cuoi-dai'), bo = [...dai.children], soBo = document.getElementById('cuoi-so'), lat = [...document.querySelectorAll('[data-lat]')];
let dich = null, hen;                       // bộ đang lướt tới, để bấm nhanh liên tiếp vẫn cộng dồn
const nghi = () => { clearTimeout(hen); hen = setTimeout(() => { dich = null; }, 250); };
const cho = b => b.offsetLeft - bo[0].offsetLeft;
const cuoiDai = () => dai.scrollLeft >= dai.scrollWidth - dai.clientWidth - 4;
const boDang = () => cuoiDai() ? bo.length - 1 : Math.max(0, bo.findLastIndex(b => cho(b) <= dai.scrollLeft + 40));
const capNhat = () => { const i = boDang(); if (soBo.textContent !== String(i + 1)) soBo.textContent = i + 1; lat[0].disabled = dai.scrollLeft < 4; lat[1].disabled = cuoiDai(); };
lat.forEach(n => n.addEventListener('click', () => {
  const k = Math.min(bo.length - 1, Math.max(0, (dich ?? boDang()) + Number(n.dataset.lat)));
  dich = k; nghi();
  dai.scrollTo({ left: cho(bo[k]), behavior: giam.matches ? 'auto' : 'smooth' });
}));
dai.addEventListener('scroll', () => { capNhat(); if (dich !== null) nghi(); }, { passive: true }); capNhat();
