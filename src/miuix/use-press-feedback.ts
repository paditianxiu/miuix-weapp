import { ref, watch } from 'wevu'

export function usePressFeedback(isDisabled: () => boolean | undefined, onClick: () => void) {
  const pressed = ref(false)
  const tapFeedback = ref(0)

  watch(isDisabled, (disabled) => {
    if (disabled) {
      pressed.value = false
      tapFeedback.value = 0
    }
  })

  function onPress() {
    if (!isDisabled()) {
      pressed.value = true
    }
  }

  function onRelease() {
    pressed.value = false
  }

  function onTap() {
    if (isDisabled()) {
      return
    }

    // Mount the alternate overlay so consecutive taps replay the animation.
    tapFeedback.value = tapFeedback.value === 1 ? 2 : 1
    onClick()
  }

  return { pressed, tapFeedback, onPress, onRelease, onTap }
}
