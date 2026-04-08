# Golden 68 Presentation System

Professional 5-slide presentation for Golden 68: AI Compliance & Audit Framework

## Files Structure

- `index.html` - Main presentation container
- `styles.css` - Global styling with theme colors
- `slide-01.js` - Cover slide
- `slide-02.js` - Table of Contents
- `slide-03.js` - Problem Statement
- `slide-04.js` - Three Pillars
- `slide-05.js` - Golden 68 Dataset
- `presentation.js` - Slide navigation controller
- `README.md` - This file

## Theme Colors

```javascript
const theme = {
  primary: "1a365d",    // dark blue - titles
  secondary: "2c5282",  // medium blue
  accent: "3182ce",     // bright blue
  light: "bee3f8",      // light blue
  bg: "f7fafc"          // white background
};
```

## How to Use

### Open in Browser
1. Double-click `index.html` or open it in your web browser
2. The presentation will load with slide 1 (Cover)

### Navigation
- **Next Slide:** Click "Next →" button or press Right Arrow / Spacebar
- **Previous Slide:** Click "← Previous" button or press Left Arrow
- **Slide Counter:** Shows current slide number / total slides

### Slides Overview

**Slide 1 - Cover**
- Title: Golden 68
- Subtitle: AI Compliance & Audit Framework
- Date: April 2026
- No page number

**Slide 2 - Table of Contents**
- 5 main sections outlined
- Page number: 2

**Slide 3 - The Problem**
- Critical deployment contexts
- Current evaluation gaps
- Risk assessment
- Visual gap indicator
- Page number: 3

**Slide 4 - The Three Pillars**
- 3 cards layout: Causality, Compliance, Consistency
- Each with detailed description
- Page number: 4

**Slide 5 - The Golden 68Dataset**
- 4 key metrics with numbers
- Dataset composition
- Complexity levels
- Real-world scenarios basis
- Page number: 5

## Features

✓ Responsive design
✓ Smooth slide transitions
✓ Keyboard navigation support
✓ Professional color scheme
✓ Accessible typography
✓ Clean, modern layout

## Technical Details

- Pure JavaScript (no dependencies)
- CSS Grid & Flexbox for layout
- Modular slide structure (each slide is a separate JS file)
- Event-driven navigation
- DOM-based rendering

## Customization

To modify slide content:
1. Edit the corresponding `slide-XX.js` file
2. Change the `content` object properties
3. Reload the page in your browser

To change colors:
1. Edit `styles.css`
2. Modify the CSS variables in `:root` section
3. All slides will update automatically
