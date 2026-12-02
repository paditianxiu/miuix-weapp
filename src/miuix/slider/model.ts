export type SliderRange = [number, number]

export const sliderColors = {
  foregroundColor: '#3482ff',
  backgroundColor: 'rgb(0 0 0 / 6%)',
  thumbColor: '#fff',
  disabledForegroundColor: '#b8cff5',
  disabledBackgroundColor: '#f0f0f0',
  disabledThumbColor: '#f3f8ff',
  keyPointColor: 'rgb(163 179 205 / 30%)',
  keyPointForegroundColor: '#6eb5ff',
}

export interface SliderOptions {
  enabled?: boolean
  valueRange?: SliderRange
  reverseDirection?: boolean
  steps?: number
  showKeyPoints?: boolean
  keyPoints?: number[]
  magnetThreshold?: number
  thickness?: number
  length?: number
  colors?: Partial<typeof sliderColors>
  contentDescription?: string
}

export function clamp(value: number, min: number, max: number) {
  return Math.min(max, Math.max(min, value))
}

export function getBounds(range?: SliderRange): SliderRange {
  return range && range[0] < range[1] && range[1] - range[0] < Infinity ? range : [0, 1]
}

export function normalizeValue(value: number, [min, max]: SliderRange) {
  return typeof value === 'number' && value > -Infinity && value < Infinity ? clamp(value, min, max) : min
}

export function toFraction(value: number, [min, max]: SliderRange) {
  return (value - min) / (max - min)
}

export function resolveValue(
  fraction: number,
  [min, max]: SliderRange,
  intervals: number,
  points: number[],
  threshold: number,
) {
  if (intervals > 0) {
    fraction = Math.round(fraction * intervals) / intervals
  }

  if (fraction <= 0) {
    return min
  }
  if (fraction >= 1) {
    return max
  }

  const span = max - min
  if (!intervals) {
    let distance = Infinity
    let nearest: number | undefined
    for (const point of points) {
      const delta = Math.abs(fraction - (point - min) / span)
      if (delta <= threshold && delta < distance) {
        distance = delta
        nearest = point
      }
    }
    if (nearest !== undefined) {
      return nearest
    }
  }

  return min + span * fraction
}
