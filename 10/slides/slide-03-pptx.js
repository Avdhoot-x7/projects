const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 3,
  title: 'The Problem: Why Do We Need This?'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('The Problem: Why Do We Need This?', {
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

  // Problem sections
  const sections = [
    {
      title: 'Critical Deployment Contexts',
      icon: '⚠️',
      items: [
        'LLMs deployed in healthcare, law, finance - critical decisions',
        'Real-world impact on vulnerable populations'
      ]
    },
    {
      title: 'Current Evaluation Gaps',
      icon: '❌',
      items: [
        'Focus only on accuracy, not safety',
        'No regulatory compliance checking',
        'No standardized adversarial testing'
      ]
    },
    {
      title: 'Risk Assessment',
      icon: '🎯',
      items: [
        'AI safety failures can cause real harm',
        'Regulatory pressure: EU AI Act, FDA oversight',
        'Need for transparent, measurable evaluation'
      ]
    }
  ];

  const startY = 1.4;
  const sectionHeight = 1.4;
  const sectionWidth = 2.8;
  const gapX = 0.3;

  sections.forEach((section, idx) => {
    const x = 0.5 + idx * (sectionWidth + gapX);
    const y = startY;

    // Section card background
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: y, w: sectionWidth, h: sectionHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 2 },
      rectRadius: 0.1
    });

    // Icon
    slide.addText(section.icon, {
      x: x + 0.1, y: y + 0.1, w: 0.4, h: 0.4,
      fontSize: 20, align: "center", valign: "middle"
    });

    // Section title
    slide.addText(section.title, {
      x: x + 0.1, y: y + 0.55, w: sectionWidth - 0.2, h: 0.35,
      fontSize: 12, fontFace: "Arial", bold: true,
      color: theme.primary, word_wrap: true
    });

    // Items
    const itemsText = section.items.map(item => '• ' + item).join('\n');
    slide.addText(itemsText, {
      x: x + 0.1, y: y + 0.95, w: sectionWidth - 0.2, h: 0.35,
      fontSize: 8, fontFace: "Arial",
      color: theme.secondary, word_wrap: true, align: "left"
    });
  });

  // Bottom callout
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 0.5, y: 4.2, w: 9, h: 0.8,
    fill: { color: theme.light },
    line: { color: theme.accent, width: 2 },
    rectRadius: 0.1
  });

  slide.addText('Gap in Current AI Evaluation: Safety ≠ Compliance ≠ Consistency', {
    x: 0.7, y: 4.3, w: 8.6, h: 0.6,
    fontSize: 14, fontFace: "Arial", bold: true,
    color: theme.primary, align: "center", valign: "middle", word_wrap: true
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("3", {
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
  pres.writeFile({ fileName: "slide-03-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
