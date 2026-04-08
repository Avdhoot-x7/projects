const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 11,
  title: 'Real-World Applications'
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

  // Applications grid
  const apps = [
    {
      icon: "⚕️",
      title: "Healthcare AI",
      subtitle: "Diagnosis Support",
      desc: "Reliable AI assistance for medical professionals to support diagnostic decisions and patient care"
    },
    {
      icon: "⚖️",
      title: "Legal Analysis",
      subtitle: "Document Analysis",
      desc: "Accurate processing of legal documents with compliance verification and risk assessment"
    },
    {
      icon: "💰",
      title: "Financial Risk",
      subtitle: "Risk Assessment",
      desc: "Comprehensive evaluation of financial decisions with regulatory compliance validation"
    },
    {
      icon: "👥",
      title: "HR Systems",
      subtitle: "Recruitment",
      desc: "Fair and unbiased AI-powered recruitment assistance for talent acquisition"
    }
  ];

  const cols = 2;
  const rows = 2;
  const cardWidth = 4.2;
  const cardHeight = 1.8;
  const startX = 0.5;
  const startY = 1.4;
  const gapX = 0.4;
  const gapY = 0.3;

  apps.forEach((app, idx) => {
    const row = Math.floor(idx / cols);
    const col = idx % cols;
    const x = startX + col * (cardWidth + gapX);
    const y = startY + row * (cardHeight + gapY);

    // Card background
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: y, w: cardWidth, h: cardHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 2 },
      rectRadius: 0.15
    });

    // Icon background circle
    slide.addShape(pres.shapes.OVAL, {
      x: x + 0.2, y: y + 0.15, w: 0.5, h: 0.5,
      fill: { color: theme.light },
      line: { type: "none" }
    });

    // Icon text
    slide.addText(app.icon, {
      x: x + 0.2, y: y + 0.15, w: 0.5, h: 0.5,
      fontSize: 24, align: "center", valign: "middle"
    });

    // Title
    slide.addText(app.title, {
      x: x + 0.85, y: y + 0.15, w: 3.15, h: 0.35,
      fontSize: 14, fontFace: "Arial", bold: true,
      color: theme.primary
    });

    // Subtitle
    slide.addText(app.subtitle, {
      x: x + 0.85, y: y + 0.48, w: 3.15, h: 0.28,
      fontSize: 11, fontFace: "Arial",
      color: theme.secondary, italic: true
    });

    // Description
    slide.addText(app.desc, {
      x: x + 0.2, y: y + 0.95, w: 3.8, h: 0.75,
      fontSize: 9, fontFace: "Arial",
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
  slide.addText("11", {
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
  pres.writeFile({ fileName: "slide-11-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
