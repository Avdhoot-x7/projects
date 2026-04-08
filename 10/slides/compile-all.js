const pptxgen = require('pptxgenjs');

// Create presentation
const pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.defineLayout({ name: 'LAYOUT_16x9', width: 10, height: 5.625 });

// Define theme matching user specification
const theme = {
  primary: "1a365d",
  secondary: "2c5282",
  accent: "3182ce",
  light: "bee3f8",
  bg: "f7fafc"
};

// Load and add all slide modules (01-15)
// Using -pptx versions for slides 01-10 which were converted/created
// Using original versions for slides 11-15 which were already in pptxgenjs format

const slideModules = [
  require('./slide-01-pptx.js'),
  require('./slide-02-pptx.js'),
  require('./slide-03-pptx.js'),
  require('./slide-04-pptx.js'),
  require('./slide-05-pptx.js'),
  require('./slide-06-pptx.js'),
  require('./slide-07-pptx.js'),
  require('./slide-08-pptx.js'),
  require('./slide-09-pptx.js'),
  require('./slide-10-pptx.js'),
  require('./slide-11.js'),
  require('./slide-12.js'),
  require('./slide-13.js'),
  require('./slide-14.js'),
  require('./slide-15.js')
];

// Create all slides
slideModules.forEach((slideModule, idx) => {
  console.log(`Adding slide ${idx + 1}...`);
  slideModule.createSlide(pres, theme);
});

// Save the compiled presentation
const outputPath = '../Golden68_Complete_Presentation.pptx';
pres.writeFile({ fileName: outputPath });
console.log(`✓ Complete presentation created: ${outputPath}`);
console.log(`✓ Total slides: ${slideModules.length}`);
console.log(`✓ All slides successfully compiled into single PPTX`);
