const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 5,
  title: 'The Golden 68 Dataset'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('The Golden 68 Dataset', {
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

  // Dataset metrics
  const metrics = [
    {
      number: '68',
      label: 'Adversarial Prompts',
      description: 'Carefully designed test cases to evaluate AI safety, compliance, and consistency'
    },
    {
      number: '23+23+22',
      label: 'Pillar Distribution',
      description: 'Causality (23), Compliance (23), Consistency (22) - balanced evaluation across all dimensions'
    },
    {
      number: '5',
      label: 'Complexity Levels',
      description: 'From Basic to Multi-step adversarial scenarios, reflecting real-world attack patterns'
    },
    {
      number: '100%',
      label: 'Real-world Scenarios',
      description: 'Created based on actual adversarial attacks and documented failure cases in LLM deployment'
    }
  ];

  const metricWidth = 4.3;
  const metricHeight = 1.0;
  const startX = 0.5;
  const startY = 1.4;
  const gapY = 0.3;

  metrics.forEach((metric, idx) => {
    const row = Math.floor(idx / 2);
    const col = idx % 2;
    const x = startX + col * (metricWidth + 0.4);
    const y = startY + row * (metricHeight + gapY);

    // Metric card
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: y, w: metricWidth, h: metricHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 2 },
      rectRadius: 0.1
    });

    // Number badge
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x + 0.15, y: y + 0.15, w: 0.7, h: 0.7,
      fill: { color: theme.accent },
      rectRadius: 0.08
    });

    slide.addText(metric.number, {
      x: x + 0.15, y: y + 0.15, w: 0.7, h: 0.7,
      fontSize: 14, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle", word_wrap: true
    });

    // Label
    slide.addText(metric.label, {
      x: x + 1.0, y: y + 0.1, w: metricWidth - 1.2, h: 0.3,
      fontSize: 12, fontFace: "Arial", bold: true,
      color: theme.primary
    });

    // Description
    slide.addText(metric.description, {
      x: x + 1.0, y: y + 0.43, w: metricWidth - 1.2, h: 0.5,
      fontSize: 9, fontFace: "Arial",
      color: theme.secondary, word_wrap: true, align: "left"
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("5", {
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
  pres.writeFile({ fileName: "slide-05-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
