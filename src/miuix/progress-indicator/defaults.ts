export interface ProgressIndicatorColors {
  foregroundColor?: string
  backgroundColor?: string
}

export const progressIndicatorColors = {
  foregroundColor: '#3482ff',
  backgroundColor: '#f0f0f0',
}

export function normalizeProgress(value: number) {
  return Math.min(1, Math.max(0, value || 0))
}

export function positiveSize(value: number, fallback: number) {
  return value > 0 && value < Infinity ? value : fallback
}
