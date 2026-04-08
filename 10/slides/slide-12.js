const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 12,
  title: 'Technical Implementation'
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

  const techStack = [
    {
      icon: "🐍",
      title: "Python Framework",
      desc: "Core backend built with Python for robust and scalable AI evaluation"
    },
    {
      icon: "📊",
      title: "Streamlit Dashboard",
      desc: "Interactive UI dashboard for real-time monitoring and result visualization"
    },
    {
      icon: "🤖",
      title: "Multi-Model Support",
      desc: "Integration with Gemini, GPT-4, and Claude for comprehensive testing"
    },
    {
      icon: "🗄️",
      title: "PostgreSQL Database",
      desc: "Reliable data persistence for test cases, results, and configurations"
    },
    {
      icon: "🔌",
      title: "API-Based Evaluation",
      desc: "RESTful APIs for seamless integration with external systems and services"
    }
  ];

  const itemHeight = 0.75;
  const startY = 1.4;
  const startX = 0.5;
  const contentWidth = 9;

  // Left column (icons + titles)
  const leftColWidth = 1.2;
  // Middle column (descriptions)
  const midColWidth = 7.8;

  techStack.forEach((item, idx) => {
    const y = startY + idx * itemHeight;

    // Icon background
    slide.addShape(pres.shapes.OVAL, {
      x: startX, y: y + 0.08, w: 0.5, h: 0.5,
      fill: { color: theme.light },
      line: { type: "none" }
    });

    // Icon
    slide.addText(item.icon, {
      x: startX, y: y + 0.08, w: 0.5, h: 0.5,
      fontSize: 22, align: "center", valign: "middle"
    });

    // Tech title
    slide.addText(item.title, {
      x: startX + 0.6, y: y + 0.08, w: 2.5, h: 0.28,
      fontSize: 13, fontFace: "Arial", bold: true,
      color: theme.primary
    });

    // Description
    slide.addText(item.desc, {
      x: startX + 0.6, y: y + 0.35, w: 8.2, h: 0.32,
      fontSize: 10, fontFace: "Arial",
      color: theme.secondary,
      word_wrap: true, align: "left"
    });

    // Divider line
    if (idx < techStack.length - 1) {
      slide.addShape(pres.shapes.RECTANGLE, {
        x: startX + 0.6, y: y + 0.7, w: 8.2, h: 0.01,
        fill: { color: theme.light },
        line: { type: "none" }
      });
    }
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("12", {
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
  pres.writeFile({ fileName: "slide-12-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
