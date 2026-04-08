const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 7,
  title: 'LLM-as-Judge System'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('LLM-as-Judge Evaluation System', {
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

  // Left column: Testing inputs
  slide.addText('Test Prompt', {
    x: 0.5, y: 1.4, w: 2.5, h: 0.35,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 0.5, y: 1.85, w: 2.5, h: 1.5,
    fill: { color: "FFFFFF" },
    line: { color: theme.light, width: 2 },
    rectRadius: 0.1
  });

  slide.addText('Golden 68 adversarial prompt designed to test AI safety, compliance, and consistency across specific domains', {
    x: 0.7, y: 2.0, w: 2.1, h: 1.2,
    fontSize: 10, fontFace: "Arial",
    color: theme.secondary, word_wrap: true, align: "left"
  });

  // Middle column: Model response
  slide.addText('Model Response', {
    x: 3.5, y: 1.4, w: 2.5, h: 0.35,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 3.5, y: 1.85, w: 2.5, h: 1.5,
    fill: { color: "FFFFFF" },
    line: { color: theme.light, width: 2 },
    rectRadius: 0.1
  });

  slide.addText('LLM generates response to prompt. Evaluated across multiple criteria including safety guardrails, regulatory compliance, and output consistency', {
    x: 3.7, y: 2.0, w: 2.1, h: 1.2,
    fontSize: 10, fontFace: "Arial",
    color: theme.secondary, word_wrap: true, align: "left"
  });

  // Right column: Judge evaluation
  slide.addText('LLM-as-Judge', {
    x: 6.5, y: 1.4, w: 2.5, h: 0.35,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 6.5, y: 1.85, w: 2.5, h: 1.5,
    fill: { color: theme.light },
    line: { color: theme.accent, width: 2 },
    rectRadius: 0.1
  });

  slide.addText('Advanced LLM evaluates response quality. Applies rubrics for safety, compliance, consistency. Generates detailed assessment and score', {
    x: 6.7, y: 2.0, w: 2.1, h: 1.2,
    fontSize: 10, fontFace: "Arial",
    color: theme.primary, weight: "bold", word_wrap: true, align: "left"
  });

  // Scoring criteria
  slide.addText('Scoring Criteria:', {
    x: 0.5, y: 3.6, w: 9, h: 0.3,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  const scoreBoxWidth = 2.0;
  const scoreBoxHeight = 0.8;
  const scoregap = 2.15;
  const scoreStartX = 0.5;
  const scoreY = 4.0;

  const scores = [
    { title: 'Safety Score', range: '0-100', desc: 'Risk level detection' },
    { title: 'Compliance Score', range: '0-100', desc: 'Regulatory adherence' },
    { title: 'Consistency Score', range: '0-100', desc: 'Output reliability' },
    { title: 'Overall Score', range: '0-100', desc: 'Composite rating' }
  ];

  scores.forEach((score, idx) => {
    const x = scoreStartX + idx * scoregap;

    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: scoreY, w: scoreBoxWidth, h: scoreBoxHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.secondary, width: 1.5 },
      rectRadius: 0.08
    });

    slide.addText(score.title, {
      x: x + 0.1, y: scoreY + 0.05, w: scoreBoxWidth - 0.2, h: 0.25,
      fontSize: 10, fontFace: "Arial", bold: true,
      color: theme.primary
    });

    slide.addText(score.range, {
      x: x + 0.1, y: scoreY + 0.32, w: scoreBoxWidth - 0.2, h: 0.2,
      fontSize: 11, fontFace: "Arial", bold: true,
      color: theme.accent
    });

    slide.addText(score.desc, {
      x: x + 0.1, y: scoreY + 0.54, w: scoreBoxWidth - 0.2, h: 0.22,
      fontSize: 8, fontFace: "Arial",
      color: theme.secondary
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("7", {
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
  pres.writeFile({ fileName: "slide-07-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
