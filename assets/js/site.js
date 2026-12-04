(function () {
  // Menu móvel
  var btn = document.querySelector('.hamburger');
  var menu = document.querySelector('.menu');
  if (btn && menu) {
    btn.addEventListener('click', function () {
      var aberto = menu.classList.toggle('aberto');
      btn.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
    menu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { menu.classList.remove('aberto'); btn.setAttribute('aria-expanded', 'false'); });
    });
  }
  document.querySelectorAll('.sub > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var s = b.parentElement;
      var aberto = s.classList.toggle('aberto');
      b.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  });

  // Revelar ao rolar
  var alvos = document.querySelectorAll('.revela');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    alvos.forEach(function (el) { io.observe(el); });
  } else { alvos.forEach(function (el) { el.classList.add('visto'); }); }

  // Origem do lead (UTM) em campos ocultos
  var q = new URLSearchParams(location.search);
  document.querySelectorAll('form.lead').forEach(function (f) {
    ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) {
      var i = f.querySelector('input[name="' + k + '"]');
      if (i) i.value = q.get(k) || '';
    });
  });

  // Pré-seleção da linha vinda de um link (?linha=)
  var linha = q.get('linha');
  if (linha) {
    var sel = document.querySelector('#contato select[name="linha_interesse"]');
    if (sel) sel.value = linha;
  }

  // Envio: o script do RD Station captura o formulário (id = identificador da conversão).
  document.querySelectorAll('form.lead').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ret = f.querySelector('.retorno');
      if (f.querySelector('.mel').value) return; // robô
      if (!f.checkValidity()) {
        f.reportValidity();
        return;
      }
      var b = f.querySelector('button[type="submit"]');
      b.disabled = true; b.textContent = 'Enviando...';
      setTimeout(function () {
        ret.className = 'retorno ok';
        ret.textContent = 'Recebemos seu contato. Um consultor da ELO vai falar com você no horário comercial.';
        f.reset();
        b.disabled = false; b.textContent = 'Enviar';
      }, 900);
    });
  });

  var ano = document.getElementById('ano');
  if (ano) ano.textContent = new Date().getFullYear();
})();
