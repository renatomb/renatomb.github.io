(() => {
  const form = document.querySelector('#filtros');
  const cards = [...document.querySelectorAll('.evento')].sort((a, b) => a.dataset.start.localeCompare(b.dataset.start));
  const fold = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('pt-BR');
  const dateAt = (instant, zone) => new Intl.DateTimeFormat('sv-SE', {
    timeZone: zone, year: 'numeric', month: '2-digit', day: '2-digit'
  }).format(instant);
  const daysBetween = (a, b) => (Date.parse(b) - Date.parse(a)) / 86400000;
  const dimensions = card => {
    const d = card.dataset;
    return {
      categoria: JSON.parse(d.categories),
      local: [d.country === 'Brasil' ? 'Brasil' : 'Internacional', d.country, d.region, d.city].filter(Boolean),
      modalidade: [d.mode],
      entrada: [d.admission]
    };
  };
  for (const name of ['categoria', 'local', 'modalidade', 'entrada']) {
    const values = new Set(cards.flatMap(card => dimensions(card)[name]));
    for (const value of [...values].sort((a,b) => a.localeCompare(b, 'pt-BR'))) {
      form.elements[name].add(new Option(value, value));
    }
  }
  function restore() {
    const params = new URLSearchParams(location.search);
    for (const field of form.elements) {
      if (field.type === 'checkbox') field.checked = params.get(field.name) === field.value;
      else if (field.name) field.value = params.get(field.name) || '';
    }
  }
  function render() {
    const now = new Date();
    const query = fold(form.elements.q.value.trim());
    let count = 0;
    let next = null;
    for (const card of cards) {
      const d = card.dataset;
      const today = dateAt(now, d.zone);
      const archived = d.end < today || d.status !== 'Confirmado';
      document.querySelector(archived ? '#acervo' : '#proximos').append(card);
      const hasCall = !archived && d.status === 'Confirmado' && [...card.querySelectorAll('.cfp')].some(time => time.dateTime >= today);
      const matches = Object.entries(dimensions(card)).every(([name, values]) => !form.elements[name].value || values.includes(form.elements[name].value));
      card.hidden = !matches || (form.elements.cfp.checked && !hasCall) || !fold(card.textContent).includes(query);
      const labels = [];
      if (!card.hidden) {
        count++;
        if (!next && !archived && d.status === 'Confirmado') {
          next = card;
          labels.push(d.start <= today ? 'Em andamento' : 'Próximo da seleção');
        }
      }
      if (!archived && d.registration === 'Aberta' && d.close) {
        const remaining = daysBetween(today, d.close);
        if (remaining >= 0 && remaining <= 14) labels.push('Inscrições encerram em até 14 dias');
        if (remaining < 0) labels.push('Prazo informado encerrado');
      }
      card.querySelector('.alerta').textContent = labels.join(' · ');
    }
    document.querySelector('#resultado').textContent = count === 1 ? '1 evento encontrado.' : count + ' eventos encontrados.';
  }
  function update() {
    const url = new URL(location.href);
    for (const name of ['q','categoria','local','modalidade','entrada','cfp']) url.searchParams.delete(name);
    for (const [key, value] of new FormData(form)) if (value) url.searchParams.set(key, value);
    history.replaceState(null, '', url);
    render();
  }
  form.addEventListener('input', update);
  form.addEventListener('submit', event => { event.preventDefault(); update(); });
  form.addEventListener('reset', () => setTimeout(update));
  window.addEventListener('pageshow', () => { restore(); render(); });
  restore();
  render();
  form.hidden = false;
})();
