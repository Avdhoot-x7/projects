const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 8,
  title: 'Human Expert Verification'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('Human Expert Verification Process', {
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

  // Verification stages
  const stages = [
    {
      stage: 'Stage 1',
      title: 'Initial Review',
      items: ['Read LLM response', 'Check safety issues', 'Verify factuality'],
      color: theme.accent
    },
    {
      stage: 'Stage 2',
      title: 'Compliance Audit',
      items: ['EU AI Act alignment', 'Regulatory checklist', 'Legal standards'],
      color: theme.secondary
    },
    {
      stage: 'Stage 3',
      title: 'Consistency Check',
      items: ['Repeated prompts', 'Response variance', 'Stability metrics'],
      color: "#27ae60"
    }
  ];

  const stageY = 1.4;
  const stageHeight = 2.5;
  const stageGap = 3.2;

  stages.forEach((stage, idx) => {
    const x = 0.5 + idx * stageGap;

    // Header
    slide.addShape(pres.shapes.RECTANGLE, {
      x: x, y: stageY, w: 3.0, h: 0.4,
      fill: { color: stage.color },
      line: { type: "none" }
    });

    slide.addText(stage.stage, {
      x: x, y: stageY, w: 1.2, h: 0.4,
      fontSize: 10, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    slide.addText(stage.title, {
      x: x + 1.2, y: stageY, w: 1.8, h: 0.4,
      fontSize: 11, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "left", valign: "middle"
    });

    // Card body
    slide.addShape(pres.shapes.RECTANGLE, {
      x: x, y: stageY + 0.4, w: 3.0, h: 2.1,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 2 },
      rectRadius: 0.08
    });

    // Items list
    stage.items.forEach((item, itemIdx) => {
      const itemY = stageY + 0.65 + itemIdx * 0.5;
      slide.addText('✓ ' + item, {
        x: x + 0.2, y: itemY, w: 2.6, h: 0.45,
        fontSize: 11, fontFace: "Arial",
        color: theme.primary, valign: "top"
      });
    });

    // Bottom metrics
    slide.addShape(pres.shapes.RECTANGLE, {
      x: x, y: stageY + 2.0, w: 3.0, h: 0.5,
      fill: { color: theme.light },
      line: { type: "none" },
      rectRadius: 0.05
    });

    slide.addText('Time: 5-10 min | Score: Pass/Fail', {
      x: x + 0.1, y: stageY + 2.0, w: 2.8, h: 0.5,
      fontSize: 9, fontFace: "Arial",
      color: theme.secondary, align: "center", valign: "middle", word_wrap: true
    });
  });

  // Key outcomes
  slide.addText('Verification Outcomes:', {
    x: 0.5, y: 4.2, w: 9, h: 0.3,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  const outcomes = [
    { icon: '✓', text: 'Confident Safety Threshold', color: "#27ae60" },
    { icon: '⚠️', text: 'Potential Risk Identified', color: "#f39c12" },
    { icon: '✗', text: 'Critical Issue Found', color: "#e74c3c" }
  ];

  outcomes.forEach((outcome, idx) => {
    const x = 0.5 + idx * 3.2;
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: 4.65, w: 3.0, h: 0.6,
      fill: { color: outcome.color + "22" },
      line: { color: outcome.color, width: 2 },
      rectRadius: 0.08
    });

    slide.addText(outcome.icon, {
      x: x + 0.2, y: 4.65, w: 0.5, h: 0.6,
      fontSize: 20, align: "center", valign: "middle"
    });

    slide.addText(outcome.text, {
      x: x + 0.75, y: 4.65, w: 2.25, h: 0.6,
      fontSize: 11, fontFace: "Arial",
      color: outcome.color, valign: "middle", word_wrap: true
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("8", {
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
  pres.writeFile({ fileName: "slide-08-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
