import { test } from 'node:test'; import assert from 'node:assert/strict'; import { render } from '../src/app.js';
test('home has the paper title',()=>assert.ok(render('en',{title:'Wind notes',status:'published',division:'energy'}).includes('Wind notes')));
