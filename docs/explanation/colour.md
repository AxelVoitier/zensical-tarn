# Why these colours

Tarn uses colour to give recurring cues a consistent meaning. Blue marks actions
such as links and primary buttons, while green identifies tutorials as learning
material and appears in tip and success messages. Keeping links blue preserves
the distinction between an action and a documentation type. Neutral slate suits
the factual character of reference, while warm ochre marks explanation and its
emphasis on reflection.

The light background is a warm cloud-grey, sampled from sunlit clouds over a
tarn. Its warmth gives the page a quiet reading surface, softer than a white
page and warmer than blue-grey.

Dark mode draws on the same lake by night. Its page is a starlit indigo, a deep
blue-violet chosen from photographs of tarns under clear mountain skies. The
background keeps its colour rather than becoming black, so you stay in the same
setting at a different hour. The photographs provided colour inspiration only.

Cool off-white body text suggests starlight, with about 14:1 contrast against
the page. The aim is to keep text clear without the sharpness of pure white
against a dark ground. Secondary text uses soft lavender greys from the same
night palette.

The dark surfaces, links, note boxes and code highlighting are all tuned around
the indigo. Links use a brighter sky blue. Green recalls light on water, while
ochre and amber draw on the warmth along the horizon in photographs of mountain
nights. Inline code uses muted lavender-silver on a quiet chip. Its monospaced
font and background distinguish it from prose and links.

These colour roles belong to Tarn's defaults, and a project's CSS overrides can
change both the palette and its associations. Text and symbols provide further
cues: standard admonition titles and icons identify their type, navigation
sections retain their text labels, and badges name the documentation type.
Cues within other page content depend on the site's authoring choices.

The stylesheet generator checks selected text/background token pairs against a
4.5:1 contrast threshold in both default schemes. This verifies specific default
colour combinations. A full accessibility assessment also needs to consider
rendered elements, interactions and any project colour overrides, which these
checks do not cover.

[Design principles](design-principles.md) places the palette within Tarn's wider
approach to reading and navigation. [Adjust a colour](../how-to/adjust-colours.md)
describes project overrides and checking their contrast.
