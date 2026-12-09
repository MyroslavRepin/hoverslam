# Hoverslam - minimalistic TUI rocket landing game
Simple TUI rocket landing game, inspired by my current physics topic and spaceX. It has a minimalistic tui (my biased opinion) and a actually simple game to cut off time while waiting for C to compile

## Features
- Simple gameplay with dynamic force vectors split
- Active mass and fuel usage
- Just a cool tui game

## Formulas
$$
\text{fuel}_{n+1} = \text{fuel}_n - k_{\text{fuel}} \cdot \text{throttle} \cdot \Delta t

m_{\text{wet}} = m_{\text{dry}} + \frac{\text{fuel}}{100} \cdot m_{\text{fuel}}
$$
