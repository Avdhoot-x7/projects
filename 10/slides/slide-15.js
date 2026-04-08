const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'summary',
  index: 15,
  title: 'Conclusion'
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

  const keyPoints = [
    {
      number: "1",
      title: "Fills Critical Gap",
      desc: "Golden 68 addresses the essential need for comprehensive AI safety evaluation frameworks in the industry"
    },
    {
      number: "2",
      title: "Comprehensive Assessment",
      desc: "Provides thorough safety assessment across multiple dimensions: causality, compliance, and consistency"
    },
    {
      number: "3",
      title: "Ready for Deployment",
      desc: "Fully operationalized system ready for immediate implementation in real-world applications and enterprises"
    }
  ];

  const startY = 1.5;
  const itemHeight = 1.15;
  const itemGapY = 0.1;

  keyPoints.forEach((point, idx) => {
    const y = startY + idx * (itemHeight + itemGapY);

    // Left accent bar
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5, y: y, w: 0.08, h: itemHeight,
      fill: { color: theme.accent },
      line: { type: "none" }
    });

    // Content area
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.7, y: y, w: 8.8, h: itemHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 1 },
      rectRadius: 0.08
    });

    // Number badge
    slide.addShape(pres.shapes.OVAL, {
      x: 0.9, y: y + 0.12, w: 0.45, h: 0.45,
      fill: { color: theme.secondary },
      line: { type: "none" }
    });
    slide.addText(point.number, {
      x: 0.9, y: y + 0.12, w: 0.45, h: 0.45,
      fontSize: 18, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Title
    slide.addText(point.title, {
      x: 1.6, y: y + 0.12, w: 7.8, h: 0.35,
      fontSize: 16, fontFace: "Arial", bold: true,
      color: theme.primary, align: "left", valign: "middle"
    });

    // Description
    slide.addText(point.desc, {
      x: 1.6, y: y + 0.52, w: 7.8, h: 0.55,
      fontSize: 11, fontFace: "Arial",
      color: theme.secondary, align: "left", valign: "top",
      word_wrap: true
    });
  });

  // Bottom callout
  const calloutY = 4.95;
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 0.5, y: calloutY, w: 9, h: 0.5,
    fill: { color: theme.light },
    line: { color: theme.accent, width: 2 },
    rectRadius: 0.1
  });
  slide.addText("Golden 68 represents a significant advancement in AI safety evaluation and regulatory compliance", {
    x: 0.7, y: calloutY + 0.05, w: 8.6, h: 0.4,
    fontSize: 11, fontFace: "Arial", italic: true,
    color: theme.primary, align: "center", valign: "middle",
    word_wrap: true
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("15", {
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
  pres.writeFile({ fileName: "slide-15-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
