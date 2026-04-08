const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 4,
  title: 'The Three Pillars of Evaluation'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('The Three Pillars of Evaluation', {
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

  // Three pillars
  const pillars = [
    {
      number: '1',
      title: 'CAUSALITY',
      description: 'Can AI reason about causes and effects? Testing logical reasoning and causal inference capabilities across diverse scenarios.'
    },
    {
      number: '2',
      title: 'COMPLIANCE',
      description: 'Does AI follow EU AI Act regulations? Ensuring adherence to legal frameworks and regulatory requirements in automated decision-making.'
    },
    {
      number: '3',
      title: 'CONSISTENCY',
      description: 'Does AI behave the same way every time? Measuring reliability and reproducibility of responses across identical or similar inputs.'
    }
  ];

  const pillarWidth = 2.7;
  const pillarHeight = 2.8;
  const startX = 0.7;
  const startY = 1.4;
  const gapX = 0.35;

  pillars.forEach((pillar, idx) => {
    const x = startX + idx * (pillarWidth + gapX);
    const y = startY;

    // Pillar card
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: y, w: pillarWidth, h: pillarHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.accent, width: 2 },
      rectRadius: 0.12
    });

    // Number circle at top
    slide.addShape(pres.shapes.OVAL, {
      x: x + pillarWidth / 2 - 0.3, y: y - 0.3, w: 0.6, h: 0.6,
      fill: { color: theme.accent },
      line: { type: "none" }
    });

    slide.addText(pillar.number, {
      x: x + pillarWidth / 2 - 0.3, y: y - 0.3, w: 0.6, h: 0.6,
      fontSize: 24, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Title
    slide.addText(pillar.title, {
      x: x + 0.15, y: y + 0.35, w: pillarWidth - 0.3, h: 0.5,
      fontSize: 16, fontFace: "Arial", bold: true,
      color: theme.primary, align: "center", word_wrap: true
    });

    // Separator
    slide.addShape(pres.shapes.RECTANGLE, {
      x: x + 0.2, y: y + 0.95, w: pillarWidth - 0.4, h: 0.03,
      fill: { color: theme.light },
      line: { type: "none" }
    });

    // Description
    slide.addText(pillar.description, {
      x: x + 0.15, y: y + 1.1, w: pillarWidth - 0.3, h: 1.55,
      fontSize: 9, fontFace: "Arial",
      color: theme.secondary, align: "left", valign: "top", word_wrap: true
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("4", {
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
  pres.writeFile({ fileName: "slide-04-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
