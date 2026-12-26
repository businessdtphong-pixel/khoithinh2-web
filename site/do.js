const TA = document.documentElement.lang === 'en';     // trang tiếng Anh nằm trong /en/

// Đổi ngôn ngữ: hai bản cùng bố cục, nên mở bản kia ở đúng chỗ khách đang xem, đúng đôi giày đang chọn
(() => {
  const KHOA = 'kt2-cho-dang-xem', MEP = 72, muc = [...document.querySelectorAll('main section')];
  let x = null;
  try { x = JSON.parse(sessionStorage.getItem(KHOA)); sessionStorage.removeItem(KHOA); } catch {}
  if (x && Date.now() - x.luc < 2e4) {
    if (x.giay && window.ghi) ghi(x.giay);
    const ve = () => { const r = muc[x.i]?.getBoundingClientRect(); if (r) scrollTo({ top: scrollY + r.top + r.height * x.phan - MEP, behavior: 'instant' }); };
    if (x.i >= 0) { ve(); document.fonts?.ready.then(ve); }
  }
  document.querySelector('.nn')?.addEventListener('click', () => {
    const i = muc.findLastIndex(m => m.getBoundingClientRect().top <= MEP), r = muc[i]?.getBoundingClientRect();
    try { sessionStorage.setItem(KHOA, JSON.stringify({ i: scrollY < 40 ? -1 : i, phan: r ? (MEP - r.top) / r.height : 0, giay: document.querySelector('.tang-duoi [aria-pressed=true]')?.dataset.chon, luc: Date.now() })); } catch {}
  });
})();

// Giờ mở cửa ở đầu trang, tính theo giờ Việt Nam dù máy khách đặt múi giờ nào
(() => {
  const o = document.querySelector('[data-gio]'), NGHI = [], MO = 8 * 60, DONG = 21 * 60 + 30;
  if (!o) return;
  const lich = ms => new Date(ms + 7 * 36e5).toISOString();        // Việt Nam luôn là UTC+7
  const xem = () => {
    const t = Date.now(), s = lich(t), phut = s.slice(11, 13) * 60 + +s.slice(14, 16), nghi = n => NGHI.includes(lich(t + n * 864e5).slice(0, 10));
    o.textContent = nghi(0) ? (TA ? 'The store is closed today' : 'Hôm nay cửa hàng nghỉ')
      : phut < MO ? (TA ? 'Opens at 8:00 AM this morning' : 'Mở cửa lúc 08:00 sáng nay')
      : phut < DONG ? (TA ? 'Open now until 9:30 PM' : 'Đang mở cửa đến 21:30')
      : nghi(1) ? (TA ? 'Closed now, and all day tomorrow' : 'Đã đóng cửa, mai cửa hàng nghỉ')
      : TA ? 'Closed, opens 8:00 AM tomorrow' : 'Đã đóng cửa, mở lại 08:00 sáng mai';
  };
  xem(); setInterval(xem, 6e4);
})();

// Google Analytics: chỉ tải sau khi khách bấm Đồng ý. Bấm Không thì không có gì được tải hay gửi đi.
(() => {
  const MA = 'G-D9H596G532', KHOA = 'kt2-cookie', THAT = location.hostname === 'khoithinh2.vn';   // chỉ gửi số từ trang thật
  const MOT_NAM = 365 * 864e5;
  let chon = null, daTai = false;
  try { const c = JSON.parse(localStorage.getItem(KHOA)); if (c && Date.now() - c.luc < MOT_NAM) chon = c.dongY; } catch {}
  if (chon === null && navigator.globalPrivacyControl) chon = false;     // trình duyệt đã báo sẵn là không muốn

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }

  function bat() {
    window['ga-disable-' + MA] = false;
    if (daTai) return;
    daTai = true;
    gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    gtag('js', new Date());
    gtag('config', MA, { allow_google_signals: false, allow_ad_personalization_signals: false, cookie_expires: MOT_NAM / 1000 });
    if (!THAT) return;
    const s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + MA;
    document.head.append(s);
  }
  function tat() {
    window['ga-disable-' + MA] = true;
    document.cookie.split('; ').map(c => c.split('=')[0]).filter(t => t.startsWith('_ga')).forEach(t => {
      for (const d of ['', '; domain=.' + location.hostname]) document.cookie = `${t}=; path=/; max-age=0${d}`;
    });
  }

  let o = null, nutMo = null;
  function dong(dongY) {
    chon = dongY;
    try { localStorage.setItem(KHOA, JSON.stringify({ dongY, luc: Date.now() })); } catch {}
    dongY ? bat() : tat();
    o.remove(); o = null; document.body.classList.remove('co-xp');
    if (nutMo) nutMo.focus({ preventScroll: true });
    nutMo = null;
  }
  function hoi() {
    if (o) return;
    o = document.createElement('div');
    o.className = 'xp'; o.setAttribute('role', 'region'); o.setAttribute('aria-label', TA ? 'Cookie permission' : 'Xin phép dùng cookie');
    o.innerHTML = TA ? '<p>May Khôi Thịnh 2 use Google cookies to count page views? <a href="/en/policies.html#cookie">Learn more</a></p><button type="button" class="nut nut-vien">No</button><button type="button" class="nut nut-vien">Agree</button>'
      : '<p>Cho Khôi Thịnh 2 dùng cookie của Google để đếm lượt xem trang nhé? <a href="/chinh-sach.html#cookie">Tìm hiểu</a></p><button type="button" class="nut nut-vien">Không</button><button type="button" class="nut nut-vien">Đồng ý</button>';
    const [k, c] = o.querySelectorAll('button');
    k.onclick = () => dong(false); c.onclick = () => dong(true);
    document.querySelector('.skip').after(o); document.body.classList.add('co-xp');
  }

  if (chon) bat(); else if (chon === null) hoi();
  document.addEventListener('click', e => {
    const mo = e.target.closest('.mo-xp');
    if (mo) { hoi(); nutMo = mo; o.querySelector('button').focus({ preventScroll: true }); return; }
    const a = e.target.closest('a[href]');
    if (!a || !chon) return;
    const h = a.href;
    const ten = a.matches('.nn') ? 'bam_doi_ngon_ngu' : h.startsWith('tel:') ? 'bam_goi' : h.includes('zalo.me/') ? 'bam_zalo' : h.includes('/maps/dir/') ? 'bam_chi_duong' : h.includes('/maps/search/') ? 'bam_ban_do' : h.includes('facebook.com/') ? 'bam_facebook' : h.includes('tiktok.com/') ? 'bam_tiktok' : h.includes('shopee.vn/') ? 'bam_shopee' : '';
    if (ten) gtag('event', ten, { vi_tri: a.closest('.ghe') ? 'dong_dia_chi' : a.closest('.trang-loi main') ? 'trang_loi' : a.closest('.dau') ? 'dau_trang' : a.closest('.day') ? 'thanh_duoi' : a.closest('footer') ? 'chan_trang' : 'noi_dung' });
  });
})();
