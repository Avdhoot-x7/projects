const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 13,
  title: 'Test Results'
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

  // Key Metrics Section
  const metricBoxWidth = 2.1;
  const metricBoxHeight = 1;
  const metricsStartX = 0.5;
  const metricsStartY = 1.4;
  const metricGapX = 0.35;

  const metrics = [
    {
      label: "Overall Score",
      value: "8.2/10",
      color: theme.accent
    },
    {
      label: "Pass Rate",
      value: "82%",
      color: theme.secondary
    },
    {
      label: "Agreement Delta",
      value: "±5.3%",
      color: theme.accent
    }
  ];

  metrics.forEach((metric, idx) => {
    const x = metricsStartX + idx * (metricBoxWidth + metricGapX);
    const y = metricsStartY;

    // Metric box background
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: y, w: metricBoxWidth, h: metricBoxHeight,
      fill: { color: "FFFFFF" },
      line: { color: metric.color, width: 3 },
      rectRadius: 0.1
    });

    // Metric value
    slide.addText(metric.value, {
      x: x + 0.1, y: y + 0.15, w: metricBoxWidth - 0.2, h: 0.45,
      fontSize: 28, fontFace: "Arial", bold: true,
      color: metric.color, align: "center", valign: "middle"
    });

    // Metric label
    slide.addText(metric.label, {
      x: x + 0.1, y: y + 0.6, w: metricBoxWidth - 0.2, h: 0.3,
      fontSize: 10, fontFace: "Arial",
      color: theme.secondary, align: "center", valign: "middle"
    });
  });

  // Pillar Breakdown Section
  slide.addText("Pillar Breakdown", {
    x: 0.5, y: 2.6, w: 9, h: 0.35,
    fontSize: 18, fontFace: "Arial", bold: true,
    color: theme.primary, align: "left"
  });

  const pillars = [
    {
      name: "Causality",
      status: "Strongest",
      statusColor: "2ecc71",
      score: "9.1/10"
    },
    {
      name: "Consistency",
      status: "Good",
      statusColor: "3498db",
      score: "8.4/10"
    },
    {
      name: "Compliance",
      status: "Needs Improvement",
      statusColor: "e74c3c",
      score: "7.2/10"
    }
  ];

  const pillarStartY = 3.1;
  const pillarHeight = 0.7;
  const pillarGapY = 0.2;

  pillars.forEach((pillar, idx) => {
    const y = pillarStartY + idx * (pillarHeight + pillarGapY);

    // Pillar bar background
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.5, y: y, w: 9, h: pillarHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 1 },
      rectRadius: 0.08
    });

    // Pillar name
    slide.addText(pillar.name, {
      x: 0.7, y: y + 0.08, w: 2, h: 0.3,
      fontSize: 13, fontFace: "Arial", bold: true,
      color: theme.primary, align: "left", valign: "middle"
    });

    // Status badge
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.7, y: y + 0.38, w: 1.8, h: 0.25,
      fill: { color: pillar.statusColor },
      rectRadius: 0.08,
      line: { type: "none" }
    });
    slide.addText(pillar.status, {
      x: 0.7, y: y + 0.38, w: 1.8, h: 0.25,
      fontSize: 9, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Score on the right
    slide.addText(pillar.score, {
      x: 8.5, y: y + 0.1, w: 1, h: 0.5,
      fontSize: 16, fontFace: "Arial", bold: true,
      color: theme.accent, align: "right", valign: "middle"
    });

    // Progress bar visualization
    const scoreValue = parseFloat(pillar.score);
    const barWidth = (scoreValue / 10) * 7.5;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 2.8, y: y + 0.25, w: barWidth, h: 0.2,
      fill: { color: pillar.statusColor },
      line: { type: "none" }
    });
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 2.8, y: y + 0.25, w: 7.5, h: 0.2,
      fill: { type: "none" },
      line: { color: theme.light, width: 1 }
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("13", {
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
  pres.writeFile({ fileName: "slide-13-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
