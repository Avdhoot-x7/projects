const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 14,
  title: 'Future Enhancements'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText(slideConfig.title, {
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

  const enhancements = [
    {
      number: "1",
      icon: "📈",
      title: "Expand Dataset",
      desc: "Scale evaluation to 100+ prompts for comprehensive AI model testing and validation"
    },
    {
      number: "2",
      icon: "⚖️",
      title: "Add Regulatory Frameworks",
      desc: "Integrate additional compliance standards and industry-specific regulations"
    },
    {
      number: "3",
      icon: "🌍",
      title: "Multi-Language Evaluation",
      desc: "Support evaluation across diverse languages to ensure global AI safety and consistency"
    },
    {
      number: "4",
      icon: "📊",
      title: "Real-Time Monitoring",
      desc: "Implement continuous monitoring dashboard for ongoing model performance tracking"
    }
  ];

  const enhStartY = 1.4;
  const enhHeight = 0.9;
  const enhGapY = 0.15;
  const leftColWidth = 0.6;
  const contentStartX = 1.3;

  enhancements.forEach((enh, idx) => {
    const y = enhStartY + idx * (enhHeight + enhGapY);

    // Number circle on left
    slide.addShape(pres.shapes.OVAL, {
      x: 0.5, y: y, w: 0.6, h: 0.6,
      fill: { color: theme.accent },
      line: { type: "none" }
    });
    slide.addText(enh.number, {
      x: 0.5, y: y, w: 0.6, h: 0.6,
      fontSize: 20, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Content card
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: contentStartX, y: y, w: 8.2, h: enhHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 2 },
      rectRadius: 0.1
    });

    // Icon
    slide.addText(enh.icon, {
      x: contentStartX + 0.15, y: y + 0.1, w: 0.5, h: 0.5,
      fontSize: 24, align: "center", valign: "middle"
    });

    // Title
    slide.addText(enh.title, {
      x: contentStartX + 0.8, y: y + 0.1, w: 6.8, h: 0.28,
      fontSize: 14, fontFace: "Arial", bold: true,
      color: theme.primary, align: "left"
    });

    // Description
    slide.addText(enh.desc, {
      x: contentStartX + 0.8, y: y + 0.38, w: 6.8, h: 0.42,
      fontSize: 10, fontFace: "Arial",
      color: theme.secondary, align: "left", valign: "top",
      word_wrap: true
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("14", {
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
  pres.writeFile({ fileName: "slide-14-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
