const pptxgen = require('pptxgenjs');

// Create presentation
const pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';

// Define theme matching user specification
const theme = {
  primary: "1a365d",
  secondary: "2c5282",
  accent: "3182ce",
  light: "bee3f8",
  bg: "f7fafc"
};

// Load and add each slide module
const slides = [11, 12, 13, 14, 15];

slides.forEach(slideNum => {
  const slideModule = require(`./slide-${slideNum}.js`);
  slideModule.createSlide(pres, theme);
});

// Save the compiled presentation
pres.writeFile({ fileName: './output/Golden-68-Presentation.pptx' });
console.log('Presentation created successfully: ./output/Golden-68-Presentation.pptx');
