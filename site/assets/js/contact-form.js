// ============================================================
// RSL Inc. website - contact-form.js
// ------------------------------------------------------------
// 2026-12-31  Original creation: contact form pop-up and sending via Web3Forms
// ============================================================
// The form itself lives in contact.html (#contact-form). On other pages, any button that links
// to contact.html opens that same form in a pop-up. Without JavaScript the buttons just go to
// contact.html. Setup steps: docs/06-contact-form.md
(function () {
  var SEND_TIMEOUT_MS = 20000;

  // Returns the clicked contact button, or null. Pages in subfolders link to ../contact.html.
  function contactButton(event) {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) { return null; }
    return event.target.closest('a.btn[href$="contact.html"]');
  }

  function setUpForm(panel) {
    var form = panel.querySelector('form');
    var error = panel.querySelector('.contact-form__error');
    var thanks = panel.querySelector('.contact-form__thanks');
    var button = form.querySelector('button[type="submit"]');
    var buttonLabel = button.textContent;

    function showError(text) {
      error.textContent = text;
      error.hidden = false;
    }

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (button.disabled) { return; }
      error.hidden = true;
      if (!form.elements.access_key.value) {
        showError('This form is not connected to email yet, so nothing was sent.');
        return;
      }

      button.disabled = true;
      button.textContent = 'Sending…';
      var abort = new AbortController();
      var timer = setTimeout(function () { abort.abort(); }, SEND_TIMEOUT_MS);

      fetch(form.action, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(Object.fromEntries(new FormData(form))),
        signal: abort.signal
      }).then(function (response) {
        if (!response.ok) { throw new Error('Form service returned ' + response.status); }
        form.reset();
        form.hidden = true;
        thanks.hidden = false;
        thanks.focus();
      }).catch(function (err) {
        console.error(err);
        showError('We could not confirm that your message was sent. Your text is still here, so please try again in a moment.');
      }).then(function () {
        clearTimeout(timer);
        button.disabled = false;
        button.textContent = buttonLabel;
      });
    });

    return {
      reset: function () {
        if (form.hidden) { form.hidden = false; thanks.hidden = true; }
        error.hidden = true;
      }
    };
  }

  // On contact.html the form is already on the page.
  var inline = document.getElementById('contact-form');
  if (inline) {
    var inlineForm = setUpForm(inline);
    document.addEventListener('click', function (event) {
      if (!contactButton(event)) { return; }
      event.preventDefault();
      inlineForm.reset();
      inline.querySelector('[name="name"]').focus();
    });
    return;
  }

  if (!window.HTMLDialogElement) { return; }

  var popup = null; // promise for { dialog, form }, created on first use

  function buildPopup(contactUrl) {
    return fetch(contactUrl).then(function (response) {
      if (!response.ok) { throw new Error('contact.html returned ' + response.status); }
      return response.text();
    }).then(function (html) {
      var panel = new DOMParser().parseFromString(html, 'text/html').getElementById('contact-form');
      // Links in the form are written relative to contact.html, not to the page showing the pop-up.
      panel.querySelectorAll('a[href]').forEach(function (a) {
        a.href = new URL(a.getAttribute('href'), contactUrl).href;
      });
      var dialog = document.createElement('dialog');
      dialog.className = 'contact-dialog';
      dialog.setAttribute('aria-labelledby', 'contact-form-title');

      var close = document.createElement('button');
      close.type = 'button';
      close.className = 'contact-dialog__close';
      close.setAttribute('aria-label', 'Close');
      close.textContent = '\u00d7';
      close.addEventListener('click', function () { dialog.close(); });

      dialog.append(close, document.adoptNode(panel));
      // A press that starts on the backdrop closes the pop-up; typed text is kept.
      dialog.addEventListener('mousedown', function (event) {
        if (event.target === dialog) { dialog.close(); }
      });
      document.body.append(dialog);
      return { dialog: dialog, form: setUpForm(panel) };
    });
  }

  document.addEventListener('click', function (event) {
    var link = contactButton(event);
    if (!link) { return; }
    event.preventDefault();
    popup = popup || buildPopup(link.href);
    popup.then(function (p) {
      if (p.dialog.open) { return; }
      p.form.reset();
      p.dialog.showModal();
      p.dialog.querySelector('[name="name"]').focus();
    }).catch(function (err) {
      console.error(err);
      window.location.href = link.href;
    });
  });
})();
