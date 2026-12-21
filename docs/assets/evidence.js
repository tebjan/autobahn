function initializeEvidence() {
  document.querySelectorAll('[data-table-tools]:not([data-initialized])').forEach((tools) => {
    tools.dataset.initialized = 'true';
    const table = tools.nextElementSibling.querySelector('[data-measurements]');
    const rows = [...table.tBodies[0].rows];
    const input = tools.querySelector('input');
    const count = tools.querySelector('[data-table-count]');
    const indexed = rows.map((row) => row.textContent.toLowerCase());
    function filter() {
      const terms = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      let visible = 0;
      rows.forEach((row, index) => {
        row.hidden = !terms.every((term) => indexed[index].includes(term));
        if (!row.hidden) visible += 1;
      });
      count.textContent = `${visible} of ${rows.length} measurements`;
    }
    input.addEventListener('input', filter);
    tools.hidden = false;
    filter();
  });
}
initializeEvidence();
document.addEventListener('autobahn:navigate', initializeEvidence);
