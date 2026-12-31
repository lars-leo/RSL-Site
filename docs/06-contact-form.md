# Week 6: contact form

Every "Get in touch" style button opens the form as a pop-up. The same form is on `site/contact.html`,
which is the only place to edit its fields or wording. Visitors without JavaScript go to that page.

Fields: name, email, phone (optional), "Briefly describe your issue".

## Connecting it to email (one time)

GitHub Pages cannot send email, so [Web3Forms](https://web3forms.com/) delivers the messages.
Until a key is added, the form says it is not connected and sends nothing.

1. Go to https://web3forms.com/ and create an access key using the address that should receive messages.
   Web3Forms emails the key to that address, so its owner has to do this step or forward the key.
2. In `site/contact.html`, put the key between the quotes of `name="access_key" value=""`.
   The key is designed to be visible in the page. It is not a password.
3. After the change is live, send one test message and check the inbox, including spam.

Free plan, checked 2026-12-31: 250 messages a month, one recipient.

## Changing the form files

`contact-form.css` and `contact-form.js` have their own `?v=` tag in each page. Change it when either file changes.
