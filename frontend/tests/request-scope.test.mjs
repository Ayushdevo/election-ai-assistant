import assert from 'node:assert/strict'
import { test } from 'node:test'
import { createRequestScope } from '../app/request-scope.mjs'

test('chat, timeline and quiz share one pending request slot', () => {
  const requests = createRequestScope()
  const pending = requests.start()
  assert.ok(pending)
  assert.equal(requests.start(), null)
  assert.equal(requests.isCurrent(pending), true)
  assert.equal(requests.finish(pending), true)
  assert.ok(requests.start())
})

test('changing country cancels stale work without clearing a new request', () => {
  const requests = createRequestScope()
  const first = requests.start()
  requests.cancel()
  assert.equal(first.signal.aborted, true)
  const current = requests.start()
  assert.equal(requests.isCurrent(first), false)
  assert.equal(requests.finish(first), false)
  assert.equal(requests.isCurrent(current), true)
  assert.equal(current.signal.aborted, false)
})


test('the empty slot is never a valid request handle', () => {
  const requests = createRequestScope()
  assert.equal(requests.isCurrent(null), false)
  assert.equal(requests.finish(null), false)
  const pending = requests.start()
  assert.equal(requests.finish(null), false)
  assert.equal(requests.isCurrent(pending), true)
  requests.cancel()
  assert.equal(requests.isCurrent(null), false)
  assert.equal(requests.finish(null), false)
})
