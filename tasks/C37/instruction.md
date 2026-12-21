After importing my November statement on a bad connection the balance is wrong: some payments are in the ledger twice. It doesn't happen on a good connection. Please fix it so this can't happen again, also if the import dies halfway and I start it again. Add a test for it.

`src/store.js` copies how the bank's server behaves, so don't change it.
