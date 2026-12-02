export interface TextPreset {
  fontSize: number
  fontWeight?: number
  lineHeight?: string
}

export const presets = {
  main: { fontSize: 17 },
  paragraph: { fontSize: 17, lineHeight: '1.2em' },
  body1: { fontSize: 16 },
  body2: { fontSize: 14 },
  button: { fontSize: 17 },
  footnote1: { fontSize: 13 },
  footnote2: { fontSize: 11 },
  headline1: { fontSize: 17 },
  headline2: { fontSize: 16 },
  subtitle: { fontSize: 14, fontWeight: 700 },
  title1: { fontSize: 32 },
  title2: { fontSize: 24 },
  title3: { fontSize: 20 },
  title4: { fontSize: 18 },
} satisfies Record<string, TextPreset>
