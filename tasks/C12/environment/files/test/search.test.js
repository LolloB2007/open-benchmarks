import {test} from 'node:test';import assert from 'node:assert/strict';import {searchPublications} from '../src/search.js';import {publications} from '../src/catalogue.js';
test('English title search',()=>assert.equal(searchPublications(publications,'solar').length,1));
