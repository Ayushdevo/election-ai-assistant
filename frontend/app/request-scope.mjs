// A conversation can have one pending request. Finishing an abandoned
// request must never unlock or update the new conversation.
export function createRequestScope() {
  /** @type {AbortController | null} */
  let active = null
  return {
    start() {
      if (active) return null
      active = new AbortController()
      return active
    },
    /** @param {AbortController} request */
    isCurrent(request) {
      return active !== null && active === request
    },
    /** @param {AbortController} request */
    finish(request) {
      if (active === null || active !== request) return false
      active = null
      return true
    },
    cancel() {
      const request = active
      active = null
      request?.abort()
    },
  }
}
