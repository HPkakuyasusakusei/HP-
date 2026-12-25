// ハンバーガーメニューの開閉のみを担当する最小限のスクリプト
(function () {
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('siteNav');
  if (!toggle || !nav) return;

  function closeNav() {
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'メニューを開く');
  }

  function openNav() {
    nav.classList.add('is-open');
    toggle.setAttribute('aria-expanded', 'true');
    toggle.setAttribute('aria-label', 'メニューを閉じる');
  }

  toggle.addEventListener('click', function () {
    var isOpen = nav.classList.contains('is-open');
    if (isOpen) { closeNav(); } else { openNav(); }
  });

  // ナビ内のリンクをタップしたら自動で閉じる（モバイルでの回遊性のため）
  nav.querySelectorAll('a').forEach(function (link) {
    link.addEventListener('click', closeNav);
  });

  // デスクトップ幅にリサイズされたら開閉状態をリセット
  window.addEventListener('resize', function () {
    if (window.innerWidth >= 1024) { closeNav(); }
  });
})();
