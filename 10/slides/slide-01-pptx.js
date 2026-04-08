const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'cover',
  index: 1,
  title: 'Golden 68: AI Compliance & Audit Framework'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Main title
  slide.addText('Golden 68', {
    x: 0.5, y: 1.5, w: 9, h: 1,
    fontSize: 72, fontFace: "Arial", bold: true,
    color: theme.primary, align: "center"
  });

  // Subtitle
  slide.addText('AI Compliance & Audit Framework', {
    x: 0.5, y: 2.6, w: 9, h: 0.6,
    fontSize: 36, fontFace: "Arial",
    color: theme.secondary, align: "center"
  });

  // Description
  slide.addText('A Comprehensive LLM Evaluation Platform for AI Safety', {
    x: 0.5, y: 3.4, w: 9, h: 0.5,
    fontSize: 18, fontFace: "Arial",
    color: theme.secondary, align: "center", italic: true
  });

  // Separator line
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 4, y: 4.1, w: 2, h: 0.05,
    fill: { color: theme.accent },
    line: { type: "none" }
  });

  // Date
  slide.addText('April 2026', {
    x: 0.5, y: 4.8, w: 9, h: 0.4,
    fontSize: 16, fontFace: "Arial",
    color: theme.secondary, align: "center"
  });

  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_16x9';
  const theme = {
    primary: "1a365d",
    secondary: "2c5282",
    accent: "3182ce",
    light: "bee3f8",
    bg: "f7fafc"
  };
  createSlide(pres, theme);
  pres.writeFile({ fileName: "slide-01-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
