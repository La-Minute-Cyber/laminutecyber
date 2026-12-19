(() => {
  const lists = document.querySelectorAll('[data-editorial-list]');

  lists.forEach((list) => {
    const buttons = Array.from(list.querySelectorAll('[data-editorial-filter]'));
    const items = Array.from(list.querySelectorAll('[data-editorial-item]'));
    const years = Array.from(list.querySelectorAll('[data-editorial-year]'));
    const empty = list.querySelector('[data-editorial-empty]');

    const applyFilter = (requestedFilter, updateUrl = true) => {
      const filter = ['all', 'dossier', 'news'].includes(requestedFilter) ? requestedFilter : 'all';
      let visibleCount = 0;

      buttons.forEach((button) => {
        button.setAttribute('aria-pressed', String(button.dataset.editorialFilter === filter));
      });

      items.forEach((item) => {
        const visible = filter === 'all' || item.dataset.format === filter;
        item.hidden = !visible;
        if (visible) visibleCount += 1;
      });

      years.forEach((year) => {
        const hasVisibleItem = Array.from(year.querySelectorAll('[data-editorial-item]')).some((item) => !item.hidden);
        year.hidden = !hasVisibleItem;
      });

      if (empty) empty.hidden = visibleCount !== 0;

      if (updateUrl) {
        const url = new URL(window.location.href);
        if (filter === 'all') {
          url.searchParams.delete('format');
        } else {
          url.searchParams.set('format', filter);
        }
        window.history.replaceState({}, '', url);
      }
    };

    buttons.forEach((button) => {
      button.addEventListener('click', () => applyFilter(button.dataset.editorialFilter));
    });

    const initialFilter = new URLSearchParams(window.location.search).get('format') || 'all';
    applyFilter(initialFilter, false);
  });
})();
