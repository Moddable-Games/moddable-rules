const toc = document.getElementById('toc');
if (toc) {
  const h2s = document.querySelectorAll('.content h2');
  const hasH2s = h2s.length > 0;
  const headings = hasH2s
    ? document.querySelectorAll('.content h2, .content h3')
    : document.querySelectorAll('.content h3');

  if (headings.length > 0) {
    const list = document.createElement('ul');
    const links = [];
    let currentH2Li = null;
    let currentSubList = null;

    headings.forEach((h, i) => {
      const id = h.id || 'section-' + i;
      h.id = id;

      const a = document.createElement('a');
      a.href = '#' + id;
      a.textContent = h.textContent;
      links.push({ a, id });

      if (!hasH2s || h.tagName === 'H2') {
        const li = document.createElement('li');
        li.appendChild(a);
        list.appendChild(li);
        currentH2Li = li;
        currentSubList = null;
      } else {
        if (!currentSubList) {
          currentSubList = document.createElement('ul');
          (currentH2Li || list).appendChild(currentSubList);
        }
        const li = document.createElement('li');
        li.appendChild(a);
        currentSubList.appendChild(li);
      }
    });

    const title = document.createElement('div');
    title.className = 'toc-title';
    title.textContent = 'Contents';
    toc.appendChild(title);
    toc.appendChild(list);

    let activeLink = null;

    function setActive(id) {
      if (activeLink) activeLink.classList.remove('active');
      const match = links.find(l => l.id === id);
      if (match) {
        match.a.classList.add('active');
        activeLink = match.a;
      }
    }

    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          setActive(entry.target.id);
        }
      }
    }, {
      rootMargin: '-80px 0px -60% 0px',
      threshold: 0
    });

    headings.forEach(h => observer.observe(h));

    links.forEach(({ a, id }) => {
      a.addEventListener('click', () => setActive(id));
    });

    buildCompactContents(list);
  }
}

// Below the width where the sidebar fits, the same contents open from a
// floating button into a dialog (Esc, the close button or the backdrop close it).
function buildCompactContents(list) {
  const dialog = document.createElement('dialog');
  dialog.className = 'toc-dialog';
  dialog.setAttribute('aria-label', 'On this page');

  const header = document.createElement('div');
  header.className = 'toc-dialog-header';

  const title = document.createElement('div');
  title.className = 'toc-title';
  title.textContent = 'On this page';

  const close = document.createElement('button');
  close.type = 'button';
  close.className = 'toc-dialog-close';
  close.setAttribute('aria-label', 'Close');
  close.textContent = '\u00d7';
  close.addEventListener('click', () => dialog.close());

  header.append(title, close);

  const copy = list.cloneNode(true);
  copy.addEventListener('click', (event) => {
    if (event.target.closest('a')) dialog.close();
  });

  dialog.append(header, copy);

  // A click on the backdrop lands on the dialog element itself
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });

  const toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'toc-toggle';
  toggle.setAttribute('aria-label', 'On this page');
  toggle.setAttribute('aria-haspopup', 'dialog');
  for (let i = 0; i < 3; i++) {
    const bar = document.createElement('span');
    bar.className = 'toc-toggle-bar';
    toggle.appendChild(bar);
  }
  toggle.addEventListener('click', () => {
    const current = document.querySelector('.toc a.active');
    copy.querySelectorAll('a.active').forEach(a => a.classList.remove('active'));
    if (current) {
      const match = copy.querySelector('a[href="' + current.getAttribute('href') + '"]');
      if (match) match.classList.add('active');
    }
    dialog.showModal();
    const active = copy.querySelector('a.active');
    if (active) active.scrollIntoView({ block: 'center' });
  });

  document.body.append(toggle, dialog);
}
