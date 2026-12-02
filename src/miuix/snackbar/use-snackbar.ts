import { onUnmounted, ref } from 'wevu'

export type SnackbarDuration = 'short' | 'long' | 'indefinite' | number
export type SnackbarResult = 'action' | 'dismissed'

export interface SnackbarOptions {
  actionLabel?: string
  withDismissAction?: boolean
  duration?: SnackbarDuration
}

export interface SnackbarDismiss {
  id: number
  direction?: 'left' | 'right'
}

export interface SnackbarEntry {
  id: number
  message: string
  actionLabel?: string
  withDismissAction: boolean
  exit: 'bottom' | 'left' | 'right' | null
}

export const snackbarColors = {
  containerColor: '#303030',
  contentColor: '#f0f0f0',
  actionContainerColor: '#3482ff',
  actionContentColor: '#fff',
  dismissActionContentColor: '#959595',
}

interface SnackbarRequest {
  resolve: (result: SnackbarResult) => void
  timer?: ReturnType<typeof setTimeout>
}

const exitDelay = 220

function getTimeout(duration: SnackbarDuration | undefined) {
  if (duration === 'indefinite') {
    return undefined
  }
  if (duration === 'long') {
    return 10000
  }
  if (typeof duration === 'number' && duration > 0 && duration < Infinity) {
    return Math.min(duration, 2147483647)
  }
  return 4000
}

export function useSnackbar() {
  const snackbars = ref<SnackbarEntry[]>([])
  const requests: Record<number, SnackbarRequest> = {}
  let nextId = 0
  let disposed = false

  function finish(id: number, result: SnackbarResult, exit: NonNullable<SnackbarEntry['exit']>) {
    const request = requests[id]
    const entry = snackbars.value.find(item => item.id === id)
    if (!request || !entry || entry.exit) {
      return
    }
    if (request.timer !== undefined) {
      clearTimeout(request.timer)
    }
    snackbars.value = snackbars.value.map(item => item.id === id ? { ...item, exit } : item)
    request.timer = setTimeout(() => {
      snackbars.value = snackbars.value.filter(item => item.id !== id)
      delete requests[id]
    }, exitDelay)
    request.resolve(result)
  }

  function showSnackbar(message: string, options: SnackbarOptions = {}): Promise<SnackbarResult> {
    if (disposed) {
      return Promise.resolve('dismissed')
    }
    const id = ++nextId
    return new Promise((resolve) => {
      const duration = getTimeout(options.duration)
      const request: SnackbarRequest = { resolve }
      requests[id] = request
      if (duration !== undefined) {
        // eslint-disable-next-line e18e/prefer-timer-args -- Use the mini-program's two-argument timer form.
        request.timer = setTimeout(() => finish(id, 'dismissed', 'bottom'), duration)
      }
      const entry: SnackbarEntry = {
        id,
        message,
        actionLabel: options.actionLabel,
        withDismissAction: options.withDismissAction ?? false,
        exit: null,
      }
      snackbars.value = [...snackbars.value, entry]
    })
  }

  function performAction(id: number) {
    finish(id, 'action', 'bottom')
  }

  function dismissSnackbar(request?: SnackbarDismiss) {
    if (request) {
      finish(request.id, 'dismissed', request.direction ?? 'bottom')
      return
    }
    for (let index = snackbars.value.length - 1; index >= 0; index--) {
      const item = snackbars.value[index]
      if (!item.exit) {
        finish(item.id, 'dismissed', 'bottom')
        return
      }
    }
  }

  onUnmounted(() => {
    disposed = true
    for (const key of Object.keys(requests)) {
      const id = Number(key)
      const request = requests[id]
      if (request.timer !== undefined) {
        clearTimeout(request.timer)
      }
      request.resolve('dismissed')
      delete requests[id]
    }
    snackbars.value = []
  })

  return { snackbars, showSnackbar, performAction, dismissSnackbar }
}
