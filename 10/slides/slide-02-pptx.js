const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'toc',
  index: 2,
  title: 'Table of Contents'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('Table of Contents', {
    x: 0.5, y: 0.4, w: 9, h: 0.6,
    fontSize: 44, fontFace: "Arial",
    color: theme.primary, bold: true, align: "left"
  });

  // Separator line
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.5, y: 1.1, w: 9, h: 0.05,
    fill: { color: theme.accent },
    line: { type: "none" }
  });

  // TOC items
  const items = [
    { num: '01', text: 'Introduction & Motivation' },
    { num: '02', text: 'The Three Pillars' },
    { num: '03', text: 'How It Works' },
    { num: '04', text: 'Results & Applications' },
    { num: '05', text: 'Conclusion' }
  ];

  const itemY = 1.5;
  const itemHeight = 0.7;

  items.forEach((item, idx) => {
    const y = itemY + idx * itemHeight;

    // Number badge
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.8, y: y, w: 0.5, h: 0.5,
      fill: { color: theme.accent },
      rectRadius: 0.08
    });

    slide.addText(item.num, {
      x: 0.8, y: y, w: 0.5, h: 0.5,
      fontSize: 14, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Item text
    slide.addText(item.text, {
      x: 1.5, y: y, w: 7.5, h: 0.5,
      fontSize: 18, fontFace: "Arial",
      color: theme.primary, valign: "middle"
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("2", {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fontSize: 11, fontFace: "Arial",
    color: "FFFFFF", bold: true,
    align: "center", valign: "middle"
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
  pres.writeFile({ fileName: "slide-02-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
