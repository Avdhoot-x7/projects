const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 6,
  title: 'Architecture & Flowchart'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('Architecture & System Flowchart', {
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

  // Flow diagram
  const steps = [
    { title: 'Input Prompt', desc: 'Golden 68 Test Cases' },
    { title: 'LLM Processing', desc: 'AI Model Response' },
    { title: 'Evaluation', desc: 'Multi-criteria Assessment' },
    { title: 'Results', desc: 'Safety Scores' }
  ];

  const boxWidth = 1.8;
  const boxHeight = 0.8;
  const startX = 0.7;
  const startY = 2.0;
  const stepGap = 2.15;

  steps.forEach((step, idx) => {
    const x = startX + idx * stepGap;

    // Step box
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: startY, w: boxWidth, h: boxHeight,
      fill: { color: idx === 0 ? theme.accent : idx === steps.length - 1 ? "#27ae60" : theme.secondary },
      rectRadius: 0.08
    });

    // Step title
    slide.addText(step.title, {
      x: x, y: startY + 0.1, w: boxWidth, h: 0.35,
      fontSize: 12, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Step description
    slide.addText(step.desc, {
      x: x + 0.1, y: startY + 0.45, w: boxWidth - 0.2, h: 0.3,
      fontSize: 9, fontFace: "Arial",
      color: "FFFFFF", align: "center", valign: "middle", word_wrap: true
    });

    // Arrow
    if (idx < steps.length - 1) {
      slide.addShape(pres.shapes.RIGHT_ARROW, {
        x: x + boxWidth + 0.1, y: startY + 0.3, w: 0.25, h: 0.2,
        fill: { color: theme.secondary },
        line: { type: "none" }
      });
    }
  });

  // Evaluation criteria boxes below
  const criteria = [
    { label: 'Safety', icon: '🛡️' },
    { label: 'Compliance', icon: '⚖️' },
    { label: 'Consistency', icon: '✓' },
    { label: 'Transparency', icon: '👁️' }
  ];

  const criteriaY = 3.2;
  const criteriaBoxWidth = 2.0;
  const criteriaStartX = 1.2;
  const criteriagap = 2.1;

  criteria.forEach((crit, idx) => {
    const x = criteriaStartX + idx * criteriagap;

    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: criteriaY, w: criteriaBoxWidth, h: 0.7,
      fill: { color: theme.light },
      line: { color: theme.accent, width: 1.5 },
      rectRadius: 0.08
    });

    slide.addText(crit.icon, {
      x: x, y: criteriaY, w: 0.4, h: 0.7,
      fontSize: 16, align: "center", valign: "middle"
    });

    slide.addText(crit.label, {
      x: x + 0.45, y: criteriaY, w: criteriaBoxWidth - 0.5, h: 0.7,
      fontSize: 11, fontFace: "Arial", bold: true,
      color: theme.primary, valign: "middle"
    });
  });

  // Key features
  slide.addText('Key Features:', {
    x: 0.7, y: 4.2, w: 4, h: 0.35,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  const features = [
    'Modular evaluation pipeline',
    'Real-time scoring system',
    'Comprehensive audit trail'
  ];

  features.forEach((feature, idx) => {
    slide.addText('• ' + feature, {
      x: 0.7, y: 4.6 + idx * 0.3, w: 4, h: 0.28,
      fontSize: 10, fontFace: "Arial",
      color: theme.secondary
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("6", {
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
  pres.writeFile({ fileName: "slide-06-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
