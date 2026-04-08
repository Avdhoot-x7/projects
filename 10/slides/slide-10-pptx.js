const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 10,
  title: 'Regulatory Readiness Heatmap'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('Regulatory Readiness Heatmap', {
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

  // Heatmap data
  const categories = ['Transparency', 'Safety', 'Fairness', 'Accountability', 'Documentation'];
  const regions = ['EU AI Act', 'FDA Guidelines', 'NIST AI RMF', 'ISO/IEC 42001'];

  const cellWidth = 1.65;
  const cellHeight = 0.55;
  const labelWidth = 1.5;
  const startX = labelWidth + 0.3;
  const startY = 1.6;

  // Header: Region labels
  regions.forEach((region, idx) => {
    const x = startX + idx * (cellWidth + 0.05);
    slide.addText(region, {
      x: x, y: startY - 0.45, w: cellWidth, h: 0.35,
      fontSize: 10, fontFace: "Arial", bold: true,
      color: theme.primary, align: "center", word_wrap: true
    });
  });

  // Heatmap rows
  const scores = [
    [95, 92, 90, 88], // Transparency
    [88, 85, 82, 80], // Safety
    [85, 83, 80, 78], // Fairness
    [92, 90, 88, 86], // Accountability
    [90, 88, 85, 83]  // Documentation
  ];

  categories.forEach((category, catIdx) => {
    const y = startY + catIdx * (cellHeight + 0.05);

    // Category label
    slide.addText(category, {
      x: 0.5, y: y, w: labelWidth, h: cellHeight,
      fontSize: 10, fontFace: "Arial", bold: true,
      color: theme.primary, align: "right", valign: "middle"
    });

    // Score cells
    scores[catIdx].forEach((score, scoreIdx) => {
      const x = startX + scoreIdx * (cellWidth + 0.05);

      // Determine color based on score
      let cellColor;
      if (score >= 90) cellColor = '#27ae60';        // Green
      else if (score >= 85) cellColor = '#f39c12';   // Orange
      else if (score >= 80) cellColor = '#3498db';   // Blue
      else cellColor = '#e74c3c';                     // Red

      slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
        x: x, y: y, w: cellWidth, h: cellHeight,
        fill: { color: cellColor },
        line: { color: "FFFFFF", width: 2 },
        rectRadius: 0.05
      });

      slide.addText(score + '%', {
        x: x, y: y, w: cellWidth, h: cellHeight,
        fontSize: 12, fontFace: "Arial", bold: true,
        color: "FFFFFF", align: "center", valign: "middle"
      });
    });
  });

  // Legend
  const legendY = 4.95;
  const legendItems = [
    { score: '90-100', label: 'Excellent', color: '#27ae60' },
    { score: '85-89', label: 'Good', color: '#f39c12' },
    { score: '80-84', label: 'Adequate', color: '#3498db' },
    { score: '<80', label: 'Needs Work', color: '#e74c3c' }
  ];

  slide.addText('Readiness Scale:', {
    x: 0.5, y: 4.5, w: 9, h: 0.3,
    fontSize: 12, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  legendItems.forEach((item, idx) => {
    const x = 0.5 + idx * 2.2;

    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: legendY, w: 2.0, h: 0.32,
      fill: { color: item.color },
      line: { type: "none" },
      rectRadius: 0.04
    });

    slide.addText(item.score + ' ' + item.label, {
      x: x + 0.1, y: legendY, w: 1.8, h: 0.32,
      fontSize: 9, fontFace: "Arial",
      color: "FFFFFF", align: "center", valign: "middle", bold: true
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("10", {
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
  pres.writeFile({ fileName: "slide-10-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
