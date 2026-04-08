const pptxgen = require("pptxgenjs");

const slideConfig = {
  type: 'content',
  index: 9,
  title: 'EU AI Act 2026 Compliance'
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  // Title
  slide.addText('EU AI Act 2026: Compliance Requirements', {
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

  // Risk tiers
  const riskTiers = [
    {
      level: 'PROHIBITED',
      color: '#e74c3c',
      examples: ['Unauthorized biometric tracking', 'Emotional recognition abuse', 'Manipulative targeting']
    },
    {
      level: 'HIGH RISK',
      color: '#f39c12',
      examples: ['Hiring decisions', 'Loan approvals', 'Medical diagnoses']
    },
    {
      level: 'MEDIUM RISK',
      color: '#3498db',
      examples: ['Chatbots with disclosures', 'Content recommendations', 'Educational tools']
    },
    {
      level: 'LOW RISK',
      color: '#27ae60',
      examples: ['Spam filters', 'Video games', 'Optional tools']
    }
  ];

  const tierY = 1.4;
  const tierHeight = 1.8;
  const tierGap = 2.15;

  riskTiers.forEach((tier, idx) => {
    const x = 0.5 + idx * tierGap;

    // Tier card
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: tierY, w: 2.0, h: tierHeight,
      fill: { color: tier.color + "22" },
      line: { color: tier.color, width: 2.5 },
      rectRadius: 0.1
    });

    // Tier header
    slide.addShape(pres.shapes.RECTANGLE, {
      x: x, y: tierY, w: 2.0, h: 0.35,
      fill: { color: tier.color },
      line: { type: "none" },
      rectRadius: 0.08
    });

    slide.addText(tier.level, {
      x: x, y: tierY, w: 2.0, h: 0.35,
      fontSize: 11, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Examples
    tier.examples.forEach((example, exIdx) => {
      const exY = tierY + 0.5 + exIdx * 0.4;
      slide.addText('• ' + example, {
        x: x + 0.15, y: exY, w: 1.7, h: 0.38,
        fontSize: 8, fontFace: "Arial",
        color: tier.color, word_wrap: true
      });
    });
  });

  // Key requirements
  slide.addText('Key Compliance Requirements:', {
    x: 0.5, y: 3.5, w: 9, h: 0.3,
    fontSize: 13, fontFace: "Arial", bold: true,
    color: theme.primary
  });

  const requirements = [
    { num: '1', text: 'Transparency - Clear disclosure when AI is used' },
    { num: '2', text: 'Documentation - Complete technical documentation' },
    { num: '3', text: 'Monitoring - Continuous performance monitoring' },
    { num: '4', text: 'Human Oversight - Human review for high-risk decisions' },
    { num: '5', text: 'Data Quality - Training data must meet EU standards' },
    { num: '6', text: 'Bias Testing - Regular audits for discrimination' }
  ];

  const reqBoxWidth = 4.3;
  const reqBoxHeight = 0.4;
  const reqStartX = 0.5;
  const reqStartY = 3.95;
  const reqGap = 0.5;

  requirements.forEach((req, idx) => {
    const row = Math.floor(idx / 2);
    const col = idx % 2;
    const x = reqStartX + col * (reqBoxWidth + 0.35);
    const y = reqStartY + row * (reqBoxHeight + reqGap);

    // Requirement box
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: x, y: y, w: reqBoxWidth, h: reqBoxHeight,
      fill: { color: "FFFFFF" },
      line: { color: theme.light, width: 1 },
      rectRadius: 0.05
    });

    // Number badge
    slide.addShape(pres.shapes.OVAL, {
      x: x + 0.08, y: y + 0.05, w: 0.3, h: 0.3,
      fill: { color: theme.accent },
      line: { type: "none" }
    });

    slide.addText(req.num, {
      x: x + 0.08, y: y + 0.05, w: 0.3, h: 0.3,
      fontSize: 12, fontFace: "Arial", bold: true,
      color: "FFFFFF", align: "center", valign: "middle"
    });

    // Text
    slide.addText(req.text, {
      x: x + 0.48, y: y + 0.05, w: reqBoxWidth - 0.56, h: 0.3,
      fontSize: 10, fontFace: "Arial",
      color: theme.secondary, valign: "middle"
    });
  });

  // Page number badge
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 9.1, y: 5.15, w: 0.6, h: 0.35,
    fill: { color: theme.accent },
    rectRadius: 0.15
  });
  slide.addText("9", {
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
  pres.writeFile({ fileName: "slide-09-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
